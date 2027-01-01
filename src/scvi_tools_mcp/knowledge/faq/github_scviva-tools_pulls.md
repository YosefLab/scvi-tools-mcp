# YosefLab/scviva-tools GitHub Pull Requests

88 pull requests (open, closed and merged, bots excluded) from YosefLab/scviva-tools with activity in the last 3 years, most recently active first. This snapshot accumulates across refreshes; PRs are only removed once they age out of that window.

## #112: feat: add AMICI to scviva.external
**PR:** #112 | **Last activity:** 2026-12-31T16:10:46Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-28 | **URL:** https://github.com/YosefLab/scviva-tools/pull/112

Reimplement AMICI (Hong et al., 2025), a cross-attention model that infers
  cell-cell interactions from spatial transcriptomics, on top of the
  scvi-tools base classes and SpatialBaseModel.

  - Model, module, neighbor data loader and attention penalty schedule
  - Neighbor ablation scores, interaction matrix, counterfactual attention and length scales
  - get_segmentation_test, to flag genes that may be segmentation artifacts
  - Plots: pl.amici.plot_sender_genes and pl.amici.plot_length_scales
  - Tests, user guide, API docs and a mouse cortex tutorial

  With the same trained weights, the port reproduces the attention scores,
  interaction matrix and segmentation test p-values of the original code
  (azizilab/amici, commit 12e016d) on the mouse cortex tutorial data.

  AMICI is patent pending; see the user guide for the notice. This replaces
  the AMICI part of #12.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #114: feat(tools): add NOLAN spatial niches (scviva.tl.nolan)
**PR:** #114 | **Last activity:** 2026-12-31T15:54:58Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-28 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/114

