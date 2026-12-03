
import json
from pathlib import Path

# Find the folder containing this Python file
BASE_DIR = Path(__file__).resolve().parent

# Location of our policy documents
POLICY_DIR = BASE_DIR / "data" / "policies"

# Read every JSON policy file
for file_path in POLICY_DIR.glob("*.json"):

    print("\n================================")
    print(f"Reading: {file_path.name}")
    print("================================")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            policy_data = json.load(file)

        print("Policy loaded successfully!")

        # Display the policy name
        print("Policy name:", policy_data["policy_name"])

        # Display policy details
        print("Policy details:", policy_data)

    except json.JSONDecodeError as error:
        print("Invalid JSON:", error)

    except KeyError as error:
        print("Missing required field:", error)

    except Exception as error:
        print("Unexpected error:", error)
