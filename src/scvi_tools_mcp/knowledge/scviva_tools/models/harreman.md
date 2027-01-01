# HARREMAN — API Reference

**Class:** `scviva.tools.harreman._analysis.HarremanAnalysis`

**Signature:** `HarremanAnalysis(adata: 'AnnData', model: 'BaseModelClass | None' = None, layer_key: 'str | None' = None) -> 'None'`

## Docstring

Downstream spatial metabolic cell-cell communication analysis.

Parameters
----------
adata
    Spatial AnnData. Must have neighbor coordinates in ``obsm``.
model
    Optional trained scvi spatial model (RESOLVI, SCVIVA, DestVI).

    - DestVI: calls ``model.get_proportions()`` and attaches each cell-type
      proportion-weighted count matrix as ``adata.layers[cell_type]``. These layers are
      for your own use: no step of this class reads them. Cell-type-aware communication
      (``mode="cell_type"``) uses the labels in ``cell_type_key``.
    - RESOLVI: calls ``model.get_normalized_expression()`` and attaches as
      ``adata.layers[HARREMAN_DENOISED_LAYER]`` (``"harreman_denoised"``). When
      ``layer_key`` is ``None`` this layer becomes the default layer of
      :meth:`compute_cell_communication`; the other steps keep reading ``adata.X``.
      See the Notes for what the layer contains and which test to use on it.
    - SCVIVA: calls ``model.get_latent_representation()`` and attaches as
      ``adata.obsm[HARREMAN_LATENT_OBSM]``.

    Model reference is dropped after extraction.
layer_key
    Layer to use for counts. ``None`` uses ``adata.X``. A layer given here is used by
    every step, also with a model; with a RESOLVI model, :meth:`compute_cell_communication`
    then reads this layer instead of the denoised one.

Notes
-----
The RESOLVI denoised layer is the output of ``model.get_normalized_expression()``:
normalized expression (with the default ``library_size=1``, each gene's fraction of
the expression of a cell), not counts. It is therefore only the default layer of
:meth:`compute_cell_communication`, and only the non-parametric test applies to it:

- :meth:`filter_genes`, :meth:`compute_gene_pairs` and the Hotspot steps (``ha.hs``)
  fit count models (``"danb"``, ``"bernoulli"``) or count the cells that express a
  gene, so they keep reading ``layer_key`` (``adata.X`` by default).
- The parametric test assumes standardized values. On this layer its Z scores scale
  with the values and are close to zero, so it would select nothing. When the
  parametric test would run on the denoised layer, ``test="parametric"`` raises a
  ``ValueError`` in :meth:`compute_cell_communication`,
  :meth:`compute_interacting_cell_scores` and :meth:`select_significant_interactions`,
  and ``test="both"`` warns.
- The non-parametric (permutation) test does not depend on the scale of the values.
  Use ``test="non-parametric"`` in these steps.

Lower-level functions are grouped under accessors that default to this
object's AnnData:

- ``ha.hs`` -- hotspot analysis, see :class:`~scviva.tools.harreman.HarremanHotspotAccessor`.
- ``ha.vs`` -- VISION signatures, see :class:`~scviva.tools.harreman.HarremanVisionAccessor`.
- ``ha.tl`` -- graph and interaction tools, see
  :class:`~scviva.tools.harreman.HarremanToolsAccessor`.
- ``ha.pl`` -- plotting, see :class:`~scviva.tools.harreman.HarremanPlottingAccessor`.

Examples
--------
Without model:

>>> ha = HarremanAnalysis(adata)
>>> ha.setup(compute_neighbors_on_key="spatial", species="human")
>>> ha.filter_genes()
>>> ha.compute_gene_pairs()
>>> ha.compute_cell_communication()
>>> ha.select_significant_interactions()
>>> results = ha.results

With DestVI model (the proportion-weighted layers are attached; cell-type-aware
communication itself uses ``cell_type_key``):

