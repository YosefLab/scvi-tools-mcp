<!-- Source: https://github.com/scverse/scvi-tools-site/blob/HEAD/blog/2026-12-29-scvi-tools-v1p5.md -->

---
slug: scvi-tools-v1-5
title: "scvi-tools 1.5 release"
description: "scvi-tools 1.5 adds the DRVI and JointEmbeddingSCVI models and out-of-core training with annbatch, removes JAX, and rounds up DiagVI, differential abundance and fixes from the 1.4.x releases."
date: 2026-07-09
author: Ori Kronfeld
tags: [scvi-tools, release]
---

import useBaseUrl from '@docusaurus/useBaseUrl';

## Introduction

scvi-tools 1.5 adds two models for single-cell RNA-seq: DRVI, which learns latent dimensions that can be traced back to genes, and JointEmbeddingSCVI, which improves embeddings of cells with few counts. It also adds out-of-core training from AnnData files through annbatch, and removes JAX support.

This post also covers the main changes since our 1.4 release post, including DiagVI for unpaired multi-modal data, differential abundance in more models, and several fixes that affect earlier results. Features that first appeared in a 1.4.x release are marked with their version. If you use MrVI, SysVI, MultiVI, integrated gradients or scArches query mapping, please read the section on fixes before you upgrade.

<!--truncate-->

## 1. New models

### DRVI: latent dimensions you can interpret

The latent dimensions of a standard variational autoencoder usually mix several biological signals, which makes them hard to read one at a time. DRVI[^1] is an unsupervised model that encourages each dimension to capture a separate factor of variation, such as a cell identity or a signaling pathway. It does so in the decoder: the latent vector is split into groups, each group is decoded independently, and the outputs are then aggregated. This also means that the contribution of each dimension to each gene can be measured directly.

`scvi.external.DRVI` is a subclass of `SCVI` that replaces the decoder, so covariates, size factors, scArches transfer learning and the usual training arguments carry over. After training, the model can score genes for each latent dimension:

```python
import anndata as ad
from scvi.external import DRVI

DRVI.setup_anndata(adata, layer="counts", batch_key="batch")
model = DRVI(adata, n_latent=128, n_hidden=128, n_layers=2)
model.train(max_epochs=400, plan_kwargs={"n_epochs_kl_warmup": 400})

embed = ad.AnnData(model.get_latent_representation(), obs=adata.obs.copy())
model.set_latent_dimension_stats(embed, vanished_threshold=0.5)
model.calculate_interpretability_scores(embed, "OOD")
gene_scores = model.get_interpretability_scores(embed, adata)
```

<img alt="Heatmap with 16 annotated immune cell types as rows and DRVI latent dimensions as columns. Many dimensions have strong positive or negative values in only one or a few cell types." width="100%" src={useBaseUrl('img/blog-post-scvi-tools-v1p5/scrna-drvi-pipeline-6.png')} />

Figure 1: DRVI latent dimensions in an immune dataset of 9 batches from human blood and bone marrow, grouped by annotated cell type. Dimensions are sorted by the cell type they are most relevant to, and inactive dimensions are not shown. The annotations were not used in training.

