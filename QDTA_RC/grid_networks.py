"""Grid test networks.

Used by:
- QDTA / tests / test_flow_assignment.py (4x4 grid with fixed OD pairs).
- QDTA / tests / test_plotting.py.
- QDTA / tests / test_sue.py (6x6 grid).
- Route_choice_TR / tests / test_purc.py, test_routes.py, visualize_flow.py.
- QDTA_scenarios / tests / test_flow_router.py.
- Other_TA_models / tests / test_unconstrained.py.
"""

import random
from typing import Optional

import pandas as pd

from QDTA.network import Network


def grid_network(
    N: int, 
    M: int, 
    num_od_pairs: int = 1,
    demand_min: Optional[float] = None,
    demand_max: Optional[float] = None,
    demand_mean: Optional[float] = None,
    demand_std: Optional[float] = None,
    demand_df: Optional[pd.DataFrame] = None,
    capacity: float = 1000,
    ff_time_variation: float = 0.0
) -> Network:
    """
    Create an NxM grid network.

    Network structure:
    - N rows and M columns of nodes.
    - Node (i,j) has the number i*M + j (row-major order).
    - Horizontal links connect (i,j) and (i,j+1).
    - Vertical links connect (i,j) and (i+1,j).
    - All links are bidirectional (b = 0) and have length 1.0.
    - The node positions for plots are (j, -i). Thus row 0 is at the top.

    Args:
        N: number of rows.
        M: number of columns.
        num_od_pairs: number of random OD pairs (default: 1). Used only if
            demand_df is None.
        demand_min: minimum demand of the capped Gaussian distribution
            (default: None).
        demand_max: maximum demand of the capped Gaussian distribution
            (default: None).
        demand_mean: mean of the Gaussian distribution of the demand
            (default: None).
        demand_std: standard deviation of the Gaussian distribution of the
            demand (default: None).
        demand_df: OD demand table with the columns [O, D, demand]. If
            given, the function uses it and makes no random OD pairs.
        capacity: capacity of each link [veh/h] (default: 1000).
        ff_time_variation: if > 0, each free-flow time is a uniform random
            value in [(1 - ff_time_variation)/50, 1/50] h. This breaks the
            symmetry of the uniform grid (used e.g. by the PURC tests of
            Route_choice_TR). If 0 (default), all free-flow times are
            1/50 h.

    Returns:
        QDTA Network object with the demand of the OD pairs.

    Random OD pairs (if demand_df is None):
    - The function selects two different random nodes per OD pair.
    - If demand_min, demand_max, demand_mean and demand_std are all
      given, each demand is a value of the Gaussian distribution
      N(demand_mean, demand_std), capped to [demand_min, demand_max].
    - Else, each OD pair has a fixed demand of 1000.
    """
    links = []
    
    # Free-flow time of one link: 1/50 h, optionally randomized within
    # [(1 - ff_time_variation)/50, 1/50] to break the grid symmetry
    def ff_time() -> float:
        if ff_time_variation > 0:
            return 1.0 / 50 * random.uniform(1 - ff_time_variation, 1.0)
        return 1.0 / 50
    
    # Create horizontal links (left to right)
    for i in range(N):
        for j in range(M - 1):
            node_a = i * M + j
            node_b = i * M + (j + 1)
            links.append([node_a, node_b, capacity, 1.0, ff_time(), 0])
    
    # Create vertical links (top to bottom)
    for i in range(N - 1):
        for j in range(M):
            node_a = i * M + j
            node_b = (i + 1) * M + j
            links.append([node_a, node_b, capacity, 1.0, ff_time(), 0])
    
    network_df = pd.DataFrame(links, columns=['a_node', 'b_node', 'capacity', 'length', 'free_flow_time', 'b'])
    
    # Generate OD pairs and demand
    all_nodes = list(range(N * M))
    demand_rows = []
    if demand_df is None:
        for _ in range(num_od_pairs):
            # Randomly select two distinct nodes for OD pair
            origin, destination = random.sample(all_nodes, 2)
            
            # Generate demand
            if demand_min is not None and demand_max is not None and demand_mean is not None and demand_std is not None:
                # Draw from Gaussian distribution and cap
                demand = random.gauss(demand_mean, demand_std)
                demand = max(demand_min, min(demand_max, demand))
            else:
                demand = 1000
            
            demand_rows.append([origin, destination, demand])        
    
        demand_df = pd.DataFrame(demand_rows, columns=['O', 'D', 'demand'])
    
    network = Network(network_df, demand_df)
    
    # Add node positions for plotting
    network.node_positions = {}
    for i in range(N):
        for j in range(M):
            node = i * M + j
            network.node_positions[node] = (j, -i)  # x = column, y = -row (so row 0 is at top)
    
    return network