>>> ha = HarremanAnalysis(adata, model=destvi_model)
>>> ha.setup(compute_neighbors_on_key="spatial", cell_type_key="cell_type")
>>> ha.compute_gene_pairs()
>>> ha.compute_cell_communication(mode="cell_type")

With RESOLVI model (the denoised layer is used for the communication scores):

>>> ha = HarremanAnalysis(adata, model=resolvi_model)
>>> ha.setup(compute_neighbors_on_key="spatial", species="human")
>>> ha.compute_gene_pairs()
>>> ha.compute_cell_communication(test="non-parametric")
>>> ha.select_significant_interactions(test="non-parametric")

## setup

```python
HarremanAnalysis.setup(self, compute_neighbors_on_key: 'str', species: "Literal['human', 'mouse']" = 'human', database: "Literal['transporter', 'LR', 'both']" = 'both', n_neighbors: 'int | None' = 30, neighborhood_radius: 'float | None' = None, cell_type_key: 'str | None' = None, sample_key: 'str | None' = None, spot_diameter: 'int | None' = None, extracellular_only: 'bool' = True, use_directionality: 'bool' = False, use_gpu: 'bool | None' = None, transporter_db: 'pd.DataFrame | str | os.PathLike | None' = None, heterodimer_info: 'pd.DataFrame | str | os.PathLike | None' = None) -> 'None'
```

Register adata with HarremanDB and build the spatial proximity graph.

Parameters
----------
compute_neighbors_on_key
    Key in ``adata.obsm`` to use for KNN computation (e.g. ``"spatial"``).
species
    ``"human"`` or ``"mouse"``.
database
    Which database to load: ``"transporter"``, ``"LR"``, or ``"both"``.
n_neighbors
    Number of nearest neighbors. Either this or ``neighborhood_radius`` required.
neighborhood_radius
    Radius for neighborhood graph. Alternative to ``n_neighbors``.
cell_type_key
    Key in ``adata.obs`` for cell types. Required for ``mode="cell_type"``.
sample_key
    Key in ``adata.obs`` for sample/batch. ``None`` removes the sample key of an
    earlier call.
spot_diameter
    Deprecated and ignored: ``HarremanAnalysis`` does not build a deconvolved
    (intra-spot) graph, the only place a spot diameter is used. For deconvolved data
    use ``scviva.tools.harreman.preprocessing.setup_deconv_adata``.
extracellular_only
    Restrict HarremanDB to extracellular metabolites only. Does not apply to a
    ``transporter_db`` supplied by the user, which is used as is.
use_directionality
    Label transporter genes as importers/exporters using the transport direction
    derived from genome-scale metabolic models (``Import_genes`` /
    ``Export_genes`` columns of HarremanDB). Importer–importer and
    exporter–exporter gene pairs are then not tested. If ``False`` (default),
    all transporter genes are treated as bidirectional.
use_gpu
    ``None`` (default) tries the GPU neighbor search (cuML) and falls back to CPU.
    ``False`` forces CPU. ``True`` raises if the GPU is unavailable.
transporter_db
    Your own transporter database, used instead of the bundled HarremanDB (with
    ``database="transporter"`` or ``"both"``): a DataFrame or the path to a CSV file in
    the HarremanDB format. Required columns: ``Metabolite`` and ``Gene`` (gene names
    separated by ``" / "``; ``"-"`` or an empty cell for none). Optional columns:
    ``Import_genes`` and ``Export_genes`` in the same format, required with
    ``use_directionality=True``. See
    :func:`scviva.tools.harreman.preprocessing.database.extract_transporter_info`.
heterodimer_info
    Heterodimeric transporters, whose subunits are tested as one complex: a DataFrame
    or the path to a CSV file with columns ``Metabolite`` and ``Genes`` (a list of gene
    names, or its string form such as ``"['Slc3a1', 'Slc7a9']"``). If ``None``, the
    bundled heterodimers are used with HarremanDB, and none with a ``transporter_db``.