scvi-tools contains the core model and its interpretability methods. The plotting functions used in the tutorial, including the one behind Figure 1, come from the separate [drvi-py](https://github.com/theislab/drvi) package.

See the [DRVI tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/DRVI_pipeline.html) and [user guide](https://docs.scvi-tools.org/en/stable/user_guide/models/drvi.html).

### JointEmbeddingSCVI: better embeddings for low-count cells

Cells with few UMIs are usually removed during quality control because their embeddings carry little biological signal. In a sample with many such cells, that can mean discarding much of the data. JointEmbeddingSCVI[^2] adds a self-supervised objective to scVI. During training, each cell is also randomly thinned to a lower depth, both versions are encoded, and a cross-correlation loss ties the two embeddings together.

The interface is the same as for `SCVI`. The main additional parameter of `scvi.external.JointEmbeddingSCVI` is `joint_embedding_weight`, the strength of the new objective. The default of 100 is a good starting point. The tutorial suggests 1000 if low-count cells still collapse into one cluster, and 10 if the effect is too strong.

The tutorial thins a dataset of human blood cells to create a tail of low-count cells, then compares the model with standard scVI.

<img alt="Two t-SNE plots, for the SCVI baseline and JointEmbeddingSCVI. Cells with fewer than 1,000 UMIs are colored by cell type over gray higher-count cells. In the SCVI plot they mostly occupy separate regions; in the JointEmbeddingSCVI plot they overlap more with the gray cells." width="100%" src={useBaseUrl('img/blog-post-scvi-tools-v1p5/scrna-jointembeddingscvi-tutorial-4.png')} />

Figure 2: Cells with fewer than 1,000 UMIs, colored by cell type, over the remaining cells in gray. With JointEmbeddingSCVI (right), more low-count cells mix with high-count cells than with standard scVI (left).

<img alt="Horizontal bar chart of the fraction of low-UMI cells assigned to the correct cell type for 18 cell types, comparing the SCVI baseline with JointEmbeddingSCVI. JointEmbeddingSCVI is higher for 12 types and lower for 6." width="100%" src={useBaseUrl('img/blog-post-scvi-tools-v1p5/scrna-jointembeddingscvi-tutorial-7.png')} />

Figure 3: Fraction of low-count cells assigned to the correct cell type by a nearest-neighbor classifier fitted on the higher-count cells in each latent space. Recovery is higher with JointEmbeddingSCVI for 12 of the 18 cell types, and lower for the other 6, including naive CD4 T cells.

The method needs high-count cells to learn from, so it will not work well if every cell has very few UMIs. It also works better with a large number of cells. Clean, high-quality data remain preferable where you can get them.

See the [JointEmbeddingSCVI tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/JointEmbeddingSCVI_tutorial.html).

### DiagVI: integrating unpaired modalities (1.4.3)

`scvi.external.DIAGVI` integrates two modalities measured in different cells, such as scRNA-seq and spatial proteomics, even when they share few features. It connects them in two ways. A guidance graph, an idea taken from GLUE[^3], records which features correspond, for example a gene and the protein it encodes. Unbalanced optimal transport then aligns the cell populations while allowing for different cell type proportions in the two datasets.

The shared latent space can be used to transfer labels, and `get_imputed_values` predicts features that were measured in only one modality. DiagVI needs extra dependencies, installed with `pip install "scvi-tools[diagvi]"`.

In this example, `adata_rna` and `adata_protein` are the two datasets, and `correspondence` is a table that pairs gene names with protein names:

```python
from scvi.external import DIAGVI

input_dict = {"rna": adata_rna, "protein": adata_protein}
guidance_graph = DIAGVI.construct_custom_guidance_graph(input_dict, correspondence)

DIAGVI.setup_anndata(
    adata_rna, layer="counts", labels_key="annotation_l2", likelihood="nb", gmm_prior=True
)
DIAGVI.setup_anndata(
    adata_protein, layer="scaled", likelihood="normal", normalize_lib=False, gmm_prior=True
)

model = DIAGVI(adatas=input_dict, guidance_graph=guidance_graph, n_latent=20)
model.train(max_epochs=50, batch_size=2048)
latents = model.get_latent_representation()
```

If the two datasets share feature names, DiagVI can build the graph itself.

<img alt="UMAPs of joint PCA, CCA, scVI, scANVI and DiagVI embeddings, colored by modality in the top row and cell type in the bottom row. RNA and protein cells overlap closely only in the DiagVI embedding." width="100%" src={useBaseUrl('img/blog-post-scvi-tools-v1p5/multimodal-diagvi-spatial-proteomics-4.png')} />

Figure 4: RNA and protein measurements from a human renal cell carcinoma sample, treated as if they came from different cells, in five embeddings. Colors show modality (top) and cell type (bottom). The two modalities align in the DiagVI latent space. Some tumor and stromal subtypes remain hard to separate.

<img alt="Bar chart of FOSCTTM scores, where lower is better. DiagVI is just under 0.10; CCA, joint PCA, scANVI and scVI are between about 0.23 and 0.29." width="100%" src={useBaseUrl('img/blog-post-scvi-tools-v1p5/multimodal-diagvi-spatial-proteomics-5.png')} />

Figure 5: FOSCTTM for the same data, computed on cells held out for validation. It measures how close the two true halves of each cell are in the embedding, and lower is better. scVI and scANVI were not designed for this kind of integration and serve as general baselines.

DiagVI is most useful when few features are shared. In the spatial transcriptomics tutorial, scANVI does slightly better when about 350 genes are shared, and DiagVI does better when only 50 are kept. DiagVI currently supports two modalities, may need its loss weights tuned, and in practice requires a GPU.

See the tutorials for [spatial proteomics](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/DiagVI_spatial_proteomics.html) and [spatial transcriptomics](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/DiagVI_spatial_transcriptomics.html), and the [user guide](https://docs.scvi-tools.org/en/stable/user_guide/models/diagvi.html).

## 2. Training on data larger than memory with annbatch

Our 1.4 post introduced custom dataloaders for LaminDB, Census and AnnCollection. Version 1.5 adds one based on annbatch[^4], which builds a sharded Zarr collection from one or more AnnData files and streams batches from disk. It is a good fit if your data are already in AnnData files but do not fit in memory.

`setup_annbatch` takes file paths and otherwise resembles `setup_anndata`. It returns an `AnnbatchDataModule`, which you pass to training and to downstream methods:

```python
import scvi

dm = scvi.model.SCVI.setup_annbatch(
    paths=["hca_subsampled_20k_filtered.h5ad"],
    layer="counts",
    labels_key="cell_type",
    categorical_covariate_keys=["cell_source", "donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
model = scvi.model.SCVI(registry=dm.registry)
model.train(datamodule=dm)

latent = model.get_latent_representation(dataloader=dm.inference_dataloader())
```

This requires `annbatch[zarrs]` version 0.2.0 or later. Custom dataloaders are still experimental, and model support varies between them.

<img alt="Two UMAPs of heart cells computed from the scVI latent space, colored by donor and by cell source. Donors and sources are mixed within most clusters." width="100%" src={useBaseUrl('img/blog-post-scvi-tools-v1p5/custom-dl-api-overview-annbatch-4.png')} />

Figure 6: UMAP of a subsampled heart cell atlas, computed from the latent space of an scVI model trained through annbatch and colored by donor and cell source. The tutorial shows the uncorrected data for comparison.

Version 1.5 also supports [rapids-singlecell](https://rapids-singlecell.readthedocs.io/en/latest/), which runs steps such as neighbor graphs, UMAP and Leiden clustering on NVIDIA GPUs with an API largely compatible with Scanpy. Install it with `pip install "scvi-tools[rapids]"`. The tutorial below reports a shorter runtime with annbatch and rapids-singlecell than the original introductory tutorial, but gives no figures. Separately, CytoVI can now use cuML for its nearest-neighbor imputation.

See the [annbatch and rapids-singlecell tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/api_overview_annbatch.html) and the [dataloader guide](https://docs.scvi-tools.org/en/stable/user_guide/use_case/custom_dataloaders.html).

## 3. Hardware support and the end of JAX

**JAX is removed in 1.5.** This includes `JaxSCVI` and the JAX version of MrVI. Use `scvi.model.SCVI` in place of `JaxSCVI`. MrVI has used PyTorch by default since 1.4.2, and Tangram now runs on PyTorch too. Saved scVI models cannot be moved between backends, so a model saved with `JaxSCVI` has to be retrained with `SCVI`, or kept in an environment with an earlier release.

Two hardware options were added in 1.4.2:

- **Apple silicon:** `scvi.model.mlxSCVI` is an experimental version of scVI built on Apple's MLX framework. It has the same high-level interface as `SCVI` but may lack some of its features.
- **TPU:** scvi-tools can run on TPUs.

Version 1.4.3 added support for Python 3.14 and pandas 3. Version 1.4.1 added MLflow support, and MuData support in hyperparameter tuning with Ray (`scvi.autotune`).

See the section on alternative backends in the [scVI user guide](https://docs.scvi-tools.org/en/stable/user_guide/models/scvi.html).

## 4. Differential abundance in more models (1.4.2)

Differential abundance asks which cell states are more common in one group of samples than in another, without first dividing cells into clusters. It was already part of MrVI. Since 1.4.2, `differential_abundance` is part of the base class shared by the VAE-based models, which makes it available in models such as totalANVI.

The method estimates the density of each sample or group in the latent space and evaluates it at every cell. You choose the grouping with `sample_key`. For large samples, `num_cells_posterior` limits the number of cells used, and so the memory needed. The result is a table of log densities, and the difference between two columns is the log ratio between two groups.

<img alt="Grouped bar chart of the mean log ratio between CMV-positive and CMV-negative donors for 13 T cell types in three tissues. CD4 TEMRA cells have the highest values in all three." width="100%" src={useBaseUrl('img/blog-post-scvi-tools-v1p5/multimodal-totalanvi-11.png')} />

Figure 7: Differential abundance between CMV-positive and CMV-negative donors, computed with totalANVI on a CITE-seq dataset of T cells. Bars show the mean log ratio per cell type in the three tissues with the strongest signal, labeled SPL, BMA and MLN. Positive values mean enrichment in CMV-positive donors. Error bars are standard errors across cells, not across donors.

Since 1.4.3, totalANVI also accepts MuData objects. See the [totalANVI tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/totalanvi.html).

## 5. Fixes that can change your results

- **MrVI in PyTorch (1.4.3):** the PyTorch model did not match the architecture of the original JAX implementation. It now does, and it works on GPU. Retrain PyTorch MrVI models that were trained before 1.4.3, and expect their results to change. An earlier fix, in 1.4.1, corrected model loading and differential expression with labels.
- **scArches query mapping (1.5.0):** mapping query data onto a reference was fixed for models that use a batch embedding (`batch_representation="embedding"`). Repeat the query mapping if you used this option.
- **Differential expression in SysVI (1.4.3) and MultiVI (1.4.1):** both were fixed. Rerun analyses made with earlier versions.
- **Integrated gradients (1.4.2):** categorical and continuous covariates were passed in the wrong order. Recompute attributions for models that use covariates.

## 6. Spatial models are moving to scVIVA-Tools

From 1.5, DestVI, gimVI, ResolVI, scVIVA, Stereoscope and Tangram are part of the separate scVIVA-Tools package and are no longer maintained in scvi-tools. They are still included in 1.5, but new spatial projects should start with [scVIVA-Tools](https://scviva-tools.readthedocs.io/en/latest/). We introduced that package in a separate post, together with the [scvi-tools MCP server](https://scvi-tools-mcp.readthedocs.io/en/latest/index.html), which gives LLM assistants access to scvi-tools documentation.

## Summary

- **New models:** DRVI for interpretable latent dimensions, JointEmbeddingSCVI for low-count cells, and DiagVI for unpaired modalities.
- **Scale and hardware:** out-of-core training with annbatch, GPU-accelerated analysis with rapids-singlecell, and support for Apple silicon and TPUs.
- **Analysis:** differential abundance in more models.
- **Before you upgrade:** JAX is gone, PyTorch MrVI models from before 1.4.3 should be retrained, and some results from SysVI, MultiVI, integrated gradients and scArches should be recomputed.

Thank you to everyone who contributed code, reported problems and wrote tutorials for these releases.

## References

[^1]: Moinfar and Theis. Disentangling cellular heterogeneity into interpretable biological factors through structured latent representations. bioRxiv, 2024. https://doi.org/10.1101/2024.11.06.622266

[^2]: Svensson. Improving SCVI for low-count cells through self-supervised augmentation. bioRxiv, 2026. https://www.biorxiv.org/content/10.64898/2026.02.11.705441v1

[^3]: Cao and Gao. Multi-omics single-cell data integration and regulatory inference with graph-linked embedding. Nature Biotechnology, 2022. https://www.nature.com/articles/s41587-022-01284-4

[^4]: Gold et al. annbatch unlocks terabyte-scale training of biological data in anndata. arXiv, 2026.
