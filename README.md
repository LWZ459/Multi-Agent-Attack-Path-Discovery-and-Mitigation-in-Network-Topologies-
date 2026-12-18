```markdown
# Multi-Agent Attack Path Discovery & Mitigation

**Course:** CSc 59867-E: Senior Project II (Fall 2026)  
**Team:** Linwei Zheng & Johir Hossain  
**Institution:** The City College of New York (CUNY)

## Project Overview
This project implements a Multi-Agent Reinforcement Learning (MARL) system to simulate network attacks and automated defense on an 8-node network topology.

*   **The Explorer (Attacker):** Uses a **Deep Q-Network (DQN)** to navigate the 8-node graph and find a high-risk path to the target database, using port risk scores extracted from CICIDS2017 traffic data.
*   **The Defender:** Uses **Proximal Policy Optimization (PPO)** to observe the network and mitigate the attack by selecting an edge to block.

*   **Note on Data Formatting:** `data_loader.py` is designed to parse the CICIDS2017 MachineLearningCSV format (and the Zenodo cleaned subset included in `data/`). If you use a different CSV file, you may need to adjust the column parsing in `data_loader.py`.

## Repository Structure
```text
├── data/
│   ├── README.md                  # Data source and usage notes
│   └── capture_bf_cleaned.csv     # Cleaned CICIDS2017 subset (Brute Force) used for demo
├── src/
│   ├── data_loader.py             # Parses the dataset to extract destination-port risk scores
│   ├── graph_builder.py           # Constructs the 8-node NetworkX graph and prints the Adjacency Matrix
│   ├── network_env.py             # Custom Gymnasium environment (sandbox) for the RL agents
│   ├── test_environment.py        # Unit tests for the environment and graph
│   └── main.py                    # Master script to train and test the DQN and PPO agents
├── AI_use.md                      # AI usage disclosure and team contribution breakdown
├── LICENSE                        # MIT License
├── README.md                      # Project documentation
└── requirements.txt               # Required Python libraries
```

## Prerequisites & Installation
To run this project, you need Python 3.8+ installed.

1. Clone the repository:
```bash
git clone https://github.com/LWZ459/Multi-Agent-Attack-Path-Discovery-and-Mitigation-in-Network-Topologies-.git
cd Multi-Agent-Attack-Path-Discovery-and-Mitigation-in-Network-Topologies-
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```
If you do not have `requirements.txt`, install directly with:
```bash
pip install gymnasium networkx pandas pyarrow stable-baselines3 shimmy
```

## How to Run the Simulation
1. Make sure the dataset file is inside the `data/` folder (for example, `data/capture_bf_cleaned.csv`, or one of the official CICIDS2017 daily CSVs such as `data/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv`).
2. Open `src/main.py` and check the file path passed to `get_port_risk_scores(...)`:
```python
risk_scores = get_port_risk_scores('data/capture_bf_cleaned.csv')
```
3. Run the main script from the repository root:
```bash
python src/main.py
```

If the dataset file is not found, `data_loader.py` falls back to default port risk scores so the environment still runs.

## Unit Testing
To verify that the Gymnasium environment and graph structures are functioning correctly, run:

```bash
cd src
python -m unittest test_environment.py
```
(Or run `python test_environment.py` directly.)

## How the Algorithm Works
*   **DQN Reward Shaping:** The Explorer receives `+100 * risk_score` when it reaches the database, `-10` for invalid moves, loops, or entering dead ends (like `file_server` or `admin_pc`), and `+0.5` for moving to a new valid node.
*   **PPO Defender:** The Defender selects an edge to block after the Explorer finds a path. The code includes a penalty term intended to discourage blocking edges needed for benign traffic, though the current graph does not include an explicit benign-traffic model.
*   **Ablation Study:** `AblatedNetworkAttackEnv` strips away the CICIDS2017 risk scores (flat `+100` reward on reaching the database) to compare behavior with and without the port-based scores.

## Dataset Sources
*   **Official CICIDS2017 Dataset:** Canadian Institute for Cybersecurity, University of New Brunswick  
    https://www.unb.ca/cic/datasets/ids-2017.html
*   **Cleaned Subset (Zenodo):** Enriched CICIDS2017 Web Attacks Dataset  
    https://zenodo.org/records/22330225 *(update this URL to the exact Zenodo record you downloaded from)*

## Presentation Slides
1. [Final Presentation Slides](https://docs.google.com/presentation/d/1rKqTq-TDEP7kCK51qjMme42I8FgTh8Xihi0o2Zqhr0Q/edit)
2. [Alternate Slides](https://docs.google.com/presentation/d/1N7_QJrRWnOo6EI3nR7XuYNGSKO7N4OxNITo8eOoE6Uk/edit)
3. [Earlier Draft Slides](https://docs.google.com/presentation/d/14DQoX5j0Kbp8ShttUN9NZtQMBsrCIcyPY8E_jj921PE/edit)

## License
This project is licensed under the MIT License. See the `LICENSE` file for full details.

Copyright (c) 2026 Linwei Zheng & Johir Hossain
```
