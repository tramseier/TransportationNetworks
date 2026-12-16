"""QDTA_RC: shared test networks and demands of the linked QDTA repos.

This package defines the test networks of QDTA, Route_choice_TR,
QDTA_scenarios and Other_TA_models. Thus no repo has a copy of a network
definition. The test scripts import their networks from this package.
Each module lists the tests that use its networks.

All networks are QDTA `Network` objects (QDTA.network).
"""

from QDTA_RC.netw_loading_test_networks import (
    bidirectional_corridor_network,
    example_1_network,
    simple_merge_network,
    single_path_corridor_network,
    single_path_network,
)
from QDTA_RC.grid_networks import grid_network
from QDTA_RC.purc_test_networks import toy_network
from QDTA_RC.qdta_loading_test_networks import two_parallel_routes_network

__all__ = [
    "bidirectional_corridor_network",
    "example_1_network",
    "grid_network",
    "simple_merge_network",
    "single_path_corridor_network",
    "single_path_network",
    "toy_network",
    "two_parallel_routes_network",
]
