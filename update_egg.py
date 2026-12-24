import os
import requests
import scratchattach as scratch3

USERNAME = os.environ["SCRATCH_USER"]
PASSWORD = os.environ["SCRATCH_PASS"]
PROJECT_ID = "1454027099"

EGG_MAP = {
    "T-Rex": (1, 1),
    "Ice Dragon": (2, 2),
    "Unicorn": (3, 3),
    "Kitsune": (3, 4),
}

def get_latest_egg():
    url = "https://sanestats.com"
    res = requests.get(url)
    for egg_name in EGG_MAP.keys():
        if egg_name in res.text:
            return egg_name
    return None

def main():
    egg_name = get_latest_egg()
    if not egg_name:
        return

    rarity_id, egg_id = EGG_MAP[egg_name]
    session = scratch3.login(USERNAME, PASSWORD)
    conn = session.connect_cloud(PROJECT_ID)

    current_count = int(conn.get_var("更新回数") or 0)
    conn.set_var("レア度ID", rarity_id)
    conn.set_var("卵種類ID", egg_id)
    conn.set_var("更新回数", current_count + 1)

if __name__ == "__main__":
    main()
