# Multi-Agent-Attack-Path-Discovery-and-Mitigation-in-Network-Topologies-

**Course:** CSc 59867-E: Senior Project II
**Team:** Linwei Zheng, Johir Hossain

## Overview
Our project aims to build a multi-agent AI system that discovers attack paths in a network, evaluates their risk, and applies mitigation strategies. Building on our previous work in reinforcement learning for chip design, we are shifting from a static 6x6 grid to a dynamic network graph.
- **Explorer Agent (DQN):** Learns to find the highest-risk path to a database using real-world risk scores from the CICIDS2017 dataset.
- **Defender Agent (PPO):** Learns to mitigate the attack by blocking network edges without disrupting benign traffic.

## How to Run
1. Install dependencies:
   `pip install -r requirements.txt`
2. Run the main simulation:
   `python src/main.py`

google slide link:

1. https://docs.google.com/presentation/d/1rKqTq-TDEP7kCK51qjMme42I8FgTh8Xihi0o2Zqhr0Q/edit?slide=id.h734512f4e3cb50f_0_0#slide=id.h734512f4e3cb50f_0_0

2. https://docs.google.com/presentation/d/1N7_QJrRWnOo6EI3nR7XuYNGSKO7N4OxNITo8eOoE6Uk/edit?slide=id.p#slide=id.p
