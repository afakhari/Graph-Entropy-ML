

from graph_al.acquisition.config import AcquisitionStrategyByDataAttributeConfig, DataAttribute, AcquisitionStrategyByAPPRConfig
from graph_al.acquisition.attribute import AcquisitionStrategyByAttribute
from graph_al.data.base import Dataset
from graph_al.model.base import BaseModel
from graph_al.model.config import ModelConfig
from graph_al.model.prediction import Prediction
from graph_al.utils.ppr import approximate_ppr_scores

import torch

from typeguard import typechecked
from jaxtyping import jaxtyped, Shaped
from torch import Tensor

    
# All coverage arms share the same partition, eligibility and tie policy.
COVERAGE_SCORES = {
    DataAttribute.COMMUNITY_COVERAGE: None,
    DataAttribute.STRUCTURAL_COVERAGE: "structural",
    DataAttribute.DEGREE_COVERAGE: "degree",
    DataAttribute.SES_SCORE_COVERAGE: "ses",
    DataAttribute.ENTROPY_REDUCTION_COVERAGE: "reduction",
    DataAttribute.BOUNDARY_COVERAGE: "boundary",
    DataAttribute.H1_COVERAGE: "h1",
    DataAttribute.HYBRID_COVERAGE: "structural",
}
STRUCTURAL_SCORES = {
    DataAttribute.STRUCTURAL_ENTROPY: "structural",
    DataAttribute.STRUCTURAL_DEGREE: "degree",
    **COVERAGE_SCORES,
}


class AcquisitionStrategyByDataAttribute(AcquisitionStrategyByAttribute):
    """Select by a topology score, optionally restricted to covered communities."""

    def __init__(self, config: AcquisitionStrategyByDataAttributeConfig):
        super().__init__(config)
        self.attribute = config.attribute
        self._structural_cache = None

    def reset(self):
        self._structural_cache = None

    def _structure(self, dataset):
        import networkx as nx
        from graph_properties.node_selection import selection_scores
        edges = dataset.data.edge_index
        key = (dataset.num_nodes, edges._version)
        cached = self._structural_cache
        if cached is not None and cached[0] is edges and cached[1] == key:
            return cached[2], cached[3]
        g = nx.Graph()
        g.add_nodes_from(range(dataset.num_nodes))
        g.add_edges_from(edges.detach().cpu().t().tolist())
        g.remove_edges_from(list(nx.selfloop_edges(g)))
        kind = STRUCTURAL_SCORES[self.attribute]
        # Unrestricted degree needs no partition; coverage-only needs no score.
        if self.attribute == DataAttribute.STRUCTURAL_DEGREE:
            groups = [set(g)]
        else:
            groups = list(nx.community.greedy_modularity_communities(g, weight=None)) if g.number_of_edges() else [{v} for v in g]
        membership = torch.empty(dataset.num_nodes, dtype=torch.long)
        for i, group in enumerate(groups):
            membership[list(group)] = i
        values = None
        if kind is not None:
            scores = selection_scores(g, groups, kind)
            values = torch.tensor([scores[v] for v in range(dataset.num_nodes)], dtype=torch.float64)
        self._structural_cache = (edges, key, values, membership)
        return values, membership

    def acquire_one(self, mask_acquired, prediction, model, dataset, model_config, generator):
        if self.attribute not in COVERAGE_SCORES:
            return super().acquire_one(mask_acquired, prediction, model, dataset, model_config, generator)
        if self.balanced:
            raise ValueError("Coverage acquisition must not use unknown labels")
        pool = torch.where(self.pool(mask_acquired, model, dataset, generator))[0]
        if not pool.numel():
            raise ValueError("Empty acquisition pool")
        # A pre-specified exploration arm, not a tuned mixture.
        if self.attribute == DataAttribute.HYBRID_COVERAGE and torch.rand((), generator=generator, device=generator.device).item() < .5:
            idx = pool[torch.randint(len(pool), (1,), generator=generator, device=generator.device).item()]
            return int(idx.item()), {}
        scores, groups = self._structure(dataset)
        groups = groups.to(pool.device)
        labeled = (dataset.data.mask_train | mask_acquired).to(pool.device)
        counts = torch.bincount(groups[labeled], minlength=int(groups.max())+1)
        eligible = pool[counts[groups[pool]] == counts[groups[pool]].min()]
        if scores is None:
            idx = eligible[torch.randint(len(eligible), (1,), generator=generator, device=generator.device).item()]
        else:
            scores = scores.to(pool.device)
            idx = eligible[scores[eligible].argmax()]
        return int(idx.item()), {}

    @jaxtyped(typechecker=typechecked)
    def get_attribute(self, prediction: Prediction | None, model: BaseModel, dataset: Dataset, generator: torch.Generator,
            model_config: ModelConfig) -> Shaped[Tensor, 'num_nodes']:
        if self.attribute in STRUCTURAL_SCORES:
            scores, groups = self._structure(dataset)
            # This branch is not used for coverage-only acquisition.
            if scores is None:
                scores = torch.zeros_like(groups, dtype=torch.float64)
            return scores.to(dataset.data.mask_train_pool.device)
        match self.attribute:
            case DataAttribute.ENTROPY_VARIATION:
                from graph_al.acquisition.entropy_scores import entropy_variation_scores
                return entropy_variation_scores(dataset.data.edge_index, dataset.num_nodes).to(dataset.data.mask_train_pool.device)
            case DataAttribute.IN_DEGREE:
                return dataset.node_degrees_in.to(dataset.data.mask_train_pool.device)
            case DataAttribute.OUT_DEGREE:
                return dataset.node_degrees_out.to(dataset.data.mask_train_pool.device)
            case _:
                raise ValueError(f'Unsupported data attribute {self.attribute}')


class AcquisitionStrategyByAPPR(AcquisitionStrategyByDataAttribute):
    """ Acquires nodes with the highest approximate PPR centrality """
    def __init__(self, config: AcquisitionStrategyByAPPRConfig):
        super().__init__(config)
        self.alpha = config.alpha
        self.k = config.k
        
    @jaxtyped(typechecker=typechecked)
    def get_attribute(self, prediction: Prediction | None, model: BaseModel, dataset: Dataset, 
                      generator: torch.Generator, model_config: ModelConfig) -> Shaped[Tensor, 'num_nodes']:
        return dataset.data.get_appr_scores(self.alpha, self.k).to(dataset.data.mask_train_pool.device)