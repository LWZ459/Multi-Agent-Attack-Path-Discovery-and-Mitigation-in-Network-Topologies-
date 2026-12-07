import unittest
import networkx as nx
from network_env import NetworkAttackEnv
from graph_builder import build_network_graph

class TestNetworkEnvironment(unittest.TestCase):
    
    def setUp(self):
        """Set up the graph and environment before each test."""
        # Use dummy risk scores for testing
        dummy_risk_scores = {80: 0.5, 22: 0.8, 3306: 0.9}
        self.graph = build_network_graph(dummy_risk_scores)
        self.env = NetworkAttackEnv(self.graph)

    def test_graph_structure(self):
        """Test that the graph has 8 nodes and the correct edges."""
        self.assertEqual(self.graph.number_of_nodes(), 8)
        self.assertTrue(self.graph.has_edge("web_server", "router"))
        self.assertTrue(self.graph.has_edge("router", "database") == False) # Ensure shortcut is gone

    def test_environment_reset(self):
        """Test that resetting the environment returns the correct starting state."""
        obs, info = self.env.reset()
        self.assertEqual(info["current_node"], "web_server")
        self.assertEqual(len(obs), self.env.observation_space.shape[0])

    def test_valid_step(self):
        """Test that taking a valid action moves the agent."""
        self.env.reset()
        # Find the action index for moving from web_server to router
        action_index = self.env.edges.index(("web_server", "router"))
        
        obs, reward, terminated, truncated, info = self.env.step(action_index)
        self.assertEqual(info["current_node"], "router")
        self.assertFalse(terminated)

    def test_dead_end_penalty(self):
        """Test that the agent gets penalized for entering a dead end (file_server)."""
        self.env.reset()
        # Move to router, then to app_server, then to file_server
        action_router = self.env.edges.index(("web_server", "router"))
        self.env.step(action_router)
        
        action_app = self.env.edges.index(("router", "app_server"))
        self.env.step(action_app)
        
        action_file = self.env.edges.index(("app_server", "file_server"))
        obs, reward, terminated, truncated, info = self.env.step(action_file)
        
        # The reward for hitting a dead end should be -10.0
        self.assertEqual(reward, -10.0)
        self.assertEqual(info["current_node"], "file_server")

if __name__ == '__main__':
    unittest.main()
