import networkx as nx
import numpy as np

def build_network_graph(risk_scores):
    G = nx.DiGraph()
    
    # 1. 8-Node Topology
    nodes = [
        "web_server", "router", "workstation_1", "workstation_2", 
        "app_server", "file_server", "database", "admin_pc"
    ]
    G.add_nodes_from(nodes)
    
    # 2. Edges with Risk Scores
    G.add_edge("web_server", "router", port=80, risk_score=risk_scores.get(80, 0.4), allowed=True)
    G.add_edge("router", "app_server", port=8080, risk_score=risk_scores.get(8080, 0.5), allowed=True)
    G.add_edge("router", "workstation_1", port=22, risk_score=risk_scores.get(22, 0.8), allowed=True)
    G.add_edge("app_server", "database", port=3306, risk_score=risk_scores.get(3306, 0.9), allowed=True)
    G.add_edge("workstation_1", "workstation_2", port=22, risk_score=risk_scores.get(22, 0.8), allowed=True)
    G.add_edge("workstation_2", "database", port=3306, risk_score=risk_scores.get(3306, 0.9), allowed=True)
    G.add_edge("app_server", "file_server", port=443, risk_score=risk_scores.get(443, 0.3), allowed=True)
    G.add_edge("workstation_1", "admin_pc", port=22, risk_score=risk_scores.get(22, 0.8), allowed=True)
    
    return G

def print_adjacency_matrix(G):
    nodes = list(G.nodes())
    matrix = nx.to_numpy_array(G, nodelist=nodes)
    print("\n--- Network Adjacency Matrix ---")
    print(f"Nodes: {nodes}")
    print(matrix)
