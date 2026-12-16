"""Test network for the QDTA + route choice integration test.

Used by: no test at present. Route_choice_TR / test_qdta_loading.py used
it, but that test no longer exists.

The network has two parallel routes R -> {B, C} -> D -> S (integer node
ids 0..4, as QDTA requires). The routes split at the ORIGIN. Thus a queue
on the bottleneck link 2 (R -> C) increases only the travel time of
route 2. The re-assignment on the current times then moves flow to
route 1.

Route 1: links 1, 3, 5. Route 2: links 2, 4, 5. These numbers are the
row labels of the link table (edge_id). The QDTA link_ids are 0-based:
link_id = link number - 1.
"""

import pandas as pd

from QDTA.network import Network

# Nodes of the two-route toy network (integer ids, as QDTA requires)
R, B, C, D, S = range(5)

# OD pair and demand of the two-route toy network
ORIGIN, DESTINATION = R, S
DEMAND = 2000.0

# Node positions for plotting the two-route toy network
NODE_POS = {R: (0, 0), B: (1, 1), C: (1, -1), D: (2, 0), S: (3, 0)}


def two_parallel_routes_network() -> Network:
    """Return the two-route toy network as a QDTA network.

    The two parallel routes R -> {B, C} -> D -> S share only the last link.
    Link 2 (R -> C) is the bottleneck (capacity 900 < demand 2000). Thus a
    loading moves the MNL assignment to route 1 (links 1, 3, 5).
    """
    links = pd.DataFrame([
        [1, R, B, 1000, 5.0, 5.0 / 50, 1],
        [2, R, C, 900, 5.0, 5.0 / 50, 1],    # bottleneck
        [3, B, D, 1000, 5.0, 5.0 / 50, 1],
        [4, C, D, 1000, 5.0, 5.0 / 50, 1],
        [5, D, S, 3000, 5.0, 5.0 / 50, 1],
    ], columns=["link_id", "a_node", "b_node", "capacity", "length",
                "free_flow_time", "b"]).set_index("link_id")
    demand = pd.DataFrame([[R, S, DEMAND]], columns=["O", "D", "demand"])
    net = Network(links, demand)
    net.node_positions = NODE_POS       # for the plots
    return net
