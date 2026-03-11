import requests
import pandas as pd

# Base API URL
base_url = "https://www.dnd5eapi.co"

# Get list of monsters
response = requests.get(base_url + "/api/monsters")
monster_list = response.json()["results"]

print("Total monsters:", len(monster_list))


data = []

for monster in monster_list:
    
    monster_url = base_url + monster["url"]
    details = requests.get(monster_url).json()
    
    row = {
        "name": details.get("name"),
        "challenge_rating": details.get("challenge_rating"),
        "hit_points": details.get("hit_points"),
        "strength": details.get("strength"),
        "dexterity": details.get("dexterity"),
        "constitution": details.get("constitution"),
        "intelligence": details.get("intelligence"),
        "wisdom": details.get("wisdom"),
        "charisma": details.get("charisma"),
        "size": details.get("size"),
        "type": details.get("type")
    }
    
    data.append(row)

df = pd.DataFrame(data)

print(df.head())
print(df.shape)

df.to_csv("dnd_monsters_dataset.csv", index=False)

print("Dataset saved!")

df = df.dropna(subset=["challenge_rating"])
df = df.drop_duplicates()

df["is_high_cr"] = df["challenge_rating"] >= 10