## filter_genes

```python
HarremanAnalysis.filter_genes(self, model: "Literal['danb', 'bernoulli', 'normal', 'none']" = 'danb', feature_elimination: 'bool' = False, threshold: 'float' = 0.2, autocorrelation_filt: 'bool' = False, expression_filt: 'bool' = False, de_filt: 'bool' = False, device: 'str | None' = None, umi_counts_obs_key: 'str | None' = None, verbose: 'bool' = False) -> 'None'
```

Filter genes before gene pair computation.

No filter is enabled by default: at least one of ``feature_elimination``,
``autocorrelation_filt``, ``expression_filt`` or ``de_filt`` has to be set to
``True``. Otherwise the genes are left as they are and a warning is logged.

Parameters
----------
model
    Expression model for autocorrelation-based filtering.
feature_elimination
    Filter genes expressed in fewer than ``threshold`` fraction of cells.
threshold
    Minimum fraction of cells expressing a gene.
autocorrelation_filt
    Keep only genes with significant local autocorrelation.
expression_filt
    Keep only genes expressed in each cell type.
de_filt
    Keep only genes differentially expressed between cell types.
device
    PyTorch device string. ``None`` uses auto-selection.
umi_counts_obs_key
    Column of ``adata.obs`` with the per-cell library size used by the
    expression model of the autocorrelation filter (e.g. ``"total_counts"``).
    ``None`` (default) uses the per-cell sum over the database genes only, as
    before; a warning is emitted.
verbose
    Print progress.

## compute_gene_pairs

```python
HarremanAnalysis.compute_gene_pairs(self, cell_type_pairs: 'list | None' = None, ct_specific: 'bool' = True, fix_ct: 'str | None' = None, verbose: 'bool' = False) -> 'None'
```

Compute local correlations for gene pairs in the metabolite database.

Requires ``setup()`` to have been called.

Parameters
----------
cell_type_pairs
    List of ``(ct_a, ct_b)`` tuples. If ``None``, uses all pairs.
ct_specific
    Restrict gene pairs to cell-type-relevant combinations.
fix_ct
    Fix one cell type across all pairs.
verbose
    Print progress messages.

## compute_cell_communication

```python
HarremanAnalysis.compute_cell_communication(self, mode: "Literal['standard', 'cell_type']" = 'standard', model: 'str | None' = None, n_permutations: 'int' = 1000, seed: 'int' = 42, test: "Literal['parametric', 'non-parametric', 'both']" = 'both', mean: "Literal['algebraic', 'geometric']" = 'algebraic', layer_key_p_test: 'str | None' = None, layer_key_np_test: 'str | None' = None, center_counts_for_np_test: 'bool' = False, check_analytic_null: 'bool' = False, subset_gene_pairs: 'list | None' = None, subset_metabolites: 'list | None' = None, fix_gp: 'bool' = False, device: 'str | None' = None, umi_counts_obs_key: 'str | None' = None, verbose: 'bool' = False) -> 'None'
```

Compute ligand-receptor / metabolite CCC scores.

Requires ``compute_gene_pairs()`` to have been called. Forwards to
:func:`~scviva.tools.harreman.tools.compute_cell_communication` (``mode="standard"``)
or :func:`~scviva.tools.harreman.tools.compute_ct_cell_communication`
(``mode="cell_type"``).

Parameters
----------
mode
    ``"standard"`` for cell-type-agnostic analysis or ``"cell_type"``
    for cell-type-stratified analysis.
model
    Expression normalization model.
n_permutations
    Number of permutations for the non-parametric test.
seed
    Random seed for reproducibility.
test
    Statistical test to run.
mean
    Averaging method for multi-gene interactions.
