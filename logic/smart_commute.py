import osmnx as ox
import networkx as nx

def compute_smart_route(src_lat, src_lon, dst_lat, dst_lon, category):
    """
    Main Smart Routing Engine for Smart Commute App.
    Applies penalties to graph edges based on accessibility category.
    """

    # Load walkable street graph around source
    G = ox.graph_from_point(
        (src_lat, src_lon),
        dist=5000,                     # 5 km radius around source
        network_type="walk"
    )

    # Ensure lengths/speeds exist
    G = ox.add_edge_lengths(G)

    # Apply penalties for each edge
    for u, v, k, edge in G.edges(keys=True, data=True):

        penalty = 0

        # ========== WHEELCHAIR USERS ==========
        if category == "disabled":
            # No sidewalks (hard for wheelchair)
            if edge.get("sidewalk") == "no":
                penalty += 50

            # Bad road condition
            if edge.get("smoothness") in ["bad", "very_bad"]:
                penalty += 40

            # Very narrow lane
            if edge.get("width", 3) < 2:
                penalty += 50

            # Steep slopes
            if edge.get("incline") in ["up", "steep"]:
                penalty += 40

        # ========== DISABLED WITH HELPER ==========
        elif category == "disabled-helper":
            if edge.get("smoothness") == "bad":
                penalty += 20
            if edge.get("width", 3) < 2:
                penalty += 15

        # ========== PET OWNERS ==========
        elif category == "pets":
            if edge.get("dog") == "no":
                penalty += 100
            if edge.get("highway") in ["primary", "trunk"]:
                penalty += 40

        # ========== PARENTS WITH CHILDREN ==========
        elif category == "children":
            # Dark streets
            if edge.get("lit") == "no":
                penalty += 20

            # Avoid busy roads
            if edge.get("highway") in ["primary", "secondary"]:
                penalty += 30

        # ========== INFANTS / STROLLERS ==========
        elif category == "infants":
            if edge.get("smoothness") in ["bad", "very_bad"]:
                penalty += 40
            if edge.get("incline") == "steep":
                penalty += 30

        # Store penalty
        edge["penalty"] = penalty

    # Define weight function
    def weight(u, v, k, edge):
        return edge["length"] + edge.get("penalty", 0)

    # Find nearest graph nodes
    src_node = ox.nearest_nodes(G, X=src_lon, Y=src_lat)
    dst_node = ox.nearest_nodes(G, X=dst_lon, Y=dst_lat)

    # Compute best route
    route_node_list = nx.shortest_path(G, src_node, dst_node, weight=weight)

    # Convert nodes to map coordinates
    final_route = [(G.nodes[n]["y"], G.nodes[n]["x"]) for n in route_node_list]

    return final_route
