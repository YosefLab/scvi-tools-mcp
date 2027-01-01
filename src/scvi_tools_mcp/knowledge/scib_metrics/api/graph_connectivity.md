# GRAPH_CONNECTIVITY — API Reference

**Function:** `scib_metrics.metrics._graph_connectivity.graph_connectivity`

**Signature:** `graph_connectivity(X: scib_metrics.nearest_neighbors._dataclass.NeighborsResults, labels: numpy.ndarray) -> float`

## Docstring

Quantify the connectivity of the subgraph per cell type label.

Parameters
----------
X
    A :class:`~scib_metrics.nearest_neighbors.NeighborsResults` object.
    Connected components are computed on its symmetric UMAP connectivities
    graph (:attr:`~scib_metrics.nearest_neighbors.NeighborsResults.knn_graph_connectivities`),
    matching the original scib implementation, which uses ``adata.obsp["connectivities"]``.
labels
    Array of shape (n_cells,) representing label values
    for each cell.
