<!-- Source: https://github.com/YosefLab/scviva-tools-website/blob/HEAD/blog/2026-12-29-scviva-tools-v0p1.md -->

---
slug: scviva-tools-v0-1
title: "scviva-tools 0.1: spatial models and metabolic crosstalk in one package"
description: "What the scviva-tools 0.1 series offers up to 0.1.4: Harreman, Tangram, scVIVA, ResolVI, DestVI, Stereoscope and gimVI, GPU neighbor graphs, and what to check when upgrading."
date: 2026-07-09
author: Ori Kronfeld
tags: [scviva-tools, spatial, release]
---

import useBaseUrl from '@docusaurus/useBaseUrl';

## Introduction

scviva-tools collects probabilistic models and downstream tools for spatial transcriptomics in one Python package. Our earlier post introduced the package and listed its models. This one covers the 0.1 series up to version 0.1.4 in more detail: what each main component does, what it needs as input, and what to check when upgrading.

The latest additions, both in 0.1.4, are Harreman for metabolic exchange and cell-cell communication, and Tangram for mapping single cells to spatial data. They join scVIVA, ResolVI and DestVI from 0.1.0, and gimVI and Stereoscope from 0.1.1. The package is now installed with `pip install scviva-tools`; it was previously named `spatialvi-tools`.

<!--truncate-->

## 1. Harreman: metabolic zones and cell-cell communication

