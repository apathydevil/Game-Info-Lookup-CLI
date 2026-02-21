def printNicely(data) -> list:
    results = []
    labels = {
        "name": "Name",
        "released": "Release Date",
        "rating": "Rating",
        "platforms": "Platforms",
        "genres": "Genres",
        "playtime": "Average Playtime",
    }
    for key, label in labels.items():
        if key in data:
            value = data[key]
            if key == "platforms" and isinstance(value, list):
                value = ", ".join([item['platform']['name'] for item in value])
            elif key == "genres" and isinstance(value, list):
                value = ", ".join([item['name'] for item in value])
            elif key == "playtime":
                value = f"{value} hours"
            results.append(f"{label}: {value}")
    
    return results