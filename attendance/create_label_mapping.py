import os
import json

# Path to your dataset folder
DATASET_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dataset")
# Path to save the label mapping
LABEL_JSON_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trainer", "label_mapping.json")
os.makedirs(os.path.dirname(LABEL_JSON_PATH), exist_ok=True)

label_map = {}
current_id = 0

# Scan dataset folder
for folder_name in sorted(os.listdir(DATASET_PATH)):
    folder_path = os.path.join(DATASET_PATH, folder_name)
    if os.path.isdir(folder_path):
        # folder name format: "RollNo_Name"
        label_map[current_id] = folder_name
        print(f"Assigning ID {current_id} to {folder_name}")
        current_id += 1

# Save as JSON
with open(LABEL_JSON_PATH, "w") as f:
    json.dump(label_map, f, indent=4)

print(f"\n✅ Label mapping saved at: {LABEL_JSON_PATH}")
print("Your recognizer can now use this JSON file to map IDs to student names.")
