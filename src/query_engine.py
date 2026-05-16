def find_related(user_input: str, graph):
    """
    Extract relevant nodes from graph based on user input
    """

    try:
        user_input = user_input.lower()

        matched_nodes = []

        # Loop through graph nodes (convert to string safely)
        for node in graph.nodes():
            node_str = str(node).lower()

            if node_str in user_input:
                matched_nodes.append(node)

        # If no matches found
        if not matched_nodes:
            return None

        # Collect neighbors
        results = []

        for node in matched_nodes:
            neighbors = list(graph.neighbors(node))[:10]  # limit for performance

            results.append({
                "node": node,
                "related": neighbors
            })

        return str(results)

    except Exception as e:
        return f"Query Error: {str(e)}"