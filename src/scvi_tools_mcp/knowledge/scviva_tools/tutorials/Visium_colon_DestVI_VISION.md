# Cell-type-specific signature autocorrelation from DestVI on the Visium mouse colon

DestVI deconvolves each Visium spot into cell-type proportions and, for every cell type, a
continuous latent state (`gamma`). A natural follow-up question is: **within one cell type,
which gene programs are spatially organized?** For example, do colonocytes switch on oxidative
phosphorylation in one region of the colon and not in another?

This tutorial answers that question with **VISION** run separately for each cell type:

1. `scviva.tools.vision.setup_adata_from_destvi` turns a trained DestVI model into one
   observation per *(spot, cell type)* pair, with the expression DestVI attributes to that cell
   type in that spot.
2. `scviva.tools.vision.compute_signatures_per_group` builds, for each cell type, a spatial
   neighbor graph among the spots that contain it, scores gene signatures, and tests their
   spatial autocorrelation (Geary's C) against random gene sets.

Attributed expression of a cell type still carries part of the spot's composition, because
deconvolution cannot fully separate the transcripts of cell types that share a spot. A signature
can then look spatially organized *within* cell type A only because cell type B is spatially
organized. The tutorial shows how to detect this leakage with marker-gene control signatures and
how to reduce it with the **composition control** (`regress_out_obsm_key`), which removes the part
of every signature score that is explained by the spot's other cell-type proportions.

We use the mouse colon dataset from Parigi et al. (*Nature Communications*, 2022), two Swiss-roll
sections at Day 0 (healthy) and Day 14 (regeneration after DSS colitis), and a DestVI model
trained on a mouse gut single-cell reference with 15 cell types. How DestVI itself is trained is
covered in the [DestVI tutorial](DestVI_tutorial.ipynb); the cell-type-agnostic analysis of the
same dataset is in the [Visium colon Harreman tutorial](Visium_colon_Harreman_pipeline.ipynb).

```{note}
Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.
```

```python
import sys

if "google.colab" in sys.modules:
    !pip install --quiet scvi-colab
    from scvi_colab import install

    install(for_tutorials=False)
    !pip install --quiet "scviva-tools[tutorials]"
```

```python
import logging
import os

import anndata as ad
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pooch
import requests
import scanpy as sc
import scvi
import seaborn as sns

import scviva
import scviva.tools.vision as vision
from scviva.model import DestVI
```

```python
scvi.settings.seed = 0
scviva.settings.seed = 0
# The per-group runs below log every graph and test at INFO level, and VISION warns that it applies
# log2(x + 1) to each layer. The layers are normalized but not logged, so that is the intended
# behaviour: we only show errors.
scviva.settings.verbosity = logging.ERROR
sc.set_figure_params(figsize=(5, 5), frameon=False)
print("Last run with scviva-tools version:", scviva.__version__)
```

```{note}
Modify `save_path` below to change where downloaded data files are cached between runs.
```

```python
save_path = "data/"
```

## Loading the data and the trained DestVI model

We download the spot-level AnnData the DestVI model was trained on (raw counts in
`layers["counts"]`, the spatially smoothed counts DestVI uses in `layers["smoothed"]`, the
section in `obs["cond"]` and the spot coordinates in `obsm["spatial"]`) and the trained model.
The model was trained on 8,320 genes and 6,234 spots.

```python
base_url = "https://exampledata.scverse.org/scvi-tools/harreman/models"

adata_path = pooch.retrieve(
    url=f"{base_url}/Visium_colon_DestVI_st.h5ad",
    known_hash="sha256:26852f029c0a65a9689afa374ad60e4af7f041c4330db149653d1ace87dae378",
    fname="Visium_colon_DestVI_st.h5ad",
    path=save_path,
    progressbar=True,
)
model_dir = os.path.join(save_path, "Visium_colon_DestVI_st_model")
pooch.retrieve(
    url=f"{base_url}/Visium_colon_DestVI_st_model/model.pt",
    known_hash="sha256:3cec3ba718a2c96fa43a1b326b8e62c6f3a8887e9333cc167d035a805055eab1",
    fname="model.pt",
    path=model_dir,
    progressbar=True,
)

st_adata = ad.read_h5ad(adata_path)
st_model = DestVI.load(model_dir, adata=st_adata)
st_adata
```

## Step 1: one observation per spot and cell type

`setup_adata_from_destvi` keeps, for each cell type, the spots where its DestVI proportion
exceeds `proportion_threshold` and returns an AnnData with one row per *(spot, cell type)* pair.
Each row carries:

- `layers["attributed"]`: the expression DestVI attributes to that cell type in that spot
  (posterior mean, normalized to 10,000 counts). This is the main input.
- `layers["attributed_draw_<d>"]`: `n_samples` posterior draws of the same quantity, to check how
  stable each call is.
- `layers["scale"]`: the decoded expression profile of the cell type in that spot (from `gamma`).
- `obsm["gamma"]`: the cell-type latent state, and `obsm["proportions"]`: all cell-type
  proportions of the spot, used for the leakage check and the composition control.

All quantities are computed in a single pass at the posterior mean of the latent variables, so
the output is deterministic for a given `seed`.

```python
vis = vision.setup_adata_from_destvi(
    st_adata,
    st_model,
    compute_neighbors_on_key="spatial",
    cell_type_key="cell_type",
    sample_key="cond",  # the two sections are kept apart when building neighbor graphs
    proportion_threshold=0.05,
    n_samples=5,  # posterior draws of the attributed counts
    seed=0,
)
vis
```

```python
n_spots = (
    vis.obs.groupby(["cell_type", "cond"], observed=True)
    .size()
    .unstack()
    .assign(total=lambda d: d.sum(axis=1))
    .sort_values("total", ascending=False)
)
n_spots
```

With a 5% threshold, the abundant cell types are present in thousands of spots, and rare ones in
a few dozen. Below, cell types with fewer than 30 spots are skipped (`min_obs=30`).

## Step 2: signatures

We test three kinds of gene sets:

- **MSigDB mouse hallmark gene sets** (50 broad programs such as oxidative phosphorylation, the
  G2/M checkpoint or the epithelial-mesenchymal transition). `load_signatures` combines sets that
  come as an `_UP`/`_DN` pair into one signed signature, named in lower case
  (`hallmark_kras_signaling`).
- **KEGG metabolic pathways** (mouse), the same gene sets used in the other colon tutorials.
- **Marker sets** for each cell type, written below. They serve as *controls*: the marker set of
  cell type B should not look spatially organized inside cell type A. When it does, the
  attributed expression of A carries B's transcripts.

```python
resp = requests.get("https://exampledata.scverse.org/scvi-tools/KEGG_metab_m.json")
resp.raise_for_status()
kegg = {f"KEGG_{name.upper().replace(' ', '_')}": genes for name, genes in resp.json().items()}

resp = requests.get(
    "https://data.broadinstitute.org/gsea-msigdb/msigdb/release/2023.2.Mm/mh.all.v2023.2.Mm.symbols.gmt"
)
resp.raise_for_status()
hallmarks = {
    line.split("\t")[0]: line.split("\t")[2:] for line in resp.text.splitlines() if line.strip()
}

markers = {
    "MARKER_Colonocytes": [
        "Car1",
        "Slc26a3",
        "Aqp8",
        "Car4",
        "Mep1a",
        "Slc26a2",
        "Cyp2c55",
        "Saa1",
    ],
    "MARKER_Goblet": ["Muc2", "Clca1", "Fcgbp", "Zg16", "Tff3", "Spink4", "Agr2", "Retnlb"],
    "MARKER_ISC_TA": ["Lgr5", "Mki67", "Top2a", "Ascl2", "Smoc2", "Cdk1", "Birc5"],
    "MARKER_Enteroendocrine": ["Chga", "Chgb", "Tph1", "Pyy", "Gcg", "Scg5", "Insl5"],
    "MARKER_Tuft": ["Dclk1", "Trpm5", "Pou2f3", "Il25", "Avil", "Sh2d6", "Alox5ap", "Ptgs1"],
    "MARKER_Stromal": ["Col1a1", "Col1a2", "Col3a1", "Dcn", "Lum", "Pdgfra", "Acta2", "Myh11"],
    "MARKER_Endothelial": ["Pecam1", "Cdh5", "Kdr", "Flt1", "Plvap", "Emcn", "Cldn5", "Lyve1"],
    "MARKER_Neural": ["Plp1", "Sox10", "S100b", "Gfap", "Elavl4", "Phox2b", "Uchl1", "Snap25"],
    "MARKER_B": ["Cd79a", "Cd79b", "Ms4a1", "Pax5", "Jchain", "Mzb1"],
    "MARKER_T": ["Cd3e", "Cd3g", "Cd3d", "Cd2", "Cd8a", "Cd4", "Lck"],
    "MARKER_Macrophages": ["Cd68", "Adgre1", "C1qa", "C1qb", "C1qc", "Lyz2", "Mrc1", "Fcgr1"],
    "MARKER_Granulocytes": ["S100a8", "S100a9", "Retnlg", "Csf3r", "Cxcr2", "Mmp9", "Ngp", "Ltf"],
    "MARKER_Dendritic": ["Itgax", "Xcr1", "Clec9a", "Flt3", "Cd209a", "Ccr7", "Batf3", "H2-Ab1"],
}
# The cell types each marker set belongs to (its "own" types)
marker_owner = {
    "MARKER_Colonocytes": ["Colonocytes"],
    "MARKER_Goblet": ["Goblet cells"],
    "MARKER_ISC_TA": ["ISCs and TA cells"],
    "MARKER_Enteroendocrine": ["Enteroendocrine cells"],
    "MARKER_Tuft": ["Tuft cells"],
    "MARKER_Stromal": ["Stromal cells"],
    "MARKER_Endothelial": ["Endothelial cells"],
    "MARKER_Neural": ["Neural cells"],
    "MARKER_B": ["B cells"],
    "MARKER_T": ["CD4 T cells", "CD8+ T cells", "ILCs"],
    "MARKER_Macrophages": ["Macrophages"],
    "MARKER_Granulocytes": ["Granulocytes"],
    "MARKER_Dendritic": ["Dendritic cells"],
}

# All genes of the model are kept, so no expression-based gene filter is needed
vision.load_signatures(
    vis, dicts=[hallmarks, kegg, markers], min_signature_genes=5, sig_gene_threshold=0.0
)
print(f"{vis.varm['signatures'].shape[1]} signatures loaded")
```

## Step 3: per-cell-type autocorrelation on the attributed expression

For each cell type, `compute_signatures_per_group` builds a 10-nearest-neighbor graph among the
spots that contain it, separately in each section (`sample_key`), scores every signature on
`layers["attributed"]` and computes its spatial autocorrelation C′ (1 − Geary's C). The p-value
compares C′ with random gene sets of matched size and expression, and `fdr` is corrected across
all cell types and signatures.

`leakage_obsm_key="proportions"` adds two diagnostic columns: `leakage_r`, the largest Spearman
correlation between the signature score and the proportion of *another* cell type, and
`leakage_with`, that cell type.

```python
common = {
    "groupby": "cell_type",
    "compute_neighbors_on_key": "spatial",
    "sample_key": "cond",
    "num_neighbors": 10,
    "min_obs": 30,
    "leakage_obsm_key": "proportions",
}

res_plain = vision.compute_signatures_per_group(vis, norm_data_key="attributed", **common)
res_plain.sort_values("c_prime", ascending=False).head(10)
```

We summarize each run by the number of significant pathways (hallmark or KEGG) per cell type
(FDR < 0.05) and by the number of significant **marker sets of another cell type**, the leakage
control.

```python
alpha = 0.05


def is_other_marker(df):
    """Whether each row tests the marker set of another cell type."""
    return df.apply(
        lambda r: (
            r["variable"].startswith("MARKER_") and r["group"] not in marker_owner[r["variable"]]
        ),
        axis=1,
    )


def summarize(res, called=None):
    """Per cell type: pathway calls and other-cell-type marker calls."""
    res = res[res["kind"] == "signature"].copy()
    res["called"] = res["fdr"] < alpha if called is None else called(res)
    res["other_marker"] = is_other_marker(res)
    res["pathway"] = ~res["variable"].str.startswith("MARKER_")
    res["pathway_call"] = res["called"] & res["pathway"]
    res["other_marker_call"] = res["called"] & res["other_marker"]
    out = res.groupby("group").agg(
        pathways_called=("pathway_call", "sum"),
        other_markers_called=("other_marker_call", "sum"),
    )
    out.insert(0, "n_spots", n_spots["total"].reindex(out.index))
    return out.sort_values("n_spots", ascending=False)


summ_plain = summarize(res_plain)
summ_plain
```

```python
other = res_plain[is_other_marker(res_plain) & (res_plain["fdr"] < alpha)]
other.sort_values("c_prime", ascending=False)[
    ["group", "variable", "c_prime", "fdr", "leakage_r", "leakage_with"]
].head(15)
```

Without any correction, each abundant cell type gets several significant pathways, and so do
rare ones such as B cells (13) and endothelial cells (9). Ten tests call the **marker set of
another cell type**, mostly in rare cell types (macrophages, endothelial cells, dendritic cells,
granulocytes): stromal and goblet-cell markers look spatially organized inside macrophages, for
instance. These are not macrophage states: in spots that contain few macrophages, the expression
attributed to them still carries the transcripts of the stromal or goblet cells around them, and
those cell types are spatially organized. The `leakage_with` column points to the cell type whose
proportion the score tracks.

Neural cells, which DestVI places in 5,707 of the 6,234 spots at this threshold, get the most
calls (46). Such a widespread cell type is a warning sign in itself: its attributed expression is
likely to mix many cell types.

## Step 4: the composition control

With `regress_out_obsm_key="proportions"`, each signature score of cell type A is replaced by the
residual of a linear regression on the proportions of the *other* cell types in the spot, before
its autocorrelation is measured. The random background gene sets go through the same correction,
so the test stays calibrated. The cell type's own proportion is not used as a covariate.

```python
res_comp = vision.compute_signatures_per_group(
    vis, norm_data_key="attributed", regress_out_obsm_key="proportions", **common
)
summ_comp = summarize(res_comp)
pd.concat({"no control": summ_plain, "composition control": summ_comp}, axis=1)
```

The composition control removes nearly all other-cell-type marker calls (from 10 to 1) and
about 40% of the pathway calls. The rare cell types lose most of theirs (endothelial cells 9 to 0,
B cells 13 to 5, macrophages 5 to 2), while the abundant epithelial and stromal cell types keep a
core set. The remaining marker call, goblet-cell markers in ISCs and TA cells, is biologically
plausible: secretory progenitors among TA cells express goblet-cell genes.

The control is only partial. It removes effects that are linear in DestVI's *estimated*
proportions, so errors in those estimates, and non-linear mixing, get through. Neural cells keep
28 calls.

After the control, `leakage_r` is close to zero by construction, so it no longer measures
leakage; the other-cell-type marker sets are the check that remains.

## Step 5: do the calls replicate between sections?

Without ground truth, a useful check is whether the same signatures are called independently in
the two sections. We group by cell type *and* section, so each section gets its own graph and
test, and compare the sets of calls (Jaccard index) and the C′ values (Spearman correlation).

```python
from scipy.stats import spearmanr

vis.obs["cell_type_section"] = pd.Categorical(
    vis.obs["cell_type"].astype(str) + "|" + vis.obs["cond"].astype(str)
)
res_sec = vision.compute_signatures_per_group(
    vis,
    norm_data_key="attributed",
    regress_out_obsm_key="proportions",
    **{**common, "groupby": "cell_type_section"},
)
res_sec = res_sec[res_sec["kind"] == "signature"].copy()
res_sec[["cell_type", "section"]] = res_sec["group"].str.split("|", expand=True)

rows = []
for ct, df in res_sec.groupby("cell_type"):
    wide = df.pivot(index="variable", columns="section", values=["c_prime", "fdr"])
    if wide["c_prime"].shape[1] < 2:
        continue  # present in only one section
    d0, d14 = (set(wide.index[wide[("fdr", s)] < alpha]) for s in ["Day 0", "Day 14"])
    union = d0 | d14
    rows.append(
        {
            "cell_type": ct,
            "calls_day0": len(d0),
            "calls_day14": len(d14),
            "jaccard": len(d0 & d14) / len(union) if union else np.nan,
            "spearman_c_prime": spearmanr(wide[("c_prime", "Day 0")], wide[("c_prime", "Day 14")])[
                0
            ],
        }
    )
replication = pd.DataFrame(rows).set_index("cell_type").sort_values("calls_day0", ascending=False)
replication.round(2)
```

In the five abundant cell types, most calls are made in both sections (Jaccard 0.60–0.82) and the
C′ values agree closely (Spearman 0.81–0.89). In the rare cell types, calls are not reproduced
(Jaccard 0 for B cells and endothelial cells) and the C′ values are uncorrelated, so their
remaining calls should not be trusted.

Replication is necessary but not sufficient: a composition effect that the control misses also
replicates between sections. Neural cells replicate best of all (Jaccard 0.82), which does not by
itself show that their calls reflect neural cell states.

## Step 6: stability across posterior draws

The attributed expression is a posterior mean. Running the same test on several posterior draws
(`layers["attributed_draw_<d>"]`) shows which calls survive the uncertainty of the deconvolution.
`summarize_layers` reports, for each test, the median C′ and the fraction of draws in which it is
significant; we keep calls significant in at least half of the draws.

```python
draw_layers = vis.uns["vision_destvi"]["draw_layers"]
res_draws_full = vision.compute_signatures_per_group(
    vis, norm_data_key=list(draw_layers), regress_out_obsm_key="proportions", **common
)
res_draws = vision.summarize_layers(res_draws_full)
res_draws = res_draws.rename(columns={"c_prime_median": "c_prime"})

summ_draws = summarize(res_draws, called=lambda d: d["frac_significant"] >= 0.5)
pd.concat({"posterior mean": summ_comp, "posterior draws": summ_draws}, axis=1)
```

The abundant cell types keep almost all their calls across draws. In the rare cell types, the
calls that survived the composition control disappear (B cells 5 to 1, enteroendocrine cells 4
to 0, macrophages and dendritic cells to 0): they depend on the exact posterior mean and are
within the uncertainty of the deconvolution.

## Step 7: robust programs in the abundant cell types

We keep the calls that pass all checks: significant with the composition control, in at least
half of the posterior draws, and in both sections; and only for cell types whose calls replicate
(Jaccard ≥ 0.3).

```python
robust_types = replication.index[replication["jaccard"] >= 0.3]
sec_calls = (
    res_sec.assign(called=res_sec["fdr"] < alpha)
    .groupby(["cell_type", "variable"])["called"]
    .all()
)
draw_calls = res_draws.set_index(["group", "variable"])["frac_significant"] >= 0.5
comp = res_comp[res_comp["kind"] == "signature"].set_index(["group", "variable"])
keep = (
    (comp["fdr"] < alpha)
    & draw_calls.reindex(comp.index, fill_value=False)
    & sec_calls.reindex(comp.index, fill_value=False)
)
robust = comp[keep].reset_index()
robust = robust[robust["group"].isin(robust_types) & ~robust["variable"].str.startswith("MARKER_")]

print(f"{len(robust)} robust pathway calls in {robust['group'].nunique()} cell types")
mat = robust.pivot(index="variable", columns="group", values="c_prime")
mat = mat.loc[mat.notna().sum(axis=1).sort_values(ascending=False).index]
fig, ax = plt.subplots(figsize=(1.2 * mat.shape[1] + 3, 0.28 * mat.shape[0] + 1.5))
sns.heatmap(mat, cmap="viridis", ax=ax, cbar_kws={"label": "C′ (composition control)"})
ax.grid(False)
ax.set_xlabel("")
ax.set_ylabel("")
plt.show()
```

The robust calls are all in the five abundant cell types, and several match known colon biology:

- **Colonocytes**: oxidative phosphorylation and fatty-acid metabolism (mature colonocytes oxidize
  short-chain fatty acids), and TNF-α/NF-κB signalling.
- **ISCs and TA cells**: proliferation (E2F targets) together with oxidative phosphorylation.
- **Stromal cells**: the epithelial-mesenchymal transition and myogenesis sets, which contain
  extracellular-matrix and smooth-muscle genes and distinguish the mucosal stroma from the muscle
  layers.

Neural cells carry the largest and least specific set of calls, which, as above, most likely
reflects the mixed expression attributed to a cell type present in almost every spot.

To see one of these programs on the tissue, we plot the strongest robust call: the pathway score
in the spots of that cell type, after the composition control (the residual of the score on the
other cell types' proportions, as in the test), next to the cell type's own proportion.

```python
# the strongest robust call
ct_show, sig_show = robust.sort_values("c_prime", ascending=False).iloc[0][["group", "variable"]]
genes = vis.varm["signatures"].index[vis.varm["signatures"][sig_show] != 0]
sub = vis[vis.obs["cell_type"] == ct_show].copy()
x = sub[:, genes].layers["attributed"]
x = np.log1p(x.toarray() if hasattr(x, "toarray") else x)
score = ((x - x.mean(0)) / (x.std(0) + 1e-8)).mean(1)  # mean z-scored log expression
# composition control: residual of the score on the other cell types' proportions
props = sub.obsm["proportions"].drop(columns=ct_show)
props = props.loc[:, props.std() > 0].to_numpy()
design = np.column_stack([np.ones(len(props)), props])
coef = np.linalg.lstsq(design, score, rcond=None)[0]
sub.obs["score (adjusted)"] = score - design @ coef
sub.obs["proportion"] = sub.obsm["proportions"][ct_show].to_numpy()
label = sig_show.replace("HALLMARK_", "").replace("_", " ").lower()
for section in sorted(sub.obs["cond"].astype(str).unique()):
    s = sub[sub.obs["cond"].astype(str) == section].copy()
    sc.pl.embedding(
        s,
        basis="spatial",
        color=["score (adjusted)", "proportion"],
        title=[f"{label}\n{ct_show}, {section}", f"{ct_show} proportion\n{section}"],
        cmap="viridis",
        vmin="p1",
        vmax="p99",
        s=30,
        wspace=0.3,
    )
```

## Step 8: decoded expression and the gamma latent space

`layers["scale"]` is the expression profile DestVI decodes from `gamma` for the cell type in
each spot. It varies smoothly in space by construction, and the random background gene sets are
just as smooth, so signature tests on it have little power. To ask whether a cell type's state
is spatially organized at all, test the latent axes directly with `numeric_obsm_key="gamma"`.

```python
res_gamma = vision.compute_signatures_per_group(
    vis, norm_data_key="scale", numeric_obsm_key="gamma", **common
)
gamma = res_gamma[res_gamma["kind"] != "signature"].copy()
gamma["C′ (* FDR < 0.05)"] = gamma["c_prime"].map("{:.2f}".format) + np.where(
    gamma["fdr"] < alpha, "*", ""
)
gamma.pivot(index="group", columns="variable", values="C′ (* FDR < 0.05)").loc[
    n_spots.index.intersection(gamma["group"])
]
```

The latent axes of the abundant cell types are strongly autocorrelated (C′ up to 0.86 for
colonocytes and goblet cells), and so are some axes of rare cell types: DestVI does place cell
states non-randomly in the tissue. Because the decoded expression is a smooth function of
`gamma`, it is the latent axes, not signature scores on `layers["scale"]`, that should be tested.
Interpreting an axis in terms of genes then needs a separate step, such as correlating it with
the decoded expression, as `destvi_utils.explore_gamma_space` does in the
[DestVI tutorial](DestVI_tutorial.ipynb).

## Summary and recommendations

- `setup_adata_from_destvi` + `compute_signatures_per_group` test, for each cell type, which gene
  signatures are spatially organized among the spots that contain it.
- **Attributed expression carries the spot's composition.** Include marker sets of every cell type
  as controls and look at the `leakage_with` column.
- **Use the composition control** (`regress_out_obsm_key="proportions"`). It removes most
  other-cell-type calls, but only the part of the leakage that is linear in the estimated
  proportions.
- **Check stability and replication**: posterior draws (`n_samples`) and, when there are several
  sections, a run per section (`groupby` on cell type and section). On this dataset, calls in rare
  cell types (fewer than ~200 spots) did not survive these checks.
- **Be cautious with cell types present in nearly every spot** (here, neural cells): their
  attributed expression mixes many cell types, and replication between sections does not separate
  composition from state.
- **For the decoded expression (`layers["scale"]`), test the latent axes** with
  `numeric_obsm_key="gamma"` rather than signature scores.

```python
import gc

import torch

gc.collect()
torch.cuda.empty_cache()
```