layer_key_p_test
    Layer to use for the parametric test. Defaults to the layer set at
    construction time (``layer_key``), or the RESOLVI denoised layer when a
    RESOLVI model was passed without ``layer_key``.
layer_key_np_test
    Layer to use for the non-parametric test. Same default as
    ``layer_key_p_test``. Pass a different value from ``layer_key_p_test`` to use
    separate layers (e.g. raw counts vs log-norm).
center_counts_for_np_test
    Standardize the values of the non-parametric test with ``model``. Also the
    default of :meth:`compute_interacting_cell_scores`.
check_analytic_null
    Evaluate the permutation scores with the parametric moments. Requires
    ``test="both"``, ``center_counts_for_np_test=True`` and the same layer for both
    tests (``ValueError`` otherwise).
subset_gene_pairs
    Restrict the analysis to these gene pairs.
subset_metabolites
    Restrict the analysis to these metabolites. ``mode="cell_type"`` only.
fix_gp
    Keep gene pairs fixed and shuffle cell-type labels in the permutation test.
    ``mode="cell_type"`` only, non-parametric test only.
device
    PyTorch device string. ``None`` uses the underlying default.
umi_counts_obs_key
    Column of ``adata.obs`` with the per-cell library size used by the
    expression model (e.g. ``"total_counts"``). ``None`` (default) uses the
    per-cell sum over the gene-pair genes only, as before; a warning is emitted
    when that sum enters the parametric test or centering. Also used by
    :meth:`compute_interacting_cell_scores`. Not meant for the RESOLVI denoised
    layer (per-cell fractions, not counts).
verbose
    Print progress.

Raises
------
ValueError
    If ``test="parametric"`` would run on the RESOLVI denoised layer (``test="both"``
    warns instead). See the Notes of :class:`HarremanAnalysis`. Also if
    ``subset_metabolites`` or ``fix_gp`` is passed with ``mode="standard"``, or
    ``check_analytic_null`` is set without its requirements.
KeyError
    If ``umi_counts_obs_key`` is not a column of ``adata.obs``.

## compute_interacting_cell_scores

```python
HarremanAnalysis.compute_interacting_cell_scores(self, mode: "Literal['standard', 'cell_type']" = 'standard', test: "Literal['parametric', 'non-parametric', 'both']" = 'both', restrict_significance: "Literal['gene pairs', 'metabolites', 'both']" = 'both', compute_significance: "Literal['parametric', 'non-parametric', 'both'] | None" = 'both', center_counts_for_np_test: 'bool | None' = None, check_analytic_null: 'bool' = False, n_permutations: 'int | None' = None, seed: 'int | None' = None, device: 'str | None' = None, verbose: 'bool' = False) -> 'None'
```

Compute per-cell interaction scores.

Requires ``compute_cell_communication()`` to have been called. The expression
model, mean, layers and ``umi_counts_obs_key`` are those of that call.

Parameters
----------
mode
    ``"standard"`` or ``"cell_type"`` matching the CCC mode used.
test
    Which test scores to compute.
restrict_significance
    Which significant interactions to use from CCC results.
compute_significance
    Which tests get per-cell p-values and FDR (``None``: scores only).
    ``mode="standard"`` only: the cell-type-aware scores have no significance.
center_counts_for_np_test
    Standardize the values of the non-parametric test with the expression model.
    ``None`` (default) uses the value of :meth:`compute_cell_communication`.
check_analytic_null
    Evaluate the permutation scores with the per-cell parametric moments. Requires
    ``test="both"``, ``compute_significance="both"``, centering and the same layer
    for both tests. ``mode="standard"`` only.
n_permutations
    Permutations for the non-parametric test (``mode="standard"`` only; default 1000).
    The cell-type-aware scores have no permutation step, so it is ignored there.
seed
    Random seed for the permutations (``mode="standard"`` only; default 42).
device
    PyTorch device string.
verbose
    Print progress.

