# AI Usage Disclosure

### 1. Overall Estimate
We estimate that AI assistance accounts for **roughly 30% to 35%** (about 3.5 out of 10) of the total project work, mainly used for syntax checking, debugging error messages, and formatting the final LaTeX/Markdown documentation. The core code logic, environment design, and experimental execution were written and verified by the team.

### 2. Linwei Zheng (Data Pipeline, Graph, Gymnasium Setup, BFS)
- **AI Contribution (~30%):** Helped troubleshoot Python/pandas errors (such as `latin1` CSV encoding and whitespace stripping in `data_loader.py`) and suggested boilerplate for `nx.to_numpy_array(G)`.
- **Student Contribution (~70%):** Designed the CICIDS2017 port risk calculation, built the 8-node NetworkX topology, implemented `network_env.py` step/reward logic, and wrote the BFS baseline.

### 3. Johir Hossain (DQN Explorer, PPO Defender, Ablation, Evaluation)
- **AI Contribution (~35%):** Assisted with `Stable-Baselines3` API syntax, parameter lookup (`learning_starts`, `exploration_fraction`), and fixing reward-loop bugs in the environment.
- **Student Contribution (~65%):** Implemented and trained the DQN/PPO agents, designed the `AblatedNetworkAttackEnv`, ran multi-dataset tests, and analyzed the results.

### 4. Joint Work (Integration, Reward Design, Report)
- **AI Contribution (~30%):** Helped polish grammar and structure of the written report and presentation outline.
- **Student Contribution (~70%):** Jointly designed the reward penalties (+100*risk, -10 dead ends, +0.5 exploration), integrated the files in `main.py`, ran the Colab experiments, and verified all reported limitations and results.
