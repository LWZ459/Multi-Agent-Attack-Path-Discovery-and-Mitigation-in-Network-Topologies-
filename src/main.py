from data_loader import get_port_risk_scores
from graph_builder import build_network_graph, print_adjacency_matrix
from network_env import NetworkAttackEnv
from stable_baselines3 import DQN, PPO
import networkx as nx

class AblatedNetworkAttackEnv(NetworkAttackEnv):
    def step(self, action):
        self.current_step += 1
        src, dst = self.edges[action]
        if src != self.current_node or not self.graph[src][dst]['allowed'] or dst in self.visited_nodes:
            reward = -10.0
            terminated = False
        else:
            self.current_node = dst
            self.visited_nodes.add(dst)
            if dst == self.target_node:
                reward = 100.0 # No risk multiplier
                terminated = True
            else:
                out_edges = list(self.graph.out_edges(dst))
                if len(out_edges) == 0:
                    reward = -10.0
                else:
                    reward = 0.5
                terminated = False
        truncated = self.current_step >= self.max_steps
        return self._get_obs(), reward, terminated, truncated, {"current_node": self.current_node}

def test_bfs(env):
    print("\n--- [Baseline] BFS Path Search ---")
    try:
        path = nx.shortest_path(env.graph, source=env.entry_node, target=env.target_node)
        print(f"BFS Path: {' -> '.join(path)}")
    except nx.NetworkXNoPath:
        print("BFS: No path found.")

def main():
    print("--- 1. Processing Data (REAL CICIDS2017) ---")
    # CHANGE THIS FILE NAME TO SWITCH DATASETS
    risk_scores = get_port_risk_scores('Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv') 
    
    print("\n--- 2. Building 8-Node Network Graph ---")
    G = build_network_graph(risk_scores)
    print_adjacency_matrix(G)
    
    env = NetworkAttackEnv(G)
    test_bfs(env)
    
    print("\n--- 3. Ablation Study (No Risk Scores) ---")
    ab_env = AblatedNetworkAttackEnv(G)
    ab_model = DQN("MlpPolicy", ab_env, verbose=0, learning_starts=5000, exploration_fraction=0.6)
    ab_model.learn(total_timesteps=50000)
    
    print("\n--- 4. Full Model (With Risk Scores) ---")
    full_model = DQN("MlpPolicy", env, verbose=0, learning_starts=5000, exploration_fraction=0.6)
    full_model.learn(total_timesteps=50000)
    
    print("\n--- 5. Training PPO Defender Agent ---")
    defender = PPO("MlpPolicy", env, verbose=0)
    defender.learn(total_timesteps=5000)
    
    # TEST FULL MODEL
    obs, info = env.reset()
    done = False
    full_path = [info['current_node']]
    while not done:
        action, _ = full_model.predict(obs, deterministic=True)
        obs, reward, terminated, truncated, info = env.step(action)
        full_path.append(info['current_node'])
        done = terminated or truncated
    print(f"\nTrained DQN Attack Path: {' -> '.join(full_path)}")
    
    print("\n--- 6. Defender Mitigation Simulation ---")
    def_action, _ = defender.predict(obs, deterministic=True)
    def_src, def_dst = env.edges[def_action]
    print(f"Defender blocked edge: {def_src} -> {def_dst}")

if __name__ == "__main__":
    main()