Port the default (radial) recipe of NOLAN 0.3.0 by Artemy Bakulin
  (https://github.com/artemy-bakulin/NicheExplorer, commit 01f2b3e, MIT).
  NOLAN averages a shared cell embedding over three nested disks around
  every cell and clusters these descriptions jointly across slides with a
  Gaussian mixture, so that niches are shared by all slides.

  - find_niches: fit on an AnnData, write the niches to obs and the parameters to uns, and return the fitted Nolan model
  - predict_niches: label new slides with a fitted model
  - Nolan, RadialFeatures, TiedBlockMixture: array-based estimators
  - "auto" selects CUDA or CPU; MPS is not used because it lacks float64
  - Add a tutorial (Xenium mouse brain), a user guide page, API docs, README, changelog and reference entries, and tests
  - Declare threadpoolctl, already required by scikit-learn, as a direct dependency

  Labels, features and objectives are identical to the original package on
  synthetic data (6 CPU settings, 1 CUDA). The "retained" recipe and the
  legacy neural model are not included, and models saved with the nolan
  package cannot be loaded.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ …

## #115: feat: document and test LLM annotation with LAMBDA
**PR:** #115 | **Last activity:** 2026-12-31T15:50:12Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-28 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/115

LAMBDA (YosefLab/scLAMBDA) names cell types and spatial niches with an LLM.
  It stays a separate, optional package: scviva-tools does not import it, and
  the two exchange an .h5ad file and a table of labels.

  - Add a user guide (installation, Claude Code plugin, Python API, reading the labels back, caveats), linked from the README, installation page, FAQ and downstream analysis page.
  - Add optional LAMBDA sections to the scVIVA (niches) and resolVI (clusters) tutorials.
  - Add a `lambda` dependency group, pinned to a scLAMBDA commit. It is not an extra because scLAMBDA is not on PyPI, and PyPI rejects extras that point to a git repository. It installs nothing on Python 3.13+, which scLAMBDA does not support yet.
  - Add integration tests for scVIVA, DestVI and resolVI outputs with scripted LLM decisions, plus a `private` test that calls the Anthropic API. They run in a new `test-lambda` hatch environment and the test_lambda.yaml workflow, and are skipped where scLAMBDA is not installed.


## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #128: Harreman: gimVI imputed genes as posterior count draws
**PR:** #128 | **Last activity:** 2026-12-31T15:46:05Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-31 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/128

## Description

Use genes imputed by gimVI in Harreman, as posterior count draws instead of a single imputed value.

- **`GIMVI.sample_imputed_counts`**: expected counts or count draws of the spatial cells for genes of the scRNA-seq reference, on the scale of the spatial counts. The dispersion comes from the scRNA-seq batches, because the spatial-batch dispersion of genes absent from the panel is never trained.
- **`harreman.pp.setup_adata_from_gimvi`**: builds the spatial AnnData. Measured genes keep their counts; imputed genes get expected counts in `X` and integer draws in `layers["posterior_draw_<d>"]`, for `compute_cell_communication_posterior` and `compute_ct_cell_communication_posterior`.
- The communication tests warn when imputed genes are tested on a single value.
- User guide section, API entries (including the DestVI posterior functions from #104) and changelog.

### Why draws

From the hold-out benchmark in the user guide (MERFISH colon, database genes held out and imputed), cell type-aware non-parametric test:

| Input | False-positive rate | Precision | Recall |
|---|---|---|---|
| Expected counts | 0.17 | 0.44 | 0.76 |
| 10 count draws, Rubin's rules | 0.03 | 0.73 | 0.40 |

## Type of Change

- [ ] Bug fix
- [x] New feature
- [x] Documentation update
- [ ] Refactoring

## Testing

- [x] New tests added for new functionality (`tests/tools/harreman/test_gimvi_setup.py`)
- [x] Merges cleanly with current `main` (e0e2689, including the GIMVI save/load change of #1 …

## #31: feat: CSDE
**PR:** #31 | **Last activity:** 2026-12-31T15:43:37Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-28 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/31

## Description

Adds **CSDE** (Corrected Spatial Differential Expression, [Boyeau et al. 2026](https://doi.org/10.64898/2026.01.15.699786)) as `scviva.tl.CSDEAnalysis`. CSDE compares one cell type between two regions of a tissue. It uses a small set of manually validated cells to correct for labeling and segmentation errors in the automated annotation, through prediction-powered inference.

This is a PyTorch port of the statistical step of [YosefLab/CSDE](https://github.com/YosefLab/CSDE) (JAX). Exporting the image panels and the annotation interface stay in the original package. `CSDEAnalysis.from_spatialdata` reads its annotation folder.

**What is included**
- `CSDEAnalysis` and the functional `scviva.tools.csde.tl.run_csde`
- Poisson and negative binomial noise models
- Support for accept / correct / reject annotations (older true/false files also work)
- User guide page, API entries, citation and tutorial

**Changes in the latest commit (598b133), please review**
- **Weights fix:** `from_spatialdata` passed the sampling weights as importance weights. It now passes their inverse, as the original does, so oversampled cells are weighted down.
- **API change:** `gt_key` (true/false) is replaced by `gt_cell_pop_key` (the validated label), as in the original. In `run_csde` it now comes before `cell_pop_a` and `cell_pop_b`.
- **Default optimizer:** now `lbfgs`, because `gd` can stop far from the optimum.
- **New warning** for genes detected in fewer than 10 validated cells of t …

## #129: feat: to_vision and to_harreman on DestVI, to_vision on ResolVI
**PR:** #129 | **Last activity:** 2026-12-31T15:38:37Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-31 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/129

Build the AnnData for VISION or Harreman from a trained model, with the
  existing setup functions.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #127: refactor: clear contracts for the predictive and deconvolution mixins
**PR:** #127 | **Last activity:** 2026-12-31T15:23:25Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-31 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/127

- fix: get_proportions_df and plot_cell_type_map of DestVI and Stereoscope raise an error for spots the model was not trained on, instead of using the proportions of the training spots.
  - Move the Pyro get_neighbor_abundance from SpatialPredictiveMixin to ResolVI.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #126: refactor: share the base of HarremanAnalysis and VisionAnalysis
**PR:** #126 | **Last activity:** 2026-12-31T15:07:39Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-31 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/126

Add AnalysisBase (AnnData check, step tracking) and AccessorBase. No change in behavior.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #125: refactor: share save/load of GIMVI and DIAGVI in MultiAnnDataMixin
**PR:** #125 | **Last activity:** 2026-12-31T14:49:35Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-31 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/125

- Files saved by earlier versions still load.
  - fix: DIAGVI.save(save_anndata=False) no longer writes the training data into model.pt.
  - DIAGVI.save accepts keyword arguments for AnnData.write.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #121: Harreman: test ResolVI communication on the counts; cell type-agnostic posterior combiner
**PR:** #121 | **Last activity:** 2026-12-31T14:29:44Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-12-31 | **URL:** https://github.com/YosefLab/scviva-tools/pull/121

## Summary
- **Behaviour change:** `HarremanAnalysis(model=resolvi)` now tests cell-cell communication on the counts (`layer_key`, `adata.X` by default), like every other Harreman step already did. Before, it defaulted to ResolVI's denoised expression. The denoised layer is still attached as `adata.layers["harreman_denoised"]` (for plotting and VISION); choosing it for the non-parametric test now warns, and the parametric test on it still raises. **Results of existing ResolVI analyses will change.**
- **New:** `compute_cell_communication_posterior`, the cell type-agnostic counterpart of `compute_ct_cell_communication_posterior` (#104). It combines posterior draws with Rubin's rules or the mean statistic. `compute_cell_communication(store_permutations=True)` supports it.
- resolVI tutorial rerun with the new default.

## Why: benchmark
MERFISH colon, 127k cells. Transcripts were moved to neighbouring cells and background was added (median 14% / 38% foreign counts per cell); truth is Harreman on the uncorrupted cells.
- The observed counts beat every ResolVI output (denoised layer, corrected-count mean, corrected-count posterior draws). This held for unsupervised and semi-supervised ResolVI, a 100 µm radius graph and a 10-nearest-neighbour graph, with and without cell types.
- The denoised layer was the worst input: false-positive rate about 0.3 among null cell-type gene pairs, against 0.002–0.016 on counts.
- ResolVI's cell-type labels did not beat a standard label transfer fo …

## #119: VISION on ResolVI-corrected counts: remove neighbour spillover before testing signature autocorrelation
**PR:** #119 | **Last activity:** 2026-12-31T14:11:15Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-12-31 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/119

## Summary

Adds ResolVI-corrected counts as an input for VISION. In a benchmark with simulated segmentation spillover, VISION on the raw counts calls the markers of neighbouring cell types as spatially organised within a cell type; the corrected counts remove most of these calls.

## Changes

- **`scviva.model.ResolVI.sample_corrected_counts`**: samples the share of each cell's observed counts that ResolVI attributes to the cell itself (spillover from spatial neighbours and background removed). It returns either expected counts or integer posterior draws, and with `reassign_diffusion=True` it gives diffused counts back to the neighbour they came from. This is the code that was dropped from the ResolVI Harreman PR (`feat/harreman-resolvi-posterior`), where raw counts worked better for Harreman. It is unchanged here and used only by VISION.
- **`scviva.tools.vision.setup_adata_from_resolvi(adata, model, genes=None, n_samples=0, ...)`**: builds an AnnData for VISION with these layers, all normalized per cell and not log-transformed:
  - `raw`: the observed counts.
  - `corrected` (also `X`): the expected corrected counts.
  - `corrected_draw_<d>`: posterior draws, to run through `compute_signatures_per_group(norm_data_key=[...])` and combine with `summarize_layers`.

  `uns["vision_resolvi"]` records the layer names and settings.
- **Docs**:
  - The VISION user guide gains a section, "Inputs from spatial models":
    - why decoded expression is a poor input (it is smooth, so th …

## #124: feat: add SpatialNicheMixin to run NOLAN from a trained model
**PR:** #124 | **Last activity:** 2026-12-31T14:01:00Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-31 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/124

- ResolVI, SCVIVA, DestVI and SpatialStereoscope gain find_niches, predict_niches and plot_niche_composition. They use the latent space, or the cell type proportions for DestVI and Stereoscope.
  - The methods raise NotImplementedError until NOLAN (#114) is merged.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #123: refactor: one spatial kNN for ResolVI, SCVIVA and compute_neighbors
**PR:** #123 | **Last activity:** 2026-12-31T13:13:57Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-31 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/123

## Description

  - Add scviva.utils.spatial_knn: exact nearest neighbors within samples, with
    scikit-learn or cuML. ResolVI, SCVIVA and SpatialNeighborhoodMixin use it.
    Neighbors of ResolVI and SCVIVA are unchanged on the CPU, except that a
    SCVIVA cell sharing its coordinates with another is no longer its own
    ne …

## #122: fix: from_spatialdata with region, DIAGVI gene check, ResolVI with few neighbors
**PR:** #122 | **Last activity:** 2026-12-31T12:52:23Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-31 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/122

- SpatialBaseModel.from_spatialdata always failed with `region`: it registered one copy of the region and built the model from another. setup_spatialdata now returns the AnnData it registered, and from_spatialdata builds the model from it. from_spatialdata also gains `setup_kwargs`, passed to setup_anndata (e.g. {"layer": "counts"}).
  - DIAGVI.load compared the gene names of the data with themselves, so the mismatch warning was never raised. It now compares them with the names saved with the model.
  - ResolVI failed on creation with fewer than 6 spatial neighbors. The default distance prior now uses the farthest neighbor in that case; it is unchanged for 6 or more.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #120: fix: train resolVI on panels of fewer than 50 genes
**PR:** #120 | **Last activity:** 2026-12-31T09:12:00Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-31 | **URL:** https://github.com/YosefLab/scviva-tools/pull/120

The default background prior averaged over `n_genes // 50 = 0` genes, giving a NaN Gamma rate in `train()`. It now uses at least one gene. Priors of larger panels are unchanged.


Claude-Session: https://claude.ai/code/session_015qucSuV3uE2qAbZYzB9KTs

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #113: VISION per cell type from DestVI: signature autocorrelation within each cell type, with a composition control
**PR:** #113 | **Last activity:** 2026-12-29T14:19:19Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-12-28 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/113

## Summary

This PR adds a way to ask, after DestVI deconvolution, *which gene programs are spatially organized within one cell type*. Each (spot, cell type) pair becomes one observation. VISION then tests every signature on a spatial graph built among the spots that contain that cell type.

## New API (`scviva.tools.vision`)

- **`setup_adata_from_destvi(adata, model, ...)`**: one observation per (spot, cell type) whose proportion is above `proportion_threshold` (default 0.05). It stores:
  - `layers["attributed"]`: the spot counts DestVI attributes to the cell type (posterior mean, normalized).
  - `layers["attributed_draw_<d>"]`: `n_samples` posterior draws of the same.
  - `layers["scale"]`: the cell type's decoded expression.
  - `obsm["gamma"]`: the cell-type latent.
  - `obsm["proportions"]`: all proportions of the spot.

  Everything is computed in one pass at the posterior mean of the spot latent, so the output is deterministic. With amortized models, `get_proportions` / `get_gamma` / `get_scale_for_ct` sample the latent on every call, so the three would not match each other.
- **`compute_signatures_per_group(adata, groupby, ...)`**: runs VISION separately for each group (for example each cell type). The graph is built within the group, and within each sample when `sample_key` is given. FDR is computed across groups. Options:
  - `leakage_obsm_key`: reports the strongest correlation of each score with another cell type's proportion (`leakage_r`, `leakage_with`).
  - …

## #118: docs: add scvi-tools ecosystem overview page
**PR:** #118 | **Last activity:** 2026-12-29T13:43:51Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-29 | **URL:** https://github.com/YosefLab/scviva-tools/pull/118

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #117: ci: require numba>=0.63.0 to avoid incompatible numpy 2.6 pairing.
**PR:** #117 | **Last activity:** 2026-12-29T11:38:59Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-29 | **Labels:** optional tests, cuda tests, private tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/117

Then fix all other packages version

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #12: Ori adding starfysh amici
**PR:** #12 | **Last activity:** 2026-12-28T07:07:12Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-06-01 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/12

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

**@ori-kron-wis:** Closing this in favor of separate, model-specific PRs.

This PR bundled two unrelated external models, AMICI and Starfysh, and has fallen far behind `main`. The AMICI wrapper here was also a compact approximation (a single attention head, MSE loss and no interpretation outputs) rather than a port of the published model.

- **AMICI** continues on its own branch from current `main`, as a full port of the [original implementation](https://github.com/azizilab/amici) that is checked numerically against it. A new PR will follow, and we would welcome a review from the AMICI authors.
- **Starfysh** is not part of that work. The code stays available on the `Ori-adding-starfysh-amici` branch, and can be picked up in its own PR later.

## #111: fix: validate gene_likelihood and dispersion options across models
**PR:** #111 | **Last activity:** 2026-12-27T13:32:55Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-27 | **URL:** https://github.com/YosefLab/scviva-tools/pull/111

fix: validate gene_likelihood in SCVIVA, RESOLVI and GIMVI

 The same problem as scvi-tools#4170:

  - SCVIVA (nicheVAE): `gene_likelihood="negative_binomial"` raised UnboundLocalError in `generative`. Accept it as an alias for "nb" and raise a ValueError for other unsupported values.
  - RESOLVI: any value other than "poisson" (including "zinb" and typos) was silently treated as NB. Accept "negative_binomial" as an alias and reject everything except "nb"/"poisson".
  - GIMVI (JVAE): an unknown entry in `generative_distributions` left the reconstruction loss as None and failed later with a TypeError. Validate the entries at construction.

  Add parametrized tests for each.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #110: feat(hub): load scvi-hub models of the spatial models through scviva.hub
**PR:** #110 | **Last activity:** 2026-12-27T13:25:14Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-24 | **Labels:** private tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/110

scvi-tools 1.6 removed the spatial models, so scvi.hub.HubModel can no
  longer load hub repositories recorded under scvi.model / scvi.external for
  classes that now live in scviva-tools (e.g. the Tabula Sapiens
  RNAStereoscope references).

  - Add scviva.hub (imported explicitly, needs the `hub` extra):
    - HubModel: subclass of scvi.hub.HubModel that loads such a repository with the scviva-tools class of the same name, also from a checkpoint saved by scvi-tools; all other models (e.g. CondSCVI) load as in scvi-tools. Scviva-tools models other than Stereoscope are pushed without a scvi-tools collection.
    - HubMetadata.from_dir / HubModelCardHelper.from_dir record scviva.model or scviva.external as parent module of an uploaded scviva-tools model.
    - resolve_model_parent_module.
  - DestVI.from_rna_model accepts spatial data with a subset of the reference CondSCVI genes, in any order: genes are matched by name and the softmax of the reference decoder is restricted to them (0.1.9 raised a ValueError). match_reference_genes loses its allow_subset argument.
  - Tests: tests/hub, with an offline test on a checkpoint saved by scvi-tools 1.5.2, internet tests on the trachea references (optional), and a push/pull round trip to the scvi-tools organization (new `private` marker, --private option and "Test (private)" workflow using HF_API_TOKEN).
  - Docs: API page, hub snippets in the DestVI and Stereoscope tutorials, changelog.

## Description

Brief description of changes …

## #106: fix: run Harreman, VISION and resolVI on Apple Silicon (MPS)
**PR:** #106 | **Last activity:** 2026-12-24T12:02:38Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-20 | **Labels:** cuda tests, macos tests, mps tests, windows tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/106

MPS cannot hold sparse CSR tensors ("Could not run 'new_compressed_tensor'
  from the 'mps:0' device"), and device="auto" picks MPS on a Mac.

  - scviva.utils._device: to_torch_sparse() moves a scipy matrix to the device as sparse CSR, or as coalesced sparse COO where the device has no CSR support. to_compressed() is the same choice for a torch COO tensor. Support is checked once per device type with a tiny CSR tensor and cached, instead of comparing torch versions, so CSR comes back by itself once torch supports it on MPS. COO supports every sparse op used here on MPS.
  - Harreman: local autocorrelation and correlation, module scores, and cell communication and interacting cell scores (cell type-aware or not) build their spatial weights with these helpers. All of them failed on MPS before; the results now match CPU to float32 precision. The private _to_torch_csr helper is removed.
  - VISION: on MPS, signature scoring keeps the expression matrix sparse (COO) instead of making it dense, which could run out of GPU memory on lar

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #8: feat: Graph dataloader in scviva-tools
**PR:** #8 | **Last activity:** 2026-12-24T11:37:13Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-05-06 | **URL:** https://github.com/YosefLab/scviva-tools/pull/8

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #109: ci: cut test job time by caching numba JIT and trimming slow tests
**PR:** #109 | **Last activity:** 2026-12-22T12:05:52Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-22 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/109

The integration test job had grown to ~9 minutes. Per-test timings
  rebuilt from the CI log showed most of it in a handful of places:
  one-time numba JIT compilation under coverage tracing, tests that
  start a fresh interpreter per case, and importance sampling over
  more cells and groups than the assertions need.

  Workflow (test.yaml):
  - Cache numba's compiled output between runs, keyed on the same files as the uv cache.
  - Use coverage's sys.monitoring core (COVERAGE_CORE=sysmon), w

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #99: ci: v0.2.0: support for python 3.15
**PR:** #99 | **Last activity:** 2026-12-20T16:34:57Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-08 | **URL:** https://github.com/YosefLab/scviva-tools/pull/99

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #104: feat(harreman): DestVI posterior sampling for cell type-aware communication on deconvolved data
**PR:** #104 | **Last activity:** 2026-12-20T16:05:33Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-12-19 | **URL:** https://github.com/YosefLab/scviva-tools/pull/104

## Harreman on deconvolved data: DestVI posterior draws and a spot-level neighbour graph

### What changes
- **`DestVI.sample_expression_for_ct`**: draws the counts of each spot attributed to each cell type from the model's posterior: a multinomial split of the observed counts, plus the spot latent when `n_latent_amortization` is set. Its mean is what `get_expression_for_ct` returns.
- **`harreman.pp.setup_deconv_adata_from_destvi`**: builds the deconvolved AnnData straight from a trained DestVI model. There is one observation per (spot, cell type) with proportion above a threshold (0.05 by default). The posterior mean goes in `X` and the posterior draws in `layers["posterior_draw_<d>"]`, so the manual steps of the DestVI + Harreman tutorial are no longer needed.
- **`harreman.tl.compute_ct_cell_communication_posterior`**: runs the cell type-aware test on every draw with the same permutations. It combines the draws with Rubin's rules (default), or as an exact permutation test of the draw-averaged score (`combine="mean_statistic"`).
- **Neighbour graph for deconvolved data (behaviour change):** neighbours are now searched among the spots, and each spot edge connects all observations of the two spots, so `n_neighbors` counts neighbouring spots. Before, the search ran on the observations, and observations from the same spot (identical coordinates) took up the slots. On Visium colon, each observation reached 2.7 neighbouring spots instead of 5, and 351 of 7,356 reached none. `com …

## #102: fix(harreman): ct-aware parametric null uses the permutation null's mean and variance
**PR:** #102 | **Last activity:** 2026-12-20T15:41:37Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-12-19 | **URL:** https://github.com/YosefLab/scviva-tools/pull/102

## Description

The parametric test of `compute_ct_cell_communication` with the default null (`fix_ct=None`) used `EG = 0` and `EG2 = Σw²`. That is right only if the standardised values have mean 0 and variance 1 within each cell type. The per-cell-type models don't give that. The bernoulli model (Laplace-smoothed library-size bins, unweighted logit fit) is the worst: on Slide-seq lung the within-type means of the standardised values are about −0.1 (5th percentile −0.64), against about −0.01 for the per-sample fit the ct-agnostic tests use.

The null mean of a score is then `ā·b̄·Σw`. Against an SD of `√Σw²`, that grows like √(number of edges). On Slide-seq lung (Fig S2 of the paper, radius-100 graph, about 71 neighbours) the permutation null sat 1.6–2.2 parametric SDs above 0. The z-test called 46% of the gene-pair tests significant, against 10% for the permutation test (Spearman of −log10 p: 0.27). The ct-agnostic tests in the same figure agree (Spearman 0.92–0.99), and so does ct-aware CCC on Visium colon (danb, 5-NN).

### Change

The default branch now uses the moments of its own permutation null (cells permuted within each cell type), computed from:
- the within-type means, variances and covariances of the gene-pair sides;
- the row and column sums of each cell-type-pair block of the weights.

```
S − ā b̄ W = ā Σ_j c_j b̃_j + b̄ Σ_i r_i ã_i + Σ_ij w_ij ã_i b̃_j      (uncorrelated for t ≠ u)
EG  = ā b̄ W
Var = ā² s_u(b) Γc + b̄² s_t(a) Γr + v_t(a) v_u(b) B
```

- `Γc`, …

## #103: fix(deps): pin torch below 2.16 (pyro-ppl calls the removed torch.jit.script)
**PR:** #103 | **Last activity:** 2026-12-20T15:35:50Z
**State:** closed | **Author:** @oieretxezarreta | **Comments:** 2 | **Created:** 2026-12-19 | **URL:** https://github.com/YosefLab/scviva-tools/pull/103

## Description

torch 2.16.0 (released 2026-12-17) removed `torch.jit.script`. pyro-ppl 1.9.2, the latest release, still calls it when it is imported:

```
pyro/distributions/util.py:184
    getattr(torch.jit, "_script_if_tracing", torch.jit.script),
E   AttributeError: module 'torch.jit' has no attribute 'script'. Did you mean: '_script'?
```

`import scviva` imports pyro, so every test fails at collection and pytest exits with code 4. The **Test** workflow has failed on `main` since the scheduled run of 2026-12-18; the same commit, 34e1bb3, passed on 2026-12-17. Every open PR is red for the same reason (e.g. #102). The **Check Build** docs job imports scviva too.

This pins `torch>=2,<2.16` until pyro supports torch 2.16. pyro's `dev` branch still calls `torch.jit.script` at import.

## Type of Change

- [x] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [x] Reproduced the CI failure locally with CI's own command (`uvx hatch run hatch-test.py3.12:run-cov`): exit code 4, with the traceback above, on torch 2.16.0.
- [x] With torch 2.15.0 in the same environment, scviva imports and `pytest tests/tools/harreman` passes (328 passed, 17 skipped). The rest of the suite will run in CI on this PR.
- [x] `uv pip compile pyproject.toml` with the pin resolves to torch 2.15.0, pyro-ppl 1.9.2, scvi-tools 1.5.3, lightning 2.6.6.
- [ ] New tests added (not applicable)

## Checklist

- [x] Code follows project style (pre-commit hooks pass)
- [x] Docume …

**@ori-kron-wis:** See: https://github.com/pyro-ppl/pyro/pull/3532
But we cant pin down torch always as a solution of this.

**@ori-kron-wis:** duplicate of the refactor made in: https://github.com/YosefLab/scviva-tools/pull/105

## #105: refactor:  Prepare for scvi-tools 1.6 and torch 2.16
**PR:** #105 | **Last activity:** 2026-12-20T15:26:48Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-20 | **URL:** https://github.com/YosefLab/scviva-tools/pull/105

- Upstream regression tests: skip at module level when

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #95: perf: ver 0.2.x: several performance updates
**PR:** #95 | **Last activity:** 2026-12-08T12:14:41Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-01 | **Labels:** optional tests, cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/95

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #98: fix(harreman): heterodimer direction codes; feat: transporter database supplied by the user
**PR:** #98 | **Last activity:** 2026-12-08T09:28:05Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-12-08 | **URL:** https://github.com/YosefLab/scviva-tools/pull/98

## Description

Two Harreman changes, one commit each.

**1. Fix: `compute_gene_pairs` crashed on heterodimers with mixed direction codes** (941c0b3)

With `database="transporter"` and `use_directionality=True`, HarremanDB v2 gives SLC3A1/SLC7A9 different direction codes for L-lysine (SLC3A1 import+export, SLC7A9 import) and L-ornithine (the other way round). `extract_val()` returned a list for such a complex, and `compute_gene_pairs` failed with `ValueError: The truth value of an array with more than one element is ambiguous`. In HarremanDB v1 every gene was bidirectional, so this never happened.

A new helper, `_complex_direction_code`, gives each complex one code from the nonzero codes of its subunits:

- a single code: that code;
- import or export together with import+export: the specific direction;
- import together with export: import+export.

SLC3A1/SLC7A9 is therefore an importer for L-lysine and L-ornithine, in mouse and human. Letting the SLC7 light chain set the direction would instead make L-ornithine import+export, because there the light chain is the subunit coded import+export. No other code path assumed one code per complex: the cell-type checks only test gene membership, and `build_transporter_matrix` works gene by gene.

**2. Feature: transporter database supplied by the user** (1623b2d)

`HarremanAnalysis.setup`, `extract_interaction_db` and `extract_transporter_info` take two new arguments:

- `transporter_db`: a DataFrame or the path to a CSV file in the …

## #96: fix(harreman): deterministic gene-pair order in compute_gene_pairs
**PR:** #96 | **Last activity:** 2026-12-06T08:38:05Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-12-04 | **URL:** https://github.com/YosefLab/scviva-tools/pull/96

## Description

The transporter / receptor bubble plot in the Harreman tutorial (Visium colon) changed its gene order from run to run. In `compute_gene_pairs`, transporter gene pairs were built from a Python `set`. A set of strings is iterated in an order that depends on `PYTHONHASHSEED`, which is random in every new kernel. So the order of `uns["gene_pairs"]` and `uns["gene_pairs_per_metabolite"]` changed between runs, and with it the axis order of the tutorial plot.

This PR removes duplicate pairs with `dict.fromkeys` instead, which keeps the database gene order. This applies to both the standard and cell-type-specific modes.

## Type of Change

- [x] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [x] Tests pass locally (`pytest tests/tools/harreman`: 288 passed, 11 skipped)
- [x] New tests added: `tests/tools/harreman/test_gene_pairs_order.py`
  - It checks that pairs follow database order in both modes.
  - It runs `compute_gene_pairs` in subprocesses with four different `PYTHONHASHSEED` values and checks they give the same output.
  - All three tests fail on the previous code (4 seeds gave 4 different orders).

## Checklist

- [x] Code follows project style (pre-commit / ruff pass)
- [ ] Documentation updated if needed (not needed)
- [x] CHANGELOG.md updated

🤖 Generated with [Claude Code](https://claude.com/claude-code)

## #80: DiagVI: LogitNorm classification loss (new default)
**PR:** #80 | **Last activity:** 2026-12-03T07:05:10Z
**State:** merged | **Author:** @WinterHannah | **Comments:** 1 | **Created:** 2026-11-26 | **URL:** https://github.com/YosefLab/scviva-tools/pull/80

## Description

**Behaviour change:** models trained with the new default differ from earlier releases. Pass `classification_loss="ce"` to reproduce previous training.

## Type of Change

- [x ] Bug fix
- [x ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [x ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [x ] CHANGELOG.md updated

**@ori-kron-wis:** @WinterHannah is this PR ready to be merged?

## #94: fix(harreman,vision): ICS permutation OOM, public API bugs, dead code
**PR:** #94 | **Last activity:** 2026-12-01T15:34:31Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-01 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/94

Non-parametric compute_interacting_cell_scores ran out of GPU memory on
  real data: it held four cells x gene pairs x M permutation-score tensors
  on the device (7 GiB each in the ResolVI tutorial) and copied them to
  uns. The loop now keeps only per-cell exceedance counts and runs two
  sparse products per permutation instead of four. Scores, p-values and
  FDRs are bit-identical on CPU and CUDA; the unread perm_cs_a/perm_cs_b
  entries of uns["interacting_cell_results"]["np"] are no longer stored.
  At 30k cells, 60 pairs, M=1000: GPU OOM -> 2.6 s / 0.33 GB; CPU 99 s /
  51 GB -> 53 s / 0.3 GB.

  Public API fixes:
  - plot_vision_de_results read uns keys nothing writes; it now plots the tables stored by compute_differential_expression.
  - plot_ct_interacting_cell_scores(deconv_adata=...) raised KeyError; the deconvolved rows are summed per spot and adata is left unmodified.
  - compute_interaction_module_correlation(only_sig_values=True) crashed; each interaction is correlated over its significant cells.
  - figsize was ignored in both interacting-cell-score plots.
  - compute_local_autocorrelation(accelerator=...) was silently ignored; it now emits a FutureWarning.
  - uns["cor_method"] was shared by two analyses; each stores its own key.

  Tests:
  - Pin test_calculate_module_scores and the super-module score test to CPU: they compared a device="auto" result exactly with a CPU reference and failed on CUDA runners.
  - Add regression tests for the fixes above.
  - Re …

## #91: HarremanDB: add GEM-derived transporters, clean up entries, optional directionality
**PR:** #91 | **Last activity:** 2026-12-01T11:50:55Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-11-30 | **URL:** https://github.com/YosefLab/scviva-tools/pull/91

## Summary

Updates HarremanDB, the metabolite–transporter database used by `scviva.tools.harreman`. The update adds transporters derived from genome-scale metabolic models (GEMs) and cleans up non-physiological entries. It also adds an opt-in setting, `use_directionality`, that uses the import/export direction from the GEMs.

The new files are loaded from a versioned folder, `HarremanDB/v2/`. The current files under `HarremanDB/` stay where they are, so released versions (v0.1.8) and pinned commits keep working.

**Before merging:** the files below must be uploaded to exampledata. `_data.py` already holds their hashes, so on this branch loading HarremanDB fails (404) until they are there. CI passes regardless, because `test_data_downloads.py` mocks `pooch.retrieve`. I don't have write access to exampledata.scverse.org; could someone who does upload them? I can share the files.

| Upload to `https://exampledata.scverse.org/scvi-tools/harreman/HarremanDB/v2/` | SHA256 |
|---|---|
| `HarremanDB_human.csv` (new) | `3605433d703b0f5d84873c800429f29fc5bf5bd852de1af31f2a6409d4c362f7` |
| `HarremanDB_human_extracellular.csv` (new) | `8efbcff7f8f3af309b5fa502244374ccf6f3fbcc085f696fd241cd4b174b309b` |
| `HarremanDB_mouse.csv` (new) | `1b1a220ad17be2a1f8849d5db93be824e3884baeff307a740ef3a2d12e6036fe` |
| `HarremanDB_mouse_extracellular.csv` (new) | `6d752f616329e93b954192f822d0baf20ba335291073fc3911d762ed85c89a13` |
| `Heterodimer_info_human.csv` (copy of the current file) | `e2e5f53a0 …

## #82: fix(tools): Harreman and VISION fixes, pandas 3 compatibility; 0.1.9
**PR:** #82 | **Last activity:** 2026-12-01T07:28:37Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-11-26 | **URL:** https://github.com/YosefLab/scviva-tools/pull/82

- HarremanAnalysis(adata, model=resolvi) uses the denoised layer as layer_key in all steps when none is given; document that the layer is normalized expression and needs test="non-parametric".
  - filter_genes() warns when no filter is enabled (defaults unchanged).
  - compute_cell_communication(mode="cell_type") no longer raises a KeyError under pandas 3 when a sample_key is set.
  - VISION: split_signed_signatures applies min_signature_genes to the _UP/_DOWN parts.
  - VISION: Wilcoxon rank sums are taken per feature; under pandas 3 every feature of a group had the same score and p-value.
  - VISION: rank_genes_groups gains log_transformed; for signature scores, protein abundances and numeric obs columns logfoldchanges is the difference of group means instead of NaN.
  - bump version to 0.1.9, date the changelog section, add tests.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

**@ori-kron-wis:** From https://github.com/YosefLab/scviva-tools/pull/84:
With a RESOLVI model and no layer_key, the denoised layer (normalized expression from get_normalized_expression(), not counts) became the layer_key of every step:

filter_genes: the danb autocorrelation filter gives Z ~ 0 on it and drops every gene, while the expression and feature-elimination filters keep every gene (the values are all positive);
Hotspot: compute_local_autocorrelation stored uns["layer_key"] = "harreman_denoised", so local correlation, modules and module scores ran count models on it;
compute_gene_pairs: same all-positive expression filter;
the default flow (compute_cell_communication(test="both"), then select_significant_interactions(test="parametric")) selected nothing and raised no error, because the parametr …

## #89: Harreman/VISION cleanup for #82: bugs, docs that contradict the code, tests, dead code
**PR:** #89 | **Last activity:** 2026-11-30T12:50:03Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-11-30 | **URL:** https://github.com/YosefLab/scviva-tools/pull/89

## Description

Cleanup of the combined #82 branch (82 + 85 + 86 + 87 + 88) before it merges. Four independent reviews read the code with no knowledge of the PR history (CCC code, Hotspot/kNN/`HarremanAnalysis`, the test suite, docs/tutorials vs code). This PR applies the findings that are small and do not change default results.

**Default outputs are unchanged:** a snapshot of 135 output arrays (Hotspot autocorrelation, pairwise correlation, modules, module scores, top modules; standard CCC with and without centering plus interacting-cell scores; cell-type CCC plus cell-type interacting-cell scores) is bit-identical before and after.

**Bugs**
- `compute_interacting_cell_scores(check_analytic_null=True)` failed on every call with an `IndexError`: the analytic null of the per-cell scores used the gene-pair Z function. It now uses `compute_p_int_cell_results_no_ct`, as the parametric branch does. This predates the PR (same code on `main`).
- `HarremanAnalysis.compute_interacting_cell_scores(mode="cell_type")` silently ignored `n_permutations` and `seed`, since the cell-type scores have no permutation step. Passing them now warns; standard mode keeps its defaults (1000 / 42). The ResolVI tutorial cell no longer passes them there.
- `HarremanAnalysis.setup(spot_diameter=...)` was stored but never read (only `setup_deconv_adata` uses it). It is deprecated with a `FutureWarning`.

**Docs that contradicted the code**
- **CHANGELOG [0.1.9]:** speed-up entries said "outputs bit-iden …

## #90: Update README.md
**PR:** #90 | **Last activity:** 2026-11-30T11:30:13Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-11-30 | **URL:** https://github.com/YosefLab/scviva-tools/pull/90

## #88: feat: opt-in full library size (umi_counts_obs_key) for cell-cell communication, warn on restricted sums
**PR:** #88 | **Last activity:** 2026-11-30T08:45:27Z
**State:** closed | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-11-29 | **URL:** https://github.com/YosefLab/scviva-tools/pull/88

## Summary

The expression models (`danb`, `normal`, `bernoulli`) take a per-cell library size, `num_umi`. Harreman computes it as the sum over the **analysed genes only**:
- in cell-cell communication, over the gene-pair genes;
- in Hotspot, over the selected genes when `genes`, `use_metabolic_genes` or `database_varm_key` is set, e.g. through `apply_gene_filtering(autocorrelation_filt=True)`.

With a small or composition-skewed gene set, that sum can track the tested genes themselves, and results then depend on which other interactions are in the database. Upstream Harreman 0.1.4 behaves the same way.

This PR **keeps the default unchanged** and makes the full library size opt-in:

- `compute_cell_communication`, `compute_ct_cell_communication`, `HarremanAnalysis.filter_genes` and `HarremanAnalysis.compute_cell_communication` accept `umi_counts_obs_key`, as `compute_local_autocorrelation` already does (e.g. `umi_counts_obs_key="total_counts"`).
- The key is stored in `adata.uns["umi_counts_obs_key"]`, so the interacting-cell scores and result tables use the same library size. A later call without the key removes it again.
- A `UserWarning` is emitted when the restricted sum enters a model: Hotspot on a restricted gene set, the parametric CCC test, or the centered permutation test (`center_counts_for_np_test=True`). It names a library-size column of `adata.obs` if there is one. There is no warning for `model="none"`, for Hotspot over all genes, or for the default …

## #85: Harreman cell-type-aware CCC: speed-ups, four bug fixes, calibrated parametric null
**PR:** #85 | **Last activity:** 2026-11-30T08:44:52Z
**State:** closed | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-11-29 | **URL:** https://github.com/YosefLab/scviva-tools/pull/85

## Description

Faster cell-type-aware cell communication in Harreman, four bug fixes, and a corrected parametric null for the cell-type-aware test. The commits are grouped so they can be reviewed one by one; only the parametric-statistics group changes results on purpose.

| Group | Commits | Effect on results |
|---|---|---|
| Speed-up: constant-time lookups | `perf(harreman): constant-time pair/gene lookups…`, `…slice per-ct-pair weights once…` | none (bit-identical) |
| Unequal gene-pair sets per cell-type pair | `fix(harreman): ct-aware results when cell-type pairs test different gene pairs` | fixes a crash and mislabelled rows |
| Complexes in ct interacting-cell scores | `fix(harreman): keep complex gene pairs in compute_ct_interacting_cell_scores` | complex pairs added; other scores unchanged |
| `check_analytic_null` | `fix(harreman): check_analytic_null requires the parametric test` | clear error instead of a crash |
| `fix_gp` with the parametric test | `fix(harreman): raise for fix_gp=True with the parametric test` | raises/warns instead of a wrong null |
| DestVI tutorial comment | `docs: DestVI tutorial uses the parametric test for significance` | one comment line |
| Parametric null, cell-type-aware test (6 commits) | `fix(harreman): full conditional variance…` … `docs(harreman): recommend the non-parametric test…` | parametric Z/p/FDR change; non-parametric unchanged |
| Per-cell-type-pair blocks | `perf(harreman): cell-type-aware CCC on per-cell- …

## #86: perf(harreman): faster, lower-memory Hotspot; neighbour search for latent embeddings
**PR:** #86 | **Last activity:** 2026-11-30T08:44:48Z
**State:** closed | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-11-29 | **URL:** https://github.com/YosefLab/scviva-tools/pull/86

## Summary

Follow-up to #77 and #83. This PR speeds up the Hotspot pipeline (kNN graph → autocorrelation → pairwise correlation → module scores) and lowers its peak memory. It also adds a neighbour-search option for non-spatial (latent-embedding) graphs. Results are unchanged, with one intentional exception: cells at identical coordinates are now neighbours, as in Hotspot (see "Behaviour changes").

Measured against `main` (ba916eb) with default arguments; mean of 2 runs per version, run alternately on the same node or GPU:

| Data | Device | main | this PR | Speed-up | Peak memory, main → PR |
|---|---|---|---|---|---|
| Slide-seq colon, 952k beads | CPU, 32 threads | 1,104 s | 203 s | 5.5× | RSS 108.6 → 35.9 GB |
| Simulated, 1M cells | CPU, 32 threads | 154 s | 60 s | 2.6× | RSS 31.4 → 13.2 GB |
| Simulated, 250k cells | CPU, 32 threads | 41.3 s | 18.0 s | 2.3× | RSS 9.8 → 8.1 GB |
| CD4 T cells, 177k, kNN on 50 PCs | CPU, 32 threads | 4,311 s | 15.7 s | 275× | RSS 13.0 → 9.3 GB |
| Simulated, 500k cells | A40 GPU | 57.0 s | 20.7 s | 2.8× | GPU 13.1 → 5.1 GB |
| Simulated, 250k cells | A40 GPU | 27.9 s | 10.1 s | 2.8× | GPU 7.1 → 4.8 GB |
| 50k cells, all expressed genes | A40 GPU | 11.3 s | 6.6 s | 1.7× | GPU 7.0 → 3.0 GB |

Time per stage, CPU (s, main → PR):

| Data | kNN graph | Autocorrelation | Pairwise | Module scores |
|---|---|---|---|---|
| Colon 952k | 27.5 → 12.5 | 38.2 → 32.4 | 157.8 → 79.9 | 878.7 → 75.1 |
| Simulated 1M | 23.1 → 15.7 | 20.0 → 14.7 | 15.4 → …

## #87: feat(harreman): group Hotspot modules into super-modules by correlation
**PR:** #87 | **Last activity:** 2026-11-30T08:40:31Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-11-29 | **URL:** https://github.com/YosefLab/scviva-tools/pull/87

## Group Hotspot modules into super-modules automatically

Stacked on #82: targets `Ori_harreman_vision_fixes`; retarget to `main` once #82 merges.

### Library
- New `hotspot.group_modules_by_correlation` (`ha.hs.group_modules_by_correlation`): a fast alternative to writing a `super_module_dict` by hand. It clusters Hotspot modules hierarchically on `1 - r` of their module scores (`obsm['module_scores']`) and cuts the tree at a correlation `threshold`. This is the same procedure `create_modules` uses for genes, one level up.
  - `threshold=0.5`, `cor_method="pearson"` (matches `module_score_correlation_plot`).
  - `linkage_method="average"` (default; groups merge if their mean pairwise correlation is ≥ threshold), `"single"` (any pair; connected components, can chain), `"complete"` (every pair).
  - Returns `{super-module id: [module ids]}` for `calculate_super_module_scores`. Modules that correlate with no other stay as single-module super-modules. Output is independent of column order. No side effects.
- Tests: linkage behaviour on a chain of modules, the threshold rule, order independence, edge cases, and an end-to-end Hotspot → grouping → `calculate_super_module_scores` run on spatially structured synthetic data.
- CHANGELOG and API docs entries.

### ResolVI tutorial (code and markdown only)
- New "Super-modules" subsection after module scoring: module-score correlation heatmap, automatic grouping, a hand-written dictionary as a commented-out alternative, super-module s …

## #19: Port VISION (visionpy) into scviva-tools as scviva.tools.vision
**PR:** #19 | **Last activity:** 2026-11-29T15:20:27Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-07-08 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/19

## Summary
- Ports visionpy's core analysis logic (signature scoring, KNN/weight graphs, micro-clustering, projections, differential expression, PhyloVision) into `src/scviva/tools/vision/`, following the structural conventions of `scviva.tools.harreman` (a `VisionAnalysis` facade class mirroring `HarremanAnalysis`, step methods with prerequisite gating, `_constants.py`/`_results.py`).
- Excludes visionpy's web-report layer entirely (Flask server, REST routes, HTML/JS/CSS assets, CLI entry point).
- Refactors `harreman/vision/`: removes the duplicated partial VISION port that lived there, and moves the actual Harreman↔VISION integration logic (`integrate_vision_hotspot_results` + helpers) out of `hotspot/modules.py` into `harreman/vision/_integration.py`, which now calls the canonical `scviva.tools.vision.signature` functions instead of a local copy.
- Adds missing core dependencies (`igraph`, `joblib`, `statsmodels` promoted to base deps; new `vision` extra for `biopython`, used only by optional PhyloVision tree features).
- Fixes a circular import (`filters` → `_normalization` → `projections` → `filters`) introduced by consolidating a shared helper, by extracting it into `_utils.py`.

## Test plan
- [x] `ruff check`/`ruff format` clean across the full `src/` tree
- [x] `py_compile` clean across the full `src/` tree
- [x] Static AST check confirming all intra-package imports resolve
- [x] Live import chain: `scviva` → `scviva.tools.vision.VisionAnalysis` → `scviva …

## #84: fix(harreman): ResolVI denoised layer only for cell communication, non-parametric test
**PR:** #84 | **Last activity:** 2026-11-29T15:20:27Z
**State:** closed | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-11-29 | **URL:** https://github.com/YosefLab/scviva-tools/pull/84

With a RESOLVI model and no layer_key, the denoised layer (normalized expression from get_normalized_expression(), not counts) became the layer_key of every step:

- filter_genes: the danb autocorrelation filter gives Z ~ 0 on it and drops every gene, while the expression and feature-elimination filters keep every gene (the values are all positive);
- Hotspot: compute_local_autocorrelation stored uns["layer_key"] = "harreman_denoised", so local correlation, modules and module scores ran count models on it;
- compute_gene_pairs: same all-positive expression filter;
- the default flow (compute_cell_communication(test="both"), then select_significant_interactions(test="parametric")) selected nothing and raised no error, because the parametric Z scores scale with the values and are close to zero on this layer.

layer_key now stays as given (adata.X by default) for filter_genes, compute_gene_pairs and Hotspot. The denoised layer is only the default layer of compute_cell_communication (stored as ccc_layer_key in the params). When the parametric test would run on it, test="parametric" raises a ValueError in compute_cell_communication, compute_interacting_cell_scores and select_significant_interactions, and test="both" warns; the message points to test="non-parametric". An explicit layer_key, layer_key_p_test or layer_key_np_test still wins.

Tests: the denoised layer reaches only the CCC step; the default flow warns and then raises instead of selecting nothing; parametric on the den …

## #83: fix(hotspot): split CSR x dense products above 2^31 - 1 output elements
**PR:** #83 | **Last activity:** 2026-11-29T15:20:27Z
**State:** merged | **Author:** @oieretxezarreta | **Comments:** 0 | **Created:** 2026-11-29 | **URL:** https://github.com/YosefLab/scviva-tools/pull/83

#77 switched the Hotspot weights from COO to CSR. On CPU, torch's CSR × dense product indexes the output with 32-bit integers. Once the output has more than 2³¹−1 elements, it either returns zeros for every row past that point (contiguous operand) or segfaults (transposed operand, as in weights @ counts.T). No error is raised in the zeros case. COO and CUDA are not affected.

Where it triggers: pairwise local correlation's weights @ counts.T crosses the limit at about 2³¹ / n_cells genes, i.e. about 2,150 genes at 1M cells. On a 952k-bead Slide-seq colon section with 2,868 genes, compute_local_correlation segfaults (exit 139). A standalone repro: a 1M × 1M identity CSR times ones(1M, G) is correct at G = 2,100 and wrong or crashing at G = 2,200.

Fix: every CSR × dense product in Hotspot goes through a small _spmm helper, which splits the product over output columns so each piece stays under the limit. That covers autocorrelation blocks and their permutations, and pairwise and its permutations. Below the limit, it is a single torch.sparse.mm call, as before. Results are unchanged; split and unsplit outputs agree to about 1e-15. Module scores still use COO and are not affected.

Tests: tests/tools/harreman/test_spmm_split.py lowers the threshold to force the split path. It checks the helper against a single product, and checks autocorrelation and pairwise Z-scores (danb and bernoulli) against the unsplit run.

## #77: fix: batching + csr hotspot
**PR:** #77 | **Last activity:** 2026-11-29T08:40:12Z
**State:** merged | **Author:** @ilan-gold | **Comments:** 4 | **Created:** 2026-11-23 | **URL:** https://github.com/YosefLab/scviva-tools/pull/77

## Description

A few performance improvements for `hotspot`:

1. Upfront denseification replaced where possible by batching
2. Use CSR matrices instead of COO
3. Block-based threading for CPU, one block-per-thread

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [x] Refactoring

## Testing

- [x] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [x] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [x] CHANGELOG.md updated

**@ori-kron-wis:** From my testing of this branch:

<img width="840" height="280" alt="image" src="https://github.com/user-attachments/assets/c1377151-9f8b-4134-b66b-6e34286993ce" />

  - CPU: the big gain comes from splitting genes into blocks and running them in parallel threads.
  - GPU: the gain is memory, not speed. The fix only splits the work into blocks above about 134M values (genes × cells), so at 20k × 2k it runs as one block, like the original. That's why
    the GPU speed and memory are about the same there. …

**@ilan-gold:** That's the reading, yup, @ori-kron-wis - the GPU stuff is about memory, not speed. Thanks!

**@ilan-gold on `src/scviva/tools/harreman/hotspot/local_autocorrelation.py`:** @ori-kron-wis This is more a question for you. I think this is basically never going to happen since I can't imagine a scenario where you're running two different PyTorch threads but maybe you want to guard against this.

**@ori-kron-wis on `src/scviva/tools/harreman/hotspot/local_autocorrelation.py`:** Yes, I would disregard it.

## #81: fix(deconvolution): match reference genes by name in from_rna_model
**PR:** #81 | **Last activity:** 2026-11-26T14:30:16Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-11-26 | **Labels:** optional tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/81

SpatialStereoscope.from_rna_model now accepts spatial data whose genes
  are a subset of the reference RNAStereoscope genes, in any order, and
  restricts the gene-specific parameters by gene name. Before, a subset
  failed in train() with a broadcasting error and reordered genes were
  silently mismatched. Genes absent from the reference raise a ValueError.

  DestVI.from_rna_model now checks that the spatial data has the same
  genes, in the same order, as the reference CondSCVI model. Before, only
  the gene count was compared. A subset is rejected because the CondSCVI
  decoder normalizes expression over all of its genes.

  - add scviva.utils.match_reference_genes
  - add tests for subset, unknown genes and gene mismatch
  - update CHANGELOG

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #71: Add scviva-tools-install-skills and the scviva agent skill
**PR:** #71 | **Last activity:** 2026-11-17T10:35:31Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-11-15 | **URL:** https://github.com/YosefLab/scviva-tools/pull/71

> **Draft:** the skill will be re-trained before this is merged. The benchmark tasks are being redesigned and are kept private, so agents can't find held-out answers online.

## What ships
- `src/scviva/_skills/data/`: the **scviva** agent skill: `SKILL.md` plus `references/` for DestVI, Harreman, ResolVI and scVIVA niche analysis.
- `src/scviva/_skills/install.py`: the installer. It is stdlib-only and reads the bundle via `importlib.resources`. It copies the whole `data/` folder, so it does not depend on the skill's file list.
- `pyproject.toml`: new console script `scviva-tools-install-skills = "scviva._skills.install:main"`.
- README: one sentence in the Installation section.

Usage: `scviva-tools-install-skills --agent {claude,codex,agents,claude-science}` (or `--dest <dir>`). Also supports `--check`, `--force` and `--print-path`.

## Build-verify
- `uv build --wheel`: the wheel includes `scviva/_skills/data/` (hatchling already packages non-`.py` files under `src/scviva`).
- `scviva-tools-install-skills --dest <tmp>` installed `SKILL.md` and all four references.
- Every `scviva.*` name the skill mentions resolves on current `main`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_015qucSsw5mDv2ymF2XPd5Hb

## #74: Fix resolVI prepare_data neighbors: square distances element-wise
**PR:** #74 | **Last activity:** 2026-11-16T18:26:48Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-11-15 | **URL:** https://github.com/YosefLab/scviva-tools/pull/74

_Requested by **Ori Kronfeld** ·

## Description

**Before:** `ResolVI.setup_anndata(..., prepare_data=True)` stored neighbors of neighbors instead of each cell's spatial nearest neighbors. On random 2D coordinates, the stored `obsm["index_neighbor"]` overlapped the true spatial kNN for about 0% of entries (mean overlap 0.001 at n=1000, k=10; 0.000 on a jittered grid), and `obsm["distance_neighbor"]` did not match the distance to the stored neighbor for any cell.

**After:** `obsm["index_neighbor"]` holds each cell's true k nearest spatial neighbors (within its batch/slice), and `obsm["distance_neighbor"]` holds the squared Euclidean distances to them (100% overlap with sklearn `NearestNeighbors` in the same checks).

How: `sub_data.obsp["distances"] ** 2` runs on a scipy `csr_matrix`, where `**` is the matrix power D @ D, not an element-wise square. The fix squares `.data` on a copy of the matrix, then sorts each row by value with `sklearn.neighbors.sort_graph_by_row_values` before `_kneighbors_from_graph`, which keeps the first `n_neighbors` stored entries per row. The explicit sort means the result no longer depends on how the neighbors backend (scanpy or rapids_singlecell) orders each row. Note that `.power(2)` alone would not be enough: it returns rows in column order rather than distance order (0/300 rows distance-sorted in a check with scanpy 1.13 / scip …

**@ori-kron-wis on `src/scviva/model/_resolvi.py`:** Verified: older releases (v0.1.4+) write the same `_resolvi_prepare_data_config`, so `setup_anndata` reused their wrong neighbors (a test simulating a legacy cache fails without a fix). Fixed in 97f5a1c by adding a `neighbor_algorithm_version` marker to the cached config, so legacy caches are recomputed, with a regression test.

---
_Generated by [Claude Code](https://claude.ai/code)_

## #48: Fix ResolVI spatial neighbors and unify neighbor convention.
**PR:** #48 | **Last activity:** 2026-11-16T15:09:15Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-23 | **Labels:** optional tests, cuda tests, macos tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/48

ResolVI._prepare_data stored wrong spatial neighbors:
  - `obsp["distances"] ** 2` is a matrix power for scipy sparse matrices
    (a two-hop product graph), not element-wise squaring.
  - `_kneighbors_from_graph` truncated CSR rows in storage order, which is
    not distance order after canonicalization and could include self.

  As a result, `index_neighbor` almost never held the true spatial kNN and
  `median_distance` (the RBF kernel scale) was miscalibrated. …

## #73: fix(deps): install RAPIDS extras only on Linux so `[all]` works on macOS
**PR:** #73 | **Last activity:** 2026-11-15T15:08:12Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-11-15 | **URL:** https://github.com/YosefLab/scviva-tools/pull/73

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #72: fix: import subpackages eagerly so any scviva.model.* works after plain import scviva
**PR:** #72 | **Last activity:** 2026-11-15T09:02:22Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-11-15 | **URL:** https://github.com/YosefLab/scviva-tools/pull/72

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #70: fix(harreman): pandas 3 slow setup and lost LR pathway labels
**PR:** #70 | **Last activity:** 2026-11-12T16:53:02Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-11-12 | **URL:** https://github.com/YosefLab/scviva-tools/pull/70

HarremanAnalysis.setup() took 20-45 min under pandas 3

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #67: docs: move to scverse-doc on Sphinx 9 and adopt the shared scverse docs TOC
**PR:** #67 | **Last activity:** 2026-11-03T15:33:30Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-11-03 | **URL:** https://github.com/YosefLab/scviva-tools/pull/67

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #58: fix(deps): add pooch to core dependencies
**PR:** #58 | **Last activity:** 2026-10-29T02:27:11Z
**State:** closed | **Author:** @MMatinGerami | **Comments:** 1 | **Created:** 2026-10-23 | **URL:** https://github.com/YosefLab/scviva-tools/pull/58

## Description

Fixes #57. `pooch` is imported at module level by `scviva.tools.harreman`, which `import scviva` loads, but it was only listed in the `spatial` and `file-sharing` extras. A plain `pip install scviva-tools` therefore failed on `import scviva`. This adds `pooch` to the core `dependencies` and a CHANGELOG entry. The extras are left unchanged.

## Type of Change

- [x] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [x] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

Checks run on this branch:

- Built the wheel (`uv build --wheel`). Its metadata now has an unconditional `Requires-Dist: pooch`.
- Installed only that wheel in clean isolated environments (no extras, `squidpy` absent): `import scviva` succeeds on Python 3.12.15 and 3.13.14. The 0.1.7 release fails the same check with `ModuleNotFoundError: No module named 'pooch'`.
- `pytest tests/model tests/base tests/utils tests/external tests/tools tests/plotting` (excluding `test_diagvi.py`, which needs `torch-geometric`): 214 passed, 17 skipped.
- `pre-commit run` on the changed files passes.

No new test: the hatch test environments install the `spatial` extra, so a test there cannot see a missing core dependency.

## Checklist

- [x] Code follows project style (`ruff check src/ tests/`)
- [x] Documentation updated if needed
- [x] CHANGELOG.md updated

**@ori-kron-wis:** @MMatinGerami Thanks for noticing. Our solution is to use decorators, as pooch is used for file sharing, which is not a core requirement, and we want to keep the installation light. I added your name on the commit message (we are not thanking users from the community on the changlog itself).
I will have it fixed in a different PR: https://github.com/YosefLab/scviva-tools/pull/60.

Closing here.

## #64: release: v0.1.8
**PR:** #64 | **Last activity:** 2026-10-28T09:53:40Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-28 | **URL:** https://github.com/YosefLab/scviva-tools/pull/64

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #61: docs: expand installation guide, add Google Colab support and RAPIDS fallback to tutorials
**PR:** #61 | **Last activity:** 2026-10-25T15:39:46Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-25 | **URL:** https://github.com/YosefLab/scviva-tools/pull/61

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #60: fix: Make pooch and igraph optional via @dependencies decorator .
**PR:** #60 | **Last activity:** 2026-10-25T12:23:26Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-25 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/60

Thanks for Matin Gerami for noticing it.

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #59: chore: credit Matin Gerami for destvi VampPrior fix (7a9c57f)
**PR:** #59 | **Last activity:** 2026-10-25T08:23:07Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-25 | **URL:** https://github.com/YosefLab/scviva-tools/pull/59

Co-authored-by: Matin Gerami <213390477+MMatinGerami@users.noreply.github.com>

https://github.com/YosefLab/scviva-tools/pull/56

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #56: fix(destvi): VampPrior from a normal-prior CondSCVI and on GPU/MPS devices
**PR:** #56 | **Last activity:** 2026-10-25T08:10:43Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-10-21 | **URL:** https://github.com/YosefLab/scviva-tools/pull/56

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

**@MMatinGerami:** Thank you for adopting my fix from scverse/scvi-tools#4064. Would it be possible to add me as a co-author (Co-authored-by: Matin Gerami) on the commit, or mention it in the changelog? It would help me a lot as a student contributor.

## #53: docs:  Document full public API and expose real accessor signatures
**PR:** #53 | **Last activity:** 2026-10-13T19:37:42Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-13 | **URL:** https://github.com/YosefLab/scviva-tools/pull/53

Document full public API and expose real accessor signatures

  Accessors
  - Add scviva.tools._accessor.adata_delegate. The Harreman (ha.hs, ha.vs,
    ha.tl, ha.pl) and VISION (va.tl) accessor methods now show the real
    signature and docstring of the function they forward to, instead of
    (adata=None, **kwargs). Runtime behavior and call syntax are unchanged.
  - Rename the accessor classes to public names and export them: …

## #45: reduce MPS tests memory footprint
**PR:** #45 | **Last activity:** 2026-09-12T16:10:01Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-11 | **Labels:** mps tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/45

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #42: Merge main (VISION) into MPS support branch, resolve raw-view-fix
**PR:** #42 | **Last activity:** 2026-09-10T08:26:25Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-07 | **Labels:** cuda tests, macos tests, mps tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/42

conflicts, and add dedicated MPS CI

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #32: feat: VIVS
**PR:** #32 | **Last activity:** 2026-09-09T07:31:56Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2026-07-28 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/32

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

**@PierreBoyeau:** I recommend closing this as scvi-tools is a better match for this implementation.

**@ori-kron-wis:** VIVS will be part of SCVI-TOOLS alone

## #44: docs: change logo
**PR:** #44 | **Last activity:** 2026-09-08T09:28:34Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-08 | **URL:** https://github.com/YosefLab/scviva-tools/pull/44

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #36: feat(scviva): add auto-calibrated spatial contiguity loss
**PR:** #36 | **Last activity:** 2026-08-16T07:56:35Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-08-16 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/36

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #28: reformat: Update with scverse cookicutter v0.8
**PR:** #28 | **Last activity:** 2026-07-28T07:53:03Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-27 | **Labels:** documentation, optional tests, cuda tests, macos tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/28

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #27: docs: enable warnings-as-errors and fix resulting docs build failures
**PR:** #27 | **Last activity:** 2026-07-27T10:24:24Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-27 | **Labels:** documentation, optional tests, cuda tests, macos tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/27

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #25: fix: updating upstream scvi-tools
**PR:** #25 | **Last activity:** 2026-07-20T13:09:53Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-20 | **URL:** https://github.com/YosefLab/scviva-tools/pull/25

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #23: Feat:  adding DiagVI
**PR:** #23 | **Last activity:** 2026-07-14T10:09:32Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-12 | **URL:** https://github.com/YosefLab/scviva-tools/pull/23

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #22: ci: Updated github workflows for python 3.14
**PR:** #22 | **Last activity:** 2026-07-12T13:07:39Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-12 | **URL:** https://github.com/YosefLab/scviva-tools/pull/22

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #21: docs: preprocessing script for scviva
**PR:** #21 | **Last activity:** 2026-07-09T16:12:22Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-09 | **URL:** https://github.com/YosefLab/scviva-tools/pull/21

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #20: fix: harreman for pandas 3
**PR:** #20 | **Last activity:** 2026-07-08T13:03:50Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-08 | **Labels:** optional tests, cuda tests, macos tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/20

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #17: tests: test for CUDA
**PR:** #17 | **Last activity:** 2026-07-06T12:54:08Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-06 | **Labels:** cuda tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/17

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #16: fix:  revision of CCC
**PR:** #16 | **Last activity:** 2026-07-05T10:51:33Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-03 | **URL:** https://github.com/YosefLab/scviva-tools/pull/16

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #11: feat: Feat/sparl imaging
**PR:** #11 | **Last activity:** 2026-07-05T07:37:41Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-01 | **URL:** https://github.com/YosefLab/scviva-tools/pull/11

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #15: update DestVI_tutorial.ipynb
**PR:** #15 | **Last activity:** 2026-07-03T02:25:11Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-03 | **URL:** https://github.com/YosefLab/scviva-tools/pull/15

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #14: feat: Harreman
**PR:** #14 | **Last activity:** 2026-07-02T15:58:32Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-02 | **Labels:** optional tests | **URL:** https://github.com/YosefLab/scviva-tools/pull/14

based on https://github.com/scverse/scvi-tools/pull/3806

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #10: docs: adding HTML diagram block
**PR:** #10 | **Last activity:** 2026-07-02T07:49:13Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-01 | **URL:** https://github.com/YosefLab/scviva-tools/pull/10

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #13: feat: generalize ResolVIPredictiveMixin → SpatialPredictiveMixin; add SCVIVA predictive tests and DE tests
**PR:** #13 | **Last activity:** 2026-07-02T07:49:03Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-07 | **URL:** https://github.com/YosefLab/scviva-tools/pull/13

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #9: Adding Tangram after converted to torch
**PR:** #9 | **Last activity:** 2026-05-28T08:45:31Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-05-28 | **URL:** https://github.com/YosefLab/scviva-tools/pull/9

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #7: chore: rename package from spatialvi-tools to scviva-tools
**PR:** #7 | **Last activity:** 2026-04-29T12:03:54Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-04-29 | **URL:** https://github.com/YosefLab/scviva-tools/pull/7

## Summary

- Rename PyPI distribution `spatialvi-tools` → `scviva-tools`
- Rename importable module `spatialvi` → `scviva` (`src/spatialvi/` → `src/scviva/`)
- Update all imports, docs, GitHub workflows, issue templates, Dockerfile, and tutorial notebooks
- Reduce `max_epochs=2` → `max_epochs=1` in all test train calls (faster CI)
- Remove spurious `accelerator="cpu"` from tests that don't verify CPU inference; keep only in `test_*_get_latent_*_cpu` tests

## Test plan

- [x] All 83 tests pass locally after rename
- [x] Pre-commit hooks pass (ruff, codespell, pyproject-fmt, etc.)
- [x] No remaining `spatialvi` module-name references outside CHANGELOG and historical docs

🤖 Generated with [Claude Code](https://claude.com/claude-code)

## #6: chore: remove dead code and fix dependency declarations
**PR:** #6 | **Last activity:** 2026-04-13T13:00:32Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-04-13 | **URL:** https://github.com/YosefLab/scviva-tools/pull/6

## Summary

- **Drop MLflow + JAX** from `SpatialviConfig` (`_settings.py`): `mlflow_set_tracking_uri`, `mlflow_set_experiment`, `jax_preallocate_gpu_memory`, XLA env-var writes in the `seed` setter, and the now-unused `import os`
- **Remove stale dev comments**: Task 20/21 process notes left in `model/__init__.py` and `_spatial_base.py`
- **Delete `train/_config.py`**: was a dead re-export of scvi's `TrainerConfig`/`TrainingPlanConfig` with no consumers; simplified `train/__init__.py`
- **Remove `plot_spatial_predictions()`**: trivial one-liner alias around `plot_spatial_embedding` with no added logic
- **Deduplicate lazy model map**: `spatialvi/__init__.py` now delegates to `spatialvi.model` instead of independently mapping the same 4 model paths
- **Fix `pyproject.toml`**: add `scikit-learn>=1.4` to core deps (used in SCVIVA DE machinery and ResolVI `_prepare_data`); remove `scikit-learn`, `anndata`, and `scanpy` from `test` extras (first was in wrong group, latter two are already core)

## Test plan

- [x] All 78 tests pass after each batch of removals
- [x] Pre-commit hooks (ruff, pyproject-fmt) pass

🤖 Generated with [Claude Code](https://claude.com/claude-code)

## #5: fix(bugs): correct ct_weight key lookup in RNADeconv and y.type crash in JVAE gene-label dispersion
**PR:** #5 | **Last activity:** 2026-04-12T14:11:51Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-04-12 | **URL:** https://github.com/YosefLab/scviva-tools/pull/5

- RNADeconv.__init__: read model_kwargs['ct_weight'] instead of model_kwargs['ct_prop']; the mismatched key caused a KeyError whenever ct_weight was passed, making class-reweighted training unusable
- JVAE.generative: replace y.type.squeeze(-1) with y.squeeze(-1).long() for the gene-label dispersion branch; y.type is Python's built-in type() bound on the tensor object, not the label tensor, so any run with dispersion='gene-label' crashed before reaching one_hot encoding
- Add regression tests for both fixes (78/78 pass)

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #4: feat(models): add GIMVI and Stereoscope with SpatialBaseModel integration
**PR:** #4 | **Last activity:** 2026-04-12T13:55:52Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-04-12 | **URL:** https://github.com/YosefLab/scviva-tools/pull/4

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing

- [ ] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [ ] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #3: Fix/readthedocs build
**PR:** #3 | **Last activity:** 2026-03-25T19:54:58Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-03-25 | **URL:** https://github.com/YosefLab/scviva-tools/pull/3

## Description

Brief description of changes and motivation.

## Type of Change

- [ ] Bug fix
- [x] New feature
- [x] Documentation update
- [ ] Refactoring

## Testing

- [x] Tests pass locally (`pytest tests/ -v`)
- [ ] New tests added for new functionality

## Checklist

- [x] Code follows project style (`ruff check src/ tests/`)
- [ ] Documentation updated if needed
- [ ] CHANGELOG.md updated

## #2: test: add DestVI RAPIDS tuple-return regression test
**PR:** #2 | **Last activity:** 2026-03-25T19:41:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-03-25 | **Labels:** codex | **URL:** https://github.com/YosefLab/scviva-tools/pull/2

### Motivation

- Prevent a regression where `DestVI.get_latent_representation(return_dist=True, backend="rapids")` collapses the documented `(mean, var)` tuple into a single array when the RAPIDS path is taken.

### Description

- Added a unit test `test_destvi_get_latent_dist_rapids_preserves_tuple` to `tests/model/test_destvi.py` that asserts the RAPIDS branch returns a tuple of `(mean, var)` with matching shapes.
- The test injects a lightweight `cupy` shim via `monkeypatch` (`monkeypatch.setitem(sys.modules, "cupy", types.SimpleNamespace(asarray=np.asarray))`) so the RAPIDS code path can be exercised without requiring the real CuPy dependency.
- Added the necessary imports (`sys`, `types`) to the test file and kept the test self-contained and small.

### Testing

- Running `pytest -q tests/model/test_destvi.py -k rapids_preserves_tuple` without `PYTHONPATH=src` failed due to `ModuleNotFoundError: No module named 'spatialvi'` as expected in that environment.
- Running `PYTHONPATH=src pytest -q tests/model/test_destvi.py -k rapids_preserves_tuple` executed the new test and succeeded (`1 passed`).

------
[Codex Task](https://chatgpt.com/codex/tasks/task_e_69c434a1f12c8330994384d5c10c5ef0)

## #1: feat: add spatialvi-tools v0.1.0 — DestVI, ResolVI, and scVIVA with shared spatial base infrastructure
**PR:** #1 | **Last activity:** 2026-03-25T19:39:26Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2026-03-25 | **URL:** https://github.com/YosefLab/scviva-tools/pull/1

**@ori-kron-wis on `src/spatialvi/model/_destvi.py`:** @codex address that feedback

**@ori-kron-wis on `src/spatialvi/model/_destvi.py`:** @codex address that feedback
