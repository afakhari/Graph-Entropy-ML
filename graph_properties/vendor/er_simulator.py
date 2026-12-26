# Copyright 2022 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
import math
import random

import networkx as nx


def erdos_graph(num_vertices, edge_prob, rng=None):
  # Adapted for NetworkX and deterministic local RNG; preserve isolated nodes.
  rng = rng or random.Random()
  if not 0 <= edge_prob <= 1:
    raise ValueError('edge_prob must be in [0, 1]')
  if edge_prob == 1:
    return nx.complete_graph(num_vertices)
  g = nx.Graph()
  g.add_nodes_from(range(num_vertices))
  if edge_prob == 0.0:
    return g
  for u in range(num_vertices - 1):
    v = u + 1
    while v < num_vertices:
      r = 1.0 - rng.random()
      v = v + int(math.floor(math.log(r) / math.log1p(-edge_prob)))
      if v < num_vertices:
        g.add_edge(u, v)
        v = v + 1
  return g
