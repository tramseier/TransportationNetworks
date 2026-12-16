# AGENTS.md — notes for coding agents

This repo is a fork of the public TNTP data repo (github.com/bstabler/TransportationNetworks). Do not change `README.md` and the network folders for the QDTA work. They come from upstream.

The fork adds one Python package: `QDTA_RC/` (test networks and demands). It is one of five linked repos: QDTA, Route_choice_TR, TransportationNetworks/QDTA_RC, QDTA_scenarios, Other_TA_models. All are side by side in the same parent folder.

The full map (import edges, hidden contracts, install order, what to test after a change) is ONE file in the QDTA repo: `../QDTA/.serena/memories/repo_ecosystem.md`. Read it before you change `QDTA_RC`.

Points specific to `QDTA_RC`:

- All 4 modules import `QDTA.network.Network`. They build networks with `Network(network_df, demand_df)` and set `network.node_positions`. If the `Network` class changes in QDTA, change these modules in the same session.
- `QDTA_RC` has no tests of its own. The tests of QDTA, Route_choice_TR, QDTA_scenarios and Other_TA_models use it. After a change here, run `pytest` in each of these repos, inside the repo's own `.venv/`.
- `pyproject.toml` declares no dependencies. Install it editable in the `.venv/` of the repo that uses it: `pip install -e ../TransportationNetworks/QDTA_RC`.
- The TNTP files of this repo (e.g. `SiouxFalls/`) are read by the TNTP loader in `QDTA_scenarios.tntp`, not by `QDTA_RC`.

This repo has no `.ai/` logs and no serena memories. Record changes here in the `.ai/PROGRESS.md` of the repo of the session.
