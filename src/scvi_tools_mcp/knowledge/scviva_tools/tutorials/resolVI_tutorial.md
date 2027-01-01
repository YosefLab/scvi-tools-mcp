# ResolVI to address noise and biases in spatial transcriptomics
In this tutorial, we go through the steps of training resolVI for correction in cellular-resolved spatial transcriptomics. This addresses erroneous co-expression pattern after cellular segmentation as well as unspecific background in these technologies. We highly recommend to optimize cell segmentation before running resolVI as a better cell segmentation will also yield better downstream results and both steps are complementary.

Plan for this tutorial:

1. Loading the data
2. Training an unsupervised and (semi-)supervised resolVI model
3. Visualizing the latent space
4. Transfer mapping.
5. Generating corrected counts and perform DE analysis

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
    !pip install --quiet decoupler
    !pip install --quiet adjustText
```

```python
import os
import tempfile

import anndata as ad

import decoupler as dc
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import scviva
from scviva.model import ResolVI
```

```python
HAS_RSC = False
try:
    import cupy as cp
    import rapids_singlecell as rsc

    # rapids_singlecell can be importable without a usable GPU (e.g. a CPU runtime on Google Colab)
    HAS_RSC = cp.cuda.runtime.getDeviceCount() > 0
except Exception:  # ImportError, or a CUDA error when no GPU/driver is present
    HAS_RSC = False

if HAS_RSC:
    print("RAPIDS SingleCell is installed and a GPU is available, using rapids_singlecell")
else:
    print("RAPIDS SingleCell (or a GPU) is not available, falling back to scanpy")
```

```python
sc.set_figure_params(figsize=(4, 4))
save_dir = tempfile.TemporaryDirectory()
%config InlineBackend.print_figure_kwargs={'facecolor' : "w"}
%config InlineBackend.figure_format='retina'

scviva.settings.seed = 0
print("Last run with scviva-tools version:", scviva.__version__)
```

```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

## Data Loading

