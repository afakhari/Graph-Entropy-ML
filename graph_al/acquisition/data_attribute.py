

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

    
class AcquisitionStrategyByDataAttribute(AcquisitionStrategyByAttribute):
    """ Acquires by the maximum degree. """
    
    def __init__(self, config: AcquisitionStrategyByDataAttributeConfig):
        super().__init__(config)
        self.attribute = config.attribute
        self._structural_cache = None

    def reset(self):
        self._structural_cache = None
     
    def acquire_one(self, mask_acquired, prediction, model, dataset, model_config, generator):
        if self.attribute not in (DataAttribute.STRUCTURAL_COVERAGE, DataAttribute.COMMUNITY_COVERAGE):
            return super().acquire_one(mask_acquired, prediction, model, dataset, model_config, generator)
        if self.balanced:
            raise ValueError("Coverage acquisition must not use unknown labels")
        scores = self.get_attribute(prediction, model, dataset, generator, model_config)
        groups = self._structural_cache[3].to(scores.device)
        labeled = (dataset.data.mask_train | mask_acquired).to(scores.device)
        pool = torch.where(self.pool(mask_acquired, model, dataset, generator))[0]
        if not pool.numel():
            raise ValueError("Empty acquisition pool")
        counts = torch.bincount(groups[labeled], minlength=int(groups.max())+1)
        eligible = pool[counts[groups[pool]] == counts[groups[pool]].min()]
        if self.attribute == DataAttribute.COMMUNITY_COVERAGE:
            idx = eligible[torch.randint(len(eligible), (1,), generator=generator, device=generator.device).item()]
        else:
            idx = eligible[scores[eligible].argmax()]
        return int(idx.item()), {}

    @jaxtyped(typechecker=typechecked)
    def get_attribute(self, prediction: Prediction | None, model: BaseModel, dataset: Dataset, generator: torch.Generator,
            model_config: ModelConfig) -> Shaped[Tensor, 'num_nodes']:
        match self.attribute:
            case DataAttribute.STRUCTURAL_ENTROPY | DataAttribute.STRUCTURAL_COVERAGE | DataAttribute.COMMUNITY_COVERAGE:
                import networkx as nx
                from graph_properties.node_selection import node_scores
                edges = dataset.data.edge_index
                key = (dataset.num_nodes, edges._version)
                cached = self._structural_cache
                if cached is not None and cached[0] is edges and cached[1] == key:
                    return cached[2].to(dataset.data.mask_train_pool.device)
                g = nx.Graph()
                g.add_nodes_from(range(dataset.num_nodes))
                g.add_edges_from(dataset.data.edge_index.detach().cpu().t().tolist())
                g.remove_edges_from(list(nx.selfloop_edges(g)))
                groups = list(nx.community.greedy_modularity_communities(g)) if g.number_of_edges() else [{v} for v in g]
                scores = node_scores(g, groups)
                membership = torch.empty(dataset.num_nodes, dtype=torch.long)
                for i, group in enumerate(groups):
                    membership[list(group)] = i
                values = torch.tensor([scores[v] for v in range(dataset.num_nodes)], dtype=torch.float64)
                self._structural_cache = (edges, key, values, membership)
                return values.to(dataset.data.mask_train_pool.device)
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