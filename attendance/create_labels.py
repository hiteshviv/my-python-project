import json
import os

label_map = {
    0: "Priyaranjan",
    1: "AnotherStudent"
}

json_path = os.path.join("attendance", "trainer", "label_mapping.json")
os.makedirs(os.path.dirname(json_path), exist_ok=True)

with open(json_path, "w") as f:
    json.dump(label_map, f)

print(f"✅ Label mapping saved at {json_path}")