For the purposes of this notebook, we will be loading a Xenium dataset of a mouse brain. We will use the left hemisphere for model training and the right hemisphere for transfer mapping.
The data was originally labeled using Leiden clustering of an optimized segmentation using the [ProSeg](https://www.biorxiv.org/content/10.1101/2024.04.25.591218v1) algorithm, which is a scalable algorithm for transcriptome-informed segmentation.

```python
adata_path = os.path.join(save_dir.name, "tutorial_xenium_brain.h5ad")
adata = sc.read(
    adata_path, backup_url="https://exampledata.scverse.org/scvi-tools/tutorial_xenium_brain.h5ad"
)
adata
```

We computed a UMAP after transfering labels using the ProSeg segmented dataset and the UMAP serves as ground truth.

```python
adata.obsm["X_umap"] = adata.obsm["X_umap_transferred"]
sc.pl.umap(adata, color="predicted_celltype")
sc.pl.spatial(adata, color="predicted_celltype", spot_size=30)
```

```python
adata.obs["predicted_celltype"].value_counts()
```

We use this dataset to set up and train a semisupervised resolVI model. We split the dataset into right and left hemisphere to demonstrate query mapping.

```python
adata.obs["hemisphere"] = ["right" if x > 5000 else "left" for x in adata.obsm["X_spatial"][:, 0]]
sc.pl.spatial(adata, color="hemisphere", spot_size=30)
```

```python
ref_adata = adata[adata.obs["hemisphere"] == "left"].copy()
query_adata = adata[adata.obs["hemisphere"] == "right"].copy()
```

## Train resolVI model

As in the scANVI notebook, we need to register the AnnData object for use in resolVI. Namely, we can ignore the batch parameter because those cells don't have much batch effect to begin with as they are derived from a single slice. However, we will give the celltype labels for resolVI to use. Setting up AnnData computes spatial neighbors within each batch. This step might take minutes for very large datasets. It is important that different slices are used as batch covariate.

```python
# Drop any stale neighbors/config so setup_anndata always recomputes the spatial graph
# with the current _prepare_data (squared distances element-wise, rows sorted by distance).
ref_adata.uns.pop("_resolvi_prepare_data_config", None)
for key in ["index_neighbor", "distance_neighbor"]:
    ref_adata.obsm.pop(key, None)

ResolVI.setup_anndata(
    ref_adata,
    labels_key="predicted_celltype",
    layer="counts",
    prepare_data=True,
    prepare_data_kwargs={"spatial_rep": "X_spatial"},
)

# Verify neighbors were computed: valid indices and per-row ascending distances.
dist = ref_adata.obsm["distance_neighbor"]
idx = ref_adata.obsm["index_neighbor"]
print("prepare_data config:", ref_adata.uns["_resolvi_prepare_data_config"])
print("neighbors:", idx.shape, "max index < n_obs:", int(idx.max()) < ref_adata.n_obs)
print("distances sorted per row:", bool((np.diff(dist, axis=1) >= 0).all()))
```

```python
supervised_resolvi = ResolVI(ref_adata, semisupervised=True)
```

We train for 50 epochs (the default) to keep the tutorial short. We would recommend 100 epochs for real analyses.

```python
supervised_resolvi.train(max_epochs=50)
```

Now we can predict the cell type labels using the trained model, and get the latent space.
ResolVI uses pyro. Pyro stores parameters in a pyro_param_store. It is necessary that only a single model is used at a time, e.g. after query training only the query model is valid and the reference model gets overwritten.

```python
ref_adata
```

```python
ref_adata.obsm["resolvi_celltypes"] = supervised_resolvi.predict(
    ref_adata, num_samples=3, soft=True
)
```

```python
ref_adata.obs["resolvi_predicted"] = ref_adata.obsm["resolvi_celltypes"].idxmax(axis=1)
ref_adata.obsm["X_resolVI"] = supervised_resolvi.get_latent_representation(ref_adata)
```

Again, we may visualize the latent space as well as the inferred labels

```python
if HAS_RSC:
    rsc.pp.neighbors(ref_adata, use_rep="X_resolVI")
    rsc.tl.umap(ref_adata)
else:
    sc.pp.neighbors(ref_adata, use_rep="X_resolVI")
    sc.tl.umap(ref_adata)
```

```python
ref_adata
```

```python
sc.pl.umap(ref_adata, color=["predicted_celltype", "resolvi_predicted"])
sc.pl.spatial(ref_adata, color=["predicted_celltype", "resolvi_predicted"], spot_size=30)
```

We can use the trained model to perform differential expression of two groups of cells. We compute here genes differentially expressed between neurons in two distinct layers. This uses a similar test to the scVI DE test. Please keep in mind this test doesn't test for differences in the mean between two groups but tests for differences between random pairs of single cell.

```python
de_result_importance = supervised_resolvi.differential_expression(
    ref_adata,
    groupby="resolvi_predicted",
    group1="Excitatory Neurons L6",
    group2="Excitatory Neurons L5",
    weights="importance",
    pseudocounts=1e-2,
    delta=0.05,
    filter_outlier_cells=True,
    mode="change",
    test_mode="three",
)
de_result_importance.head(5)
```

```python
dc.pl.volcano(
    de_result_importance,
    x="lfc_mean",
    y="proba_not_de",
    thr_sign=0.1,
    thr_stat=0.4,
    top=30,
    figsize=(10, 10),
)
plt.show()
```

We can use the trained model to perform differential abundance of cell states in the neighborhood of two groups of cells. We find here that excitatory neurons in thalamus and cortex preferentially colocalize with themselves as well as adjacent layer neurons. This uses a similar test to the scVI DE test.

```python
da = supervised_resolvi.differential_niche_abundance(
    groupby="resolvi_predicted",
    group1="Excitatory Neurons L4",
    group2="Excitatory Neurons Thalamus",
    neighbor_key="index_neighbor",
    test_mode="three",
    delta=0.05,
    pseudocounts=3e-2,
)
da.head(5)
```

```python
dc.pl.volcano(
    da,
    x="lfc_mean",
    y="proba_not_de",
    thr_sign=0.1,
    thr_stat=0.4,
    top=30,
    figsize=(10, 10),
)
plt.show()
```

We can also generate counts that are corrected for counts from neighboring cells wrongly assigned due to missegmentation as well as unspecific background. We use custom parameters for num_samples and and summary_fun to accelerate computation. "px_rate" of model_corrected generates corrected count data. "mixture_proportions" of model_residuals generates the amount of diffusion and background for each cell. Batch steps defines how many batches are accumulated before computing summary statistics.
To increase the amount of correction, use lower quantiles instead of median.

```python
samples_corr = supervised_resolvi.sample_posterior(
    model=supervised_resolvi.module.model_corrected,
    return_sites=["px_rate"],
    summary_fun={"post_sample_q50": np.median},
    num_samples=3,
    summary_frequency=30,
)
samples_corr = pd.DataFrame(samples_corr).T
```

```python
samples = supervised_resolvi.sample_posterior(
    model=supervised_resolvi.module.model_residuals,
    return_sites=["mixture_proportions"],
    summary_fun={"post_sample_means": np.mean},
    num_samples=3,
    summary_frequency=100,
)
samples = pd.DataFrame(samples).T
```

```python
ref_adata.obs[["true_proportion", "diffusion_proportion", "background_proportion"]] = samples.loc[
    "post_sample_means", "mixture_proportions"
]
```

```python
sc.pl.umap(
    ref_adata,
    color=["total_counts", "true_proportion", "diffusion_proportion", "background_proportion"],
)
```

```python
ref_adata.layers["generated_expression"] = samples_corr.loc["post_sample_q50", "px_rate"]
```

```python
sc.pl.umap(ref_adata, color=["resolvi_predicted", "Slc17a6"], layer="counts", vmax="p98")
sc.pl.umap(
    ref_adata, color=["resolvi_predicted", "Slc17a6"], layer="generated_expression", vmax="p98"
)
```

## Query transfer
We can train the reference model on query data to reannotate this data. We rely on the observation names for non-amortized parameters in resolVI. It is important to make sure cells have unique names between query and reference dataset. We set the cell-type to unknown, so that resolVI needs to predict the celltype leveraging the reference model.

```python
query_adata.obs["predicted_celltype"] = "unknown"
query_adata.obs_names = [f"query_{i}" for i in query_adata.obs_names]
```

```python
supervised_resolvi.prepare_query_anndata(query_adata, reference_model=supervised_resolvi)
query_resolvi = supervised_resolvi.load_query_data(query_adata, reference_model=supervised_resolvi)
```

```python
query_resolvi.train(max_epochs=20)
```

```python
query_adata.obs["resolvi_predicted"] = query_resolvi.predict(
    query_adata, num_samples=3, soft=False
)
query_adata.obsm["X_resolVI"] = query_resolvi.get_latent_representation(query_adata)
```

Again, we may visualize the latent space as well as the inferred labels

```python
if HAS_RSC:
    rsc.pp.neighbors(query_adata, use_rep="X_resolVI")
    rsc.tl.umap(query_adata)
else:
    sc.pp.neighbors(query_adata, use_rep="X_resolVI")
    sc.tl.umap(query_adata)
```

```python
sc.pl.umap(query_adata, color=["predicted_celltype", "resolvi_predicted"])
sc.pl.spatial(query_adata, color=["predicted_celltype", "resolvi_predicted"], spot_size=30)
```

We can now concatenate the datasets again and find good integration and accurate cell-type information.

```python
full_adata = ad.concat(
    {"reference": ref_adata, "query": query_adata},
    label="source",
    index_unique="-",
    merge="same",
)
```

```python
if HAS_RSC:
    rsc.pp.neighbors(full_adata, use_rep="X_resolVI")
    rsc.tl.umap(full_adata)
else:
    sc.pp.neighbors(full_adata, use_rep="X_resolVI")
    sc.tl.umap(full_adata)
```

```python
sc.pl.umap(full_adata, color=["source", "resolvi_predicted"])
sc.pl.spatial(full_adata, color=["source", "resolvi_predicted"], spot_size=30)
```

## Benchmarking latent spaces with scib-metrics

We compare the resolVI latent space (`X_resolVI`) against two baselines using [scib-metrics](https://scib-metrics.readthedocs.io):

- **PCA** on log-normalized counts: an unintegrated baseline.
- **scVI**: a non-spatial deep generative model with `source` (reference vs. query hemisphere) as batch covariate.

Bio-conservation metrics are computed against the ground-truth labels (the ProSeg-derived `predicted_celltype`). Batch-correction metrics measure how well the reference and query hemispheres mix. We don't benchmark the other `obsm` entries: `X_spatial` holds coordinates, `X_umap*` are 2D visualizations, and `index_neighbor`/`distance_neighbor` are neighbor graphs, not embeddings.

PCA and scVI are fit on the full dataset, like resolVI. Only the metric computation, which scales poorly with cell count, runs on a random subsample of `N_CELLS` cells. Increase it once the runtime is acceptable.

```python
from scib_metrics.benchmark import BatchCorrection, Benchmarker, BioConservation

# Query labels were masked as "unknown" before query mapping, so recover the ground truth.
expected_names = np.concatenate(
    [ref_adata.obs_names + "-reference", query_adata.obs_names + "-query"]
)
assert (full_adata.obs_names == expected_names).all()
full_adata.obs["celltype_true"] = pd.Categorical(
    np.concatenate(
        [
            ref_adata.obs["predicted_celltype"].astype(str).to_numpy(),
            adata.obs.loc[adata.obs["hemisphere"] == "right", "predicted_celltype"]
            .astype(str)
            .to_numpy(),
        ]
    )
)
```

Compute the PCA baseline on log-normalized counts of the full dataset.

```python
full_adata.X = full_adata.layers["counts"].copy()
sc.pp.normalize_total(full_adata)
sc.pp.log1p(full_adata)
sc.pp.pca(full_adata, n_comps=30)
```

Train scVI on the full dataset with `source` as batch covariate.

```python
scvi.model.SCVI.setup_anndata(full_adata, layer="counts", batch_key="source")
scvi_model = scvi.model.SCVI(full_adata, n_latent=10)
scvi_model.train(max_epochs=100)
full_adata.obsm["X_scVI"] = scvi_model.get_latent_representation()
```

Subsample cells for the metric computation only.

```python
N_CELLS = 10_000  # increase once runtime is acceptable

# Keep cell types present in both hemispheres; batch metrics like BRAS need >1 batch per label.
shared = set(full_adata.obs.loc[full_adata.obs["source"] == "reference", "celltype_true"]) & set(
    full_adata.obs.loc[full_adata.obs["source"] == "query", "celltype_true"]
)
bench_adata = full_adata[full_adata.obs["celltype_true"].isin(shared)]

rng = np.random.default_rng(0)
idx = rng.choice(bench_adata.n_obs, size=min(N_CELLS, bench_adata.n_obs), replace=False)
bench_adata = bench_adata[np.sort(idx)].copy()
bench_adata.obs["celltype_true"] = bench_adata.obs["celltype_true"].cat.remove_unused_categories()
bench_adata.obs["source"].value_counts()
```

```python
bm = Benchmarker(
    bench_adata,
    batch_key="source",
    label_key="celltype_true",
    embedding_obsm_keys=["X_pca", "X_scVI", "X_resolVI"],
    pre_integrated_embedding_obsm_key="X_pca",
    bio_conservation_metrics=BioConservation(),
    batch_correction_metrics=BatchCorrection(),
    n_jobs=-1,
    solver="full",  # "arpack" fails with cuML PCA when rapids_singlecell is installed
)
bm.benchmark()
```

```python
bm.plot_results_table(min_max_scale=False)
```

```python
#from scib_metrics.benchmark import DomainBoundary, NichePreservation
#
#bm_spatial = Benchmarker(
#      full_adata,
#      batch_key="source",
#      label_key="celltype_true",
#      embedding_obsm_keys=["X_pca", "X_scVI", "X_resolVI"],
#      pre_integrated_embedding_obsm_key="X_pca",  # niche descriptors are built from PCA
#      bio_conservation_metrics=None,
#      batch_correction_metrics=None,
#      spatial_key="X_spatial",  # coordinates are in obsm["X_spatial"] in this dataset
#      spatial_sample_key="source",  # score each hemisphere separately
#      niche_preservation=NichePreservation(),
#      domain_boundary=DomainBoundary(),
#      n_jobs=-1,
#  )
#bm_spatial.benchmark()
#bm_spatial.plot_results_table(min_max_scale=False)
```

## Downstream spatial analysis with Harreman and VISION

resolVI-corrected expression can be passed directly to [Harreman](https://scviva-tools.readthedocs.io) (spatial gene modules with Hotspot, plus metabolic cell-cell communication) and VISION (spatial autocorrelation of gene signatures). Passing the model to `HarremanAnalysis` stores resolVI's denoised expression as `adata.layers["harreman_denoised"]`, which we use below to compare spatial autocorrelation and to score VISION signatures. Cell-cell communication is tested on the observed counts: on MERFISH data with simulated segmentation errors and background, the counts recovered the communication of the uncorrupted cells better than the denoised layer, which called many false cell-type pairs.

resolVI keeps its non-amortized parameters in the pyro param store, so only the most recently trained model is valid. After query training that is `query_resolvi`, so we analyse the query hemisphere.  

```python
from scviva.tools import HarremanAnalysis

hv_adata = query_adata
hv_adata.layers["log_norm"] = hv_adata.X.copy()  # adata.X is log-normalized in this dataset
hv_adata.X = hv_adata.layers["counts"].copy()  # gene filtering and Hotspot fit count models on adata.X

# Attaches resolVI denoised expression as adata.layers["harreman_denoised"]
ha = HarremanAnalysis(hv_adata, model=query_resolvi)
hv_adata.layers["resolvi_log_norm"] = np.log1p(hv_adata.layers["harreman_denoised"] * 1e4)

# Spatial kNN graph + mouse transporter (HarremanDB) and ligand-receptor (CellChatDB) databases
ha.setup(
  compute_neighbors_on_key="X_spatial",
  species="mouse",
  database="both",
  n_neighbors=10,
)
ha
```

### Spatial autocorrelation: raw vs. resolVI-corrected 

Segmentation errors spread transcripts into neighboring cells, which can inflate a gene's spatial autocorrelation. We compare Hotspot autocorrelation Z-scores on raw counts (DANB model) and on resolVI-denoised expression. 

```python
ha.hs.compute_local_autocorrelation(layer_key="resolvi_log_norm", model="none")
autocor_resolvi = hv_adata.uns["gene_autocorrelation_results"].copy()

# Raw counts run last: the module steps below reuse this run's settings
ha.hs.compute_local_autocorrelation(layer_key="counts", model="danb")
autocor_raw = hv_adata.uns["gene_autocorrelation_results"].copy()

autocor = pd.DataFrame({"raw": autocor_raw["Z"], "resolVI": autocor_resolvi["Z"]}).dropna()
fig, ax = plt.subplots(figsize=(4, 4))
ax.scatter(autocor["raw"], autocor["resolVI"], s=5)
lim = [autocor.min().min(), autocor.max().max()]
ax.plot(lim, lim, ls="--", c="grey")
ax.set_xlabel("Autocorrelation Z (raw counts)")
ax.set_ylabel("Autocorrelation Z (resolVI)")
plt.show()
```

### Spatial gene modules

```python
genes = autocor_raw.loc[autocor_raw.Z_FDR < 0.01].sort_values("Z", ascending=False).index
ha.hs.compute_local_correlation(genes=genes)
ha.hs.create_modules(min_gene_threshold=5)  # small threshold: the Xenium panel has only 248 genes
ha.pl.local_correlation_plot()
```

```python
ha.hs.calculate_module_scores()
modules = hv_adata.obsm["module_scores"].columns
hv_adata.obs[modules] = hv_adata.obsm["module_scores"]
sc.pl.spatial(
  hv_adata, color=modules, spot_size=30, frameon=False,
  vmin="p1", vmax="p99", ncols=3, cmap="viridis",
)
```

### VISION signatures on resolVI-corrected expression

We build one signature per resolVI-predicted cell type (top 15 markers), score it on the denoised expression, and test its spatial autocorrelation. We then link each signature to the Hotspot modules. 

```python
sc.tl.rank_genes_groups(
  hv_adata, groupby="resolvi_predicted", layer="log_norm", use_raw=False, method="wilcoxon"
)
celltype_signatures = {
  ct.replace(" ", "_"): sc.get.rank_genes_groups_df(hv_adata, group=ct).head(15)["names"].tolist()
  for ct in hv_adata.obs["resolvi_predicted"].unique()
}
ha.vs.signatures_from_file(dicts=[celltype_signatures])
ha.vs.analyze_vision(norm_data_key="resolvi_log_norm", signature_varm_key="signatures")
hv_adata.uns["vision_signature_scores"].sort_values("c_prime", ascending=False).head(10)
```

```python
import seaborn as sns

ha.vs.integrate_vision_hotspot_results()
stats_df = hv_adata.uns["sig_mod_enrichment_stats"].copy()
pvals_df = hv_adata.uns["sig_mod_enrichment_pvals"]
stats_df[(pvals_df >= 0.05) | np.isinf(stats_df)] = np.nan  # keep significant enrichments only
stats_df = stats_df.dropna(how="all")

fig, ax = plt.subplots(figsize=(8, 4))
sns.heatmap(stats_df, cmap="Reds", ax=ax, cbar_kws={"label": "log2(enrichment)"})
plt.show()
```

### Metabolic cell-cell communication 
  
Communication scores are computed on the observed counts in `adata.X`, the default also with a resolVI model. We use the non-parametric (permutation) test; on counts the parametric test applies as well.

The autocorrelation filter of `filter_genes` fits the `danb` count model on the database genes. Without `umi_counts_obs_key`, its library size is the sum over those genes only, and Harreman warns about it. Pass `umi_counts_obs_key="total_counts"` to use the full library size; on a 248-gene panel the two can differ substantially.

```python
ha.filter_genes(model="danb", autocorrelation_filt=True)
ha.compute_gene_pairs(ct_specific=False)
ha.compute_cell_communication(mode="standard", test="non-parametric", n_permutations=1000)
ha.select_significant_interactions(test="non-parametric", fdr_threshold=0.05)
hv_adata.uns["ccc_results"]["cell_com_df_gp_sig"].sort_values("C_np", ascending=False).head(10)
```

```python
ha.compute_interacting_cell_scores(mode="standard", test="non-parametric", n_permutations=1000)
ha.tl.compute_interaction_module_correlation(
  cor_method="pearson", interaction_type="metabolite", test="non-parametric"
)
ha.pl.plot_interaction_module_correlation(x_rotation=45, threshold=0.1)
```

```python
top_metabolites = (
  hv_adata.uns["ccc_results"]["cell_com_df_m_sig"]
  .sort_values("C_np", ascending=False)["Metabolite"]
  .head(4)
  .tolist()
)
ha.pl.plot_interacting_cell_scores(
  interactions=top_metabolites,
  test="non-parametric",
  coords_obsm_key="X_spatial",
  s=1, vmin="p5", vmax="p99",
  normalize_values=True, cmap="Blues",
)
```

### Cell-type-aware communication

Xenium resolves single cells, and resolVI gives each one a cell-type label, so we can also ask *which* cell types exchange each metabolite. With `mode="cell_type"`, Harreman scores every gene pair separately for each (sender, receiver) cell-type pair, using only the spatial edges between those two types. The cell-type label is registered by calling `setup` again with `cell_type_key`, which reloads the databases and rebuilds the same spatial graph.

To keep the runtime short, we restrict the analysis to the six most abundant predicted cell types (36 ordered pairs). As above, we use the permutation test.

```python
ha.setup(
    compute_neighbors_on_key="X_spatial",
    species="mouse",
    database="both",
    n_neighbors=10,
    cell_type_key="resolvi_predicted",
)
top_cts = hv_adata.obs["resolvi_predicted"].value_counts().index[:6].tolist()
ct_pairs = [(a, b) for a in top_cts for b in top_cts]

ha.filter_genes(model="danb", autocorrelation_filt=True)
ha.compute_gene_pairs(ct_specific=True, cell_type_pairs=ct_pairs)
ha.compute_cell_communication(mode="cell_type", test="non-parametric", n_permutations=1000)
ha.select_significant_interactions(test="non-parametric", fdr_threshold=0.05)
hv_adata.uns["ct_ccc_results"]["cell_com_df_gp_sig"].sort_values("C_np", ascending=False).head(10)
```

Counting significant gene pairs per (sender, receiver) pair shows which cell types communicate most.

```python
ct_sig = hv_adata.uns["ct_ccc_results"]["cell_com_df_gp_sig"]
n_sig = ct_sig.groupby(["Cell Type 1", "Cell Type 2"]).size().unstack(fill_value=0)
n_sig = n_sig.reindex(index=top_cts, columns=top_cts, fill_value=0)

fig, ax = plt.subplots(figsize=(5, 4))
sns.heatmap(n_sig, annot=True, fmt="d", cmap="Blues", ax=ax,
            cbar_kws={"label": "significant gene pairs"})
ax.set_xlabel("Receiver (Cell Type 2)")
ax.set_ylabel("Sender (Cell Type 1)")
plt.show()
```

Finally, we map where the strongest cell-type-specific exchange happens: per-cell scores for the top metabolite, shown for its top (sender, receiver) pair.

```python
ha.compute_interacting_cell_scores(mode="cell_type", test="non-parametric")

top = hv_adata.uns["ct_ccc_results"]["cell_com_df_m_sig"].sort_values("C_np", ascending=False).iloc[0]
ha.pl.plot_ct_interacting_cell_scores(
    cell_type_pair=[(top["Cell Type 1"], top["Cell Type 2"])],
    interactions=[top["metabolite"]],
    test="non-parametric",
    coords_obsm_key="X_spatial",
    s=1,
    vmin="p5",
    vmax="p99",
    normalize_values=True,
    cmap="Blues",
    figsize=(4, 4),
)
```

```python
import gc

gc.collect()
import torch

torch.cuda.empty_cache()
```