Raises
------
ValueError
    If ``check_analytic_null=True`` with ``mode="cell_type"``. Non-default
    ``compute_significance``, ``n_permutations`` or ``seed`` with ``mode="cell_type"``
    warn, as they are not used there.

## select_significant_interactions

```python
HarremanAnalysis.select_significant_interactions(self, fdr_threshold: 'float' = 0.05, test: "Literal['parametric', 'non-parametric']" = 'parametric', use_fdr: 'bool' = True, ct_aware: 'bool | None' = None) -> 'None'
```

Filter to statistically significant interactions.

Requires ``compute_cell_communication()`` to have been called.

Parameters
----------
fdr_threshold
    Significance cutoff.
test
    Which test results to filter on. For sparse genes or small regions (few
    neighbouring cells between two cell types), prefer ``"non-parametric"`` (needs
    ``compute_cell_communication(test="both")`` or ``"non-parametric"``): the
    parametric p-value is a normal approximation, and for sparse genes the score
    distribution is skewed, so the parametric tail is anti-conservative.
use_fdr
    Use FDR or raw p-values.
ct_aware
    Whether to filter the cell-type-aware results. ``None`` (default) follows the
    ``mode`` of the last :meth:`compute_cell_communication` call (``True`` for
    ``mode="cell_type"``).

Raises
------
ValueError
    If ``test="parametric"`` and the parametric test of
    :meth:`compute_cell_communication` ran on the RESOLVI denoised layer.


---

## User Guide

# Harreman

**Harreman** {cite:p}`Etxezarreta-Arrastoa25` (`scviva.tl.harreman`) is a framework for inferring metabolic exchanges and cell-cell communication in tissues using spatial transcriptomics data.

The advantages of Harreman include:

-   Inference of spatially-resolved metabolic gene programs using local autocorrelation.
-   Identification of cell-cell metabolic communication and ligand-receptor interactions using spatial proximity graphs.
-   Support for multiple spatial technologies (Visium, Slide-seq, and others).
-   Scalability to large spatial datasets.
-   Support for both parametric and non-parametric significance testing.

The limitations of Harreman include:

-   Requires coordinates in `adata.obsm` to build the neighbor graph: spatial coordinates for cell-cell communication; the Hotspot steps also accept a latent embedding (see Usage).
-   Cell communication inference requires a ligand-receptor or metabolite transporter database.

```{topic} Tutorials:

-   {doc}`/tutorials/Visium_colon_Harreman_pipeline`
```

```{topic} External links:

- [Harreman documentation](https://harreman.readthedocs.io)
- [Harreman GitHub](https://github.com/YosefLab/Harreman)
```

## Overview

Harreman operates in three main steps:

1.  **Graph construction** ({func}`~scviva.tl.harreman.tl.compute_knn_graph`): Builds a spatial proximity graph from cell coordinates, supporting both k-nearest neighbors and radius-based neighborhoods, with optional Gaussian kernel weighting. The Hotspot steps (local autocorrelation, pairwise correlation, modules) also run on non-spatial data: build the k-nearest-neighbor graph on a latent embedding such as `obsm["X_pca"]` or an scVI latent instead (see Usage).
2.  **Local autocorrelation** ({func}`~scviva.tl.harreman.hs.compute_local_autocorrelation`): Identifies spatially variable genes using the local autocorrelation statistic from the Hotspot algorithm (DeTomaso and Yosef, _Cell Systems_, 2021), supporting DANB, Bernoulli, and normal count models.
3.  **Cell communication** ({func}`~scviva.tl.harreman.tl.compute_cell_communication`, after loading the database with {func}`~scviva.tl.harreman.pp.extract_interaction_db` and building gene pairs with {func}`~scviva.tl.harreman.tl.compute_gene_pairs`): Infers spatially-resolved metabolic exchanges and ligand-receptor interactions between neighboring cells using HarremanDB and CellChatDB.

## Generative process

