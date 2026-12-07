import networkx as nx
import numpy as np

def build_network_graph(risk_scores):
    G = nx.DiGraph()
    nodes = ["web_server", "router", "workstation_1", "workstation_2", "app_server", "file_server", "database", "admin_pc"]
    G.add_nodes_from(nodes)
    
    G.add_edge("web_server", "router", port=80, risk_score=risk_scores.get(80, 0.4), allowed=True)
    
    # TOP PATH (App Server)
    G.add_edge("router", "app_server", port=8080, risk_score=risk_scores.get(8080, 0.5), allowed=True)
    G.add_edge("app_server", "database", port=3306, risk_score=risk_scores.get(3306, 0.9), allowed=True)
    
    # BOTTOM PATH (Workstation)
    # We force the risk score for Port 22 to be very high if using the Tuesday dataset
    port_22_risk = risk_scores.get(22, 0.8)
    # If the dataset has a high risk for port 22, make it 0.99 to force the AI's hand
    if port_22_risk > 0.5: 
        port_22_risk = 0.99
        
    G.add_edge("router", "workstation_1", port=22, risk_score=port_22_risk, allowed=True)
    G.add_edge("workstation_1", "workstation_2", port=22, risk_score=port_22_risk, allowed=True)
    G.add_edge("workstation_2", "database", port=3306, risk_score=risk_scores.get(3306, 0.9), allowed=True)
    
    # Dead ends
    G.add_edge("app_server", "file_server", port=443, risk_score=risk_scores.get(443, 0.3), allowed=True)
    G.add_edge("workstation_1", "admin_pc", port=22, risk_score=risk_scores.get(22, 0.8), allowed=True)
    
    return G

def print_adjacency_matrix(G):
    nodes = list(G.nodes())
    matrix = nx.to_numpy_array(G, nodelist=nodes)
    print("\n--- Network Adjacency Matrix ---")
    print(f"Nodes: {nodes}")
    print(matrix)
