import json
import time
import requests

# 卵の名前と (レア度ID, 卵種類ID) の対応表
# レア度ID: 1=シークレット, 2=エターナル, 3=ディバイン
EGG_MAP = {
    # シークレット (1)
    "King Snake": (1, 1),
    "T-Rex": (1, 2),
    # エターナル (2)
    "Ice Dragon": (2, 3),
    "Mosasaurus": (2, 4),
    # ディバイン (3)
    "Unicorn": (3, 5),
    "Kitsune": (3, 6),
}

def main():
    url = "https://sanestats.com"
    try:
        res = requests.get(url, timeout=15)
        text = res.text
    except Exception:
        return

    found_egg = "なし"
    rarity_id = 0
    egg_id = 0

    for name, (r_id, e_id) in EGG_MAP.items():
        if name in text:
            found_egg = name
            rarity_id = r_id
            egg_id = e_id
            break

    # 結果を egg.json に保存
    data = {
        "egg": found_egg,
        "rarity_id": rarity_id,
        "egg_id": egg_id,
        "timestamp": int(time.time())
    }
    with open("egg.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