At the coarsest level, Harreman partitions the tissue into modules of different metabolic functions based on enzyme co-expression. In the next stage, Harreman formulates hypotheses about which metabolites are exchanged across the tissue or within each spatial zone. Finally, at a finer resolution, Harreman can also infer which specific cell subsets participate in the exchange of distinct metabolic activities within each zone.

For proteins composed of multiple subunits, Harreman computes either an arithmetic or geometric mean of the expression values of the corresponding genes:

```{math}
:nowrap: true

\begin{align}
    X_{ai} &= \frac{\sum_{l \in S_l} X_{a_li}}{|S_l|}; \quad X_{bj} = \frac{\sum_{r \in S_r} X_{b_rj}}{|S_r|}
\end{align}
```

### Test statistic 1: Spatial autocorrelation

Spatially variable genes are identified using the following autocorrelation statistic:

```{math}
:nowrap: true

\begin{align}
    H_{a} &= \sum_{i}\sum_{j} w_{ij}X_{ai}X_{aj}
\end{align}
```

where $w_{ij}$ represents the communication strength between neighboring cells, computed using a Gaussian kernel:

```{math}
:nowrap: true

\begin{align}
    \hat{w}_{ij} &= e^{-d_{ij}^2/\sigma_{i}^2}
\end{align}
```

Significance is assessed by converting $H_a$ to a Z-score and adjusting p-values using the Benjamini-Hochberg procedure.

### Test statistic 2: Spatial co-localization

Pairwise spatial correlation between genes is computed as:

```{math}
:nowrap: true

\begin{align}
    H_{ab} &= \sum_{i}\sum_{j} w_{ij} \left(X_{ai}X_{bj} + X_{bi}X_{aj}\right)
\end{align}
```

This statistic is used to group genes into spatial modules and to identify cell-type-agnostic metabolic exchange events.

### Test statistic 3: Metabolite autocorrelation

Gene-pair results are integrated at the metabolite level:

```{math}
:nowrap: true

\begin{align}
    H_{m} &= \sum_{a,b \in m} H_{ab}
\end{align}
```

where $m$ is a metabolite exchanged by genes $a$ and $b$.

## Usage

```python
from scviva import tl

harreman = tl.harreman

# 1. Build spatial KNN graph
harreman.tl.compute_knn_graph(adata, compute_neighbors_on_key="spatial", n_neighbors=10)

# 2. Identify spatially variable genes
harreman.hs.compute_local_autocorrelation(adata, model="danb")

# 3. Compute pairwise local correlation
harreman.hs.compute_local_correlation(adata)

# 4. Load the interaction database and build the gene pairs to test
harreman.pp.extract_interaction_db(adata, species="mouse", database="both")
harreman.tl.compute_gene_pairs(adata, ct_specific=False)

# 5. Infer cell-cell communication
harreman.tl.compute_cell_communication(adata, model="danb")
```

For non-spatial data (Hotspot on a latent embedding), build the graph on the embedding and
leave `sample_key` unset so that cells from different samples can be neighbors. `algorithm`
selects the neighbor search: the default `"auto"` is exact (a ball tree for 2-3 dimensional
coordinates, brute force for embeddings) and takes seconds for a few hundred thousand cells.
`"pynndescent"` is approximate, like Hotspot's `approx_neighbors=True`; it is only slightly
faster there and can miss neighbors on higher-dimensional embeddings (about 9% of them on 50
PCs of 177k cells, with default settings), so use it only when the exact search is too slow.

```python
harreman.tl.compute_knn_graph(adata, compute_neighbors_on_key="X_scVI", n_neighbors=30)
harreman.hs.compute_local_autocorrelation(adata, layer_key="counts", model="danb")
harreman.hs.compute_local_correlation(adata)
harreman.hs.create_modules(adata)
```

## API

Please see {mod}`scviva.tl.harreman` and {mod}`scviva.pl.harreman` for the full API reference.
