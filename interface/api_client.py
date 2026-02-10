import requests
from config import API_URL

def get_destinations():
    response = requests.get(f"{API_URL}/destinations")
    if response.status_code == 200:
        return response.json()
    return []

def add_destination(name, country, notes, category="culture", estimated_cost=0, priority=1, visited=False, favourite=False):
    payload = {
        "name": name,
        "country": country,
        "category": category,
        "estimated_cost": estimated_cost,
        "priority": priority,
        "visited": visited,
        "notes": notes,
        "favourite" : favourite
    }
    r = requests.post(f"{API_URL}/destinations", json=payload)
    if r.status_code == 200 or r.status_code == 201:
        return True, ""
    return False, r.text

def toggle_favourite(dest_id, fav):
    requests.put(f"{API_URL}/destinations/{dest_id}", json={"favourite": fav})

def get_rule_based_recommendations():
    response = requests.get(f"{API_URL}/destinations/recommended")
    if response.status_code == 200:
        return response.json()
    return []

def update_destination(dest_id, data):
    # data is a dictionary containing the updated fields
    r = requests.put(f"{API_URL}/destinations/{dest_id}", json=data)
    if r.status_code == 200:
        return True, ""
    return False, r.text
    
def delete_destination(dest_id):
    r = requests.delete(f"{API_URL}/destinations/{dest_id}")
    if r.status_code == 200 or r.status_code == 204:
        return True, ""
    return False, r.text

def get_recommendations(source="rule"):
    if source == "rule":
        return get_rule_based_recommendations()
    return get_llm_recommendations()

def get_llm_recommendations():
    raise NotImplementedError("LLM recommendations – EX3")

def get_favorites():
    """Get all favorite destinations"""
    try:
        r = requests.get(f"{API_URL}/favorites/")
        r.raise_for_status()
        return r.json()
    except Exception as e:
        return []


def toggle_favourite(destination_id: int):
    try:
        resp = requests.post(f"{API_URL}/favorites/{destination_id}")
        resp.raise_for_status()
        return True, "Toggled favorite!"
    except requests.HTTPError as e:
        return False, f"HTTP Error: {e}"
    except Exception as e:
        return False, str(e)