[Harreman](https://docs.scviva-tools.org/en/stable/user_guide/models/harreman.html)[^1] asks which metabolic programs are active in which parts of a tissue, and which metabolites and ligands neighboring cells or spots may be exchanging. It was added in 0.1.4 under `scviva.tl.harreman`, with plotting functions in `scviva.pl.harreman`.

The analysis starts from a spatial proximity graph. Harreman finds genes whose expression is spatially autocorrelated and groups them into modules by local correlation. It then tests transporter pairs from HarremanDB and ligand-receptor pairs from CellChatDB for spatial co-expression, with parametric tests, permutation tests or both.

The example below is condensed from the mouse colon tutorial. It expects raw counts in `counts` and log-normalized values in `log_norm`. Setting `sample_key` prevents graph edges between tissue sections.

```python
from scviva.tools import HarremanAnalysis

ha = HarremanAnalysis(adata, layer_key="counts")
ha.setup(
    compute_neighbors_on_key="spatial_unrolled",
    species="mouse",
    database="both",  # HarremanDB transporters and CellChatDB pairs
    n_neighbors=5,
    sample_key="cond",
)
ha.filter_genes(model="danb", autocorrelation_filt=True)
ha.compute_gene_pairs(ct_specific=False)
ha.compute_cell_communication(
    mode="standard",
    model="danb",
    n_permutations=1000,
    test="both",
    layer_key_p_test="counts",
    layer_key_np_test="log_norm",
)
ha.select_significant_interactions(fdr_threshold=0.05, test="non-parametric")
```

<img alt="Spatial maps of seven metabolic super-module scores on two Swiss-roll sections of mouse colon, each with a different pattern of high-scoring regions" width="100%" src={useBaseUrl('img/blog-post-scviva-tools-v0p1/visium-colon-harreman-pipeline-6.png')} />

Figure 1: Scores of seven metabolic super-modules in the Visium mouse colon dataset, which contains a healthy section and one taken 14 days after peak inflammation. Yellow marks high scores. The super-modules were defined by manually merging related gene modules.

<img alt="Bubble plot of transporter and receptor gene pairs, with bubble color showing co-expression score and bubble size showing significance" width="100%" src={useBaseUrl('img/blog-post-scviva-tools-v0p1/visium-colon-harreman-pipeline-32.png')} />

Figure 2: Significant gene pairs behind six selected metabolites in the same dataset. Color shows the log10 co-expression score and size shows the negative log10 FDR from the permutation test.

Harreman also integrates outputs from DestVI, ResolVI and scVIVA. With a DestVI model, `HarremanAnalysis(st_adata, model=st_model)` builds proportion-weighted expression layers for each cell type, so interactions can be scored by sending and receiving cell type. A significant result is evidence of spatial co-expression, not a direct measurement of metabolite exchange.

Tutorials: [metabolic zonation and crosstalk in mouse colon](https://docs.scviva-tools.org/en/stable/tutorials/Visium_colon_Harreman_pipeline.html) and [DestVI with Harreman](https://docs.scviva-tools.org/en/stable/tutorials/DestVI_tutorial.html).

## 2. Tangram: mapping single cells to spatial data

[Tangram](https://docs.scviva-tools.org/en/stable/user_guide/models/tangram.html)[^2] learns a matrix that assigns each cell of an scRNA-seq dataset a probability distribution over spatial observations. You can use this matrix to project cell-type labels or gene expression into the tissue. Version 0.1.4 provides a PyTorch reimplementation as `scviva.external.Tangram`.

Two modes are available. The "cells" mode maps all cells. The "constrained" mode also learns a filter that selects cells, and needs a `target_count`, such as the number of cells estimated from image segmentation.

Tangram takes a MuData object. The two training modalities must contain the same genes in the same order, and a density prior, if given, must sum to 1.

```python
from scviva.external import Tangram

Tangram.setup_mudata(
    mdata,
    density_prior_key="density_prior",
    modalities={
        "density_prior_key": "sp_train",
        "sc_layer": "sc_train",
        "sp_layer": "sp_train",
    },
)
model = Tangram(mdata, constrained=True, target_count=target_count)
model.train()

mapper = model.get_mapper_matrix()
labels = mdata.mod["sc"].obs.cell_subclass
mdata.mod["sp"].obsm["tangram_ct_pred"] = model.project_cell_annotations(
    mdata.mod["sc"], mdata.mod["sp"], mapper, labels
)
```

Training is not mini-batched, so memory use depends on the number of cells and spatial observations. Tangram is also an optimization method rather than a generative model, so it does not provide posterior samples.

Tutorial: [spatial mapping with Tangram](https://docs.scviva-tools.org/en/stable/tutorials/tangram_scvi_tools.html).

## 3. scVIVA and ResolVI: models for single-cell resolved data

Both models are for data in which individual cells are observed, and neither is suited to Visium or Slide-seq. They address different problems, and in practice both need a GPU for fast inference.

### scVIVA: cells and their niches

[scVIVA](https://docs.scviva-tools.org/en/stable/user_guide/models/scviva.html)[^3] learns a representation of each cell from its own expression, the cell-type composition of its neighborhood, and the average expression state of neighboring cell types. It requires cell-type labels, spatial coordinates and an expression embedding, for example from scANVI or ResolVI.

Its differential expression test compares cells across niches while accounting for transcripts wrongly assigned from neighboring cells. With `niche_mode=True`, it also compares each group with its spatial neighbors, and a classifier estimates which genes are markers of the cells themselves. In the tutorial, this is used to compare endothelial cells from tumor and stromal regions of a breast cancer section:

```python
de = model.differential_expression(
    adata,
    groupby="leiden_scVIVA",
    group1="1",  # tumor endothelial cells
    group2="0",  # stromal endothelial cells
    k_nn=6,
    delta=[0.05, 0.15, 0.05, 0.05],
    niche_mode=True,
    n_samples_overall=1e5,
    fdr_target=0.2,
    pseudocounts=1e-4,
)
de.g1_g2  # results for group 1 against group 2
```

<img alt="Four spatial maps of endothelial cells in a breast cancer section, colored by expression of ESM1, KDR, SNAI1 and FOXA1" width="100%" src={useBaseUrl('img/blog-post-scviva-tools-v0p1/scviva-tutorial-10.png')} />

Figure 3: Scaled expression of four genes in endothelial cells of a Xenium breast cancer section. The tutorial highlights ESM1, KDR and SNAI1 as angiogenesis genes. FOXA1 is also upregulated in the neighbors of tumor endothelial cells, and serves as an example of a gene the procedure can filter out.

Tutorial: [scVIVA for cells and their environment](https://docs.scviva-tools.org/en/stable/tutorials/scVIVA_tutorial.html).

### ResolVI: correcting misassigned transcripts

[ResolVI](https://docs.scviva-tools.org/en/stable/user_guide/models/resolvi.html)[^4] models the observed counts of a cell as a mixture of its true expression, transcripts that belong to neighboring cells, and unspecific background. It returns corrected expression and a latent representation. In semi-supervised mode it also predicts cell types and tests for differences in niche composition.

A trained model can be updated with new data through `load_query_data`. Cell names must be unique across the reference and query datasets, and different slices should be registered as batches. ResolVI complements good cell segmentation and does not replace it.

<img alt="Two maps of the right hemisphere of a mouse brain section: all cells labeled unknown on the left, and cell types predicted by ResolVI on the right" width="100%" src={useBaseUrl('img/blog-post-scviva-tools-v0p1/resolvi-tutorial-12.png')} />

Figure 4: Label transfer with ResolVI on a Xenium mouse brain section. The model was trained on the left hemisphere and updated on the right hemisphere, whose labels were set to "unknown" (left panel). The right panel shows the predicted cell types.

Tutorial: [ResolVI for noise and bias in spatial transcriptomics](https://docs.scviva-tools.org/en/stable/tutorials/resolVI_tutorial.html).

Since 0.1.4, both models share their prediction methods through `SpatialPredictiveMixin`. It replaces `ResolVIPredictiveMixin`, so update any code that refers to the old class directly.

## 4. DestVI and Stereoscope: deconvolution of spots

A Visium spot usually contains several cells. DestVI and Stereoscope both estimate the cell-type proportions of each spot from an annotated scRNA-seq reference. Both train one model on the reference and a second on the spatial data, and return the result with `get_proportions()`.

[DestVI](https://docs.scviva-tools.org/en/stable/user_guide/models/destvi.html)[^5] also models continuous variation within each cell type. This lets you ask, for example, where B cells show an interferon response, not only where B cells are. Compared with the version in scvi-tools, DestVI in scviva-tools adds:

- Batch embeddings for correction in the single-cell reference model.
- A mixture-of-Gaussians prior in the reference model.
- An optional coarser spatial layer to guide deconvolution, which helps when spots have very few counts.
- The option to mix single-cell and spatial data to guide deconvolution.

<img alt="Three maps of mouse lymph node sections: B cells are high at the periphery, CD8 T cells in the interior, and monocytes in a few local areas" width="100%" src={useBaseUrl('img/blog-post-scviva-tools-v0p1/destvi-tutorial-5.png')} />

Figure 5: Cell-type proportions estimated by DestVI in Visium sections of mouse lymph nodes. B cells and CD8 T cells occupy distinct compartments. Values are clipped at the 99th percentile, and each panel has its own color scale.

[Stereoscope](https://docs.scviva-tools.org/en/stable/user_guide/models/stereoscope.html)[^6], added in 0.1.1, estimates proportions of discrete cell types without modeling variation within them. Use `RNAStereoscope` for the reference and `SpatialStereoscope` for the spots, both from `scviva.external`.

Tutorials: [DestVI on mouse lymph nodes](https://docs.scviva-tools.org/en/stable/tutorials/DestVI_tutorial.html) and [Stereoscope on human heart](https://docs.scviva-tools.org/en/stable/tutorials/stereoscope_heart_LV_tutorial.html).

## 5. gimVI: imputing genes missing from a spatial panel

Many spatial assays measure only a limited gene panel. [gimVI](https://docs.scviva-tools.org/en/stable/user_guide/models/gimvi.html)[^7], added in 0.1.1, learns a shared latent space for one scRNA-seq dataset and one spatial dataset, then uses it to impute genes that were measured only by sequencing.

Register each dataset with `GIMVI.setup_anndata`, create the model with `GIMVI(seq_data, spatial_data)`, and train it. `get_imputed_values()` then returns values for all sequencing genes in both datasets. The spatial genes must be a subset of the sequencing genes.

Imputation quality depends on how well the reference matches the tissue. We recommend holding out some measured genes and comparing them with their imputed values, as the tutorial does.

<img alt="Measured and imputed Lamp5 expression side by side in mouse cortex; the imputed map recovers the broad pattern but not the sharp layers" width="100%" src={useBaseUrl('img/blog-post-scviva-tools-v0p1/gimvi-tutorial-4.png')} />

Figure 6: Measured (left) and imputed (right) expression of Lamp5, a gene hidden from the spatial data during training. gimVI recovers the broad distribution, while the layers are less distinct than in the measured data.

Tutorial: [introduction to gimVI](https://docs.scviva-tools.org/en/stable/tutorials/gimvi_tutorial.html).

## 6. GPU neighbor graphs and SpatialData input

ResolVI and scVIVA both rely on spatial neighbors. Since 0.1.0, [neighbor graphs](https://docs.scviva-tools.org/en/stable/user_guide/background/spatial_methods.html) can be computed with squidpy on the CPU or with RAPIDS on the GPU, selected with `backend="rapids"`. You can also call `get_latent_representation(backend="rapids")` to get a cupy array for [downstream analysis on the GPU](https://docs.scviva-tools.org/en/stable/user_guide/use_cases/downstream_analysis.html).

To install the optional dependencies for spatial input and GPU acceleration, run `pip install "scviva-tools[spatial,rapids]"`. If your data are stored as SpatialData objects, use `setup_spatialdata()` and `from_spatialdata()`.

## 7. Upgrading and fixes

- **New package name (0.1.4):** replace `spatialvi-tools` with `scviva-tools` in your requirements and environment files. The import name is still `scviva`.
- **Stereoscope class weights (0.1.2):** passing `ct_weight` caused a `KeyError`, so training with reweighted cell types was not possible. It now works.
- **gimVI dispersion (0.1.2):** training with `dispersion="gene-label"` crashed. This option now works.
- **Tangram (0.1.4):** gene mismatches are now validated in `setup_mudata`, and filtering in `get_mapper_matrix` was corrected for `constrained=True`. If you used a development version in constrained mode, recompute the mapping matrix and anything projected from it.

The two 0.1.2 fixes concern runs that stopped with an error, so they do not change results from runs that completed.

## Summary

At version 0.1.4, scviva-tools covers niche analysis, noise correction, deconvolution, mapping, imputation and metabolic crosstalk. As a starting point, use ResolVI or scVIVA for single-cell resolved data, DestVI or Stereoscope for spots, Tangram to place reference cells in tissue, and gimVI to extend a gene panel. Harreman can follow several of these models or run directly on spatial data.

Please report problems and suggestions on [GitHub](https://github.com/YosefLab/scviva-tools).

## References

[^1]: Etxezarreta Arrastoa et al. Metabolic zonation and characterization of tissue slices with spatial transcriptomics. bioRxiv, 2025. doi:10.1101/2025.11.11.687271

[^2]: Biancalani et al. Deep learning and alignment of spatially resolved single-cell transcriptomes with Tangram. Nature Methods, 2021.

[^3]: Levy et al. scVIVA: a probabilistic framework for representation of cells and their environments in spatial transcriptomics. bioRxiv, 2025. doi:10.1101/2025.06.01.657182

[^4]: Ergen and Yosef. ResolVI - addressing noise and bias in spatial transcriptomics. bioRxiv, 2025. doi:10.1101/2025.01.20.634005

[^5]: Lopez et al. DestVI identifies continuums of cell types in spatial transcriptomics data. Nature Biotechnology, 2022. doi:10.1038/s41587-022-01272-8

[^6]: Andersson et al. Single-cell and spatial transcriptomics enables probabilistic inference of cell type topography. Communications Biology, 2020. doi:10.1038/s42003-020-01247-y

[^7]: Lopez et al. A joint model of unpaired data from scRNA-seq and spatial transcriptomics for imputing missing gene expression measurements. ICML Workshop on Computational Biology, 2019. doi:10.48550/ARXIV.1905.02269
