import requests

"""
This script generates a random Joking Hazzard comic strip URL using the Explosm API.
"""

def joking_hazzard_generate():
    """Generates and prints a random Joking Hazzard comic strip URL."""
    url = "https://explosm.net/api/get-random-panels"
    response = requests.get(url, timeout=10)
    panel_1 = response.json()["panels"][0]["slug"]
    panel_2 = response.json()["panels"][1]["slug"]
    panel_3 = response.json()["panels"][2]["slug"]
    print("https://explosm.net/rcg/" + panel_1 + panel_2 + panel_3)

if __name__ == "__main__":
    joking_hazzard_generate()
