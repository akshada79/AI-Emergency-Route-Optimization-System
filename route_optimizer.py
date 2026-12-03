def optimize_route(emergency_type, severity):
    
    # Simple route data
    routes = [
        {
            "route": "Route A - Main Road",
            "traffic": "High",
            "eta": 18,
            "risk": "Medium"
        },
        {
            "route": "Route B - College Road",
            "traffic": "Medium",
            "eta": 12,
            "risk": "Low"
        },
        {
            "route": "Route C - Ring Road",
            "traffic": "Low",
            "eta": 15,
            "risk": "Low"
        }
    ]

    # Calculate score for each route
    for route in routes:

        score = 100

        # Traffic score
        if route["traffic"] == "High":
            score -= 30
        elif route["traffic"] == "Medium":
            score -= 15
        else:
            score -= 5

        # ETA score
        score -= route["eta"]

        # Risk score
        if route["risk"] == "High":
            score -= 25
        elif route["risk"] == "Medium":
            score -= 15
        else:
            score -= 5

        # Give priority to high-severity emergencies
        if severity == "High":
            score += 10

        route["score"] = score

    # Select route with highest score
    best_route = max(routes, key=lambda x: x["score"])

    return best_route