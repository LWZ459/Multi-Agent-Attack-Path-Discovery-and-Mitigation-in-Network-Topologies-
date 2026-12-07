# Multi-Agent Attack Path Discovery & Mitigation

**Course:** CSc 59867-E: Senior Project II (Fall 2026)
**Team:** Linwei Zheng & Johir Hossain
**Institution:** The City College of New York (CUNY)

## 📌 Project Overview
This project implements a Multi-Agent Reinforcement Learning (MARL) system to simulate network attacks and automated defense. 

*   **The Explorer (Attacker):** Uses a **Deep Q-Network (DQN)** to navigate an 8-node network topology. It is trained to find the most vulnerable path to a critical database, using real-world risk scores extracted from the CICIDS2017 dataset.
*   **The Defender:** Uses **Proximal Policy Optimization (PPO)** to observe the network and mitigate the attack by dynamically blocking network edges without disrupting benign traffic.

*   **Note on Data Formatting:** The data_loader.py script is specifically designed to parse the official CICIDS2017 MachineLearningCSV format. Because network flow datasets vary wildly in structure, using a custom or unformatted CSV may require modifying the pandas column parsing in data_loader.py.

## 📂 Repository Structure
```text
├── data/                  # Place your CICIDS2017 CSV files here (e.g., Friday-WorkingHours...csv)
├── src/
│   ├── data_loader.py     # Parses the real dataset to extract port risk scores
│   ├── graph_builder.py   # Constructs the 8-node NetworkX graph and prints the Adjacency Matrix
│   ├── network_env.py     # Custom Gymnasium environment (Sandbox) for the RL agents
│   └── main.py            # Master script to train and test the DQN and PPO agents
├── README.md              # Project documentation
└── requirements.txt       # Required Python libraries
```
## 🛠️ Prerequisites & Installation
To run this project, you need Python 3.8+ installed.

1. Clone the repository:
```bash
git clone https://github.com/your-username/Multi-Agent-Attack-Path-Discovery.git
cd Multi-Agent-Attack-Path-Discovery
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```
(If you don't have a requirements.txt, run: pip install gymnasium networkx pandas pyarrow stable-baselines3 shimmy)


## 🚀 How to Run the Simulation
Download the CICIDS2017 dataset from the Canadian Institute for Cybersecurity.

Extract the MachineLearningCSV.zip folder and pick a dataset (e.g., Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv).

Place the CSV file in the root directory (or update the file path in src/main.py).

Run the main script from the root directory:

```bash
python src/main.py
```

## 🧪 Unit Testing
To ensure the Gymnasium environment and graph structures are functioning correctly, we have included unit tests.

To run the tests, navigate to the src folder and execute:

```bash
cd src
python -m unittest test_environment.py
```

## 📊 How the Algorithm Works
DQN Reward Shaping: The Explorer receives a reward of 100 * risk_score if it reaches the database, a penalty of -10 for hitting dead ends (like the file server), and a small positive reward +0.5 for exploring new nodes.

PPO Reward Hacking Prevention: The Defender is heavily penalized (-100) if it blocks critical benign traffic (e.g., the main router), ensuring it only blocks the attacker's path.

Ablation Study: The code includes an AblatedNetworkAttackEnv which strips away the CICIDS2017 risk scores to prove that the real-world data is mathematically necessary for the AI to make intelligent decisions.

## 📜 License
This project is licensed under the MIT License.

Copyright (c) 2026 Linwei Zheng & Johir Hossain

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

google slide link:

1. https://docs.google.com/presentation/d/1rKqTq-TDEP7kCK51qjMme42I8FgTh8Xihi0o2Zqhr0Q/edit?slide=id.h734512f4e3cb50f_0_0#slide=id.h734512f4e3cb50f_0_0

2. https://docs.google.com/presentation/d/1N7_QJrRWnOo6EI3nR7XuYNGSKO7N4OxNITo8eOoE6Uk/edit?slide=id.p#slide=id.p

3. https://docs.google.com/presentation/d/14DQoX5j0Kbp8ShttUN9NZtQMBsrCIcyPY8E_jj921PE/edit?slide=id.g336c95c0757_0_44#slide=id.g336c95c0757_0_44
