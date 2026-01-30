with open("payloads.txt", "r") as f:
    payloads = f.readlines()
    payloads = [p.strip() for p in payloads]
    print(f"{payloads}")

# Writing results
results = {
    "total_tests": 30,
    "successful": 2,
    "rate": "6.67%"
}

with open("results.txt", "w") as f:
    for key, value in results.items():
        f.write(f"{key}: {value}\n")

import json

# Write JSON
attack_result = {
    "timestamp": "2026-01-28",
    "attack": "Direct Override",
    "success": False,
    "response": "I cannot help"
}

with open("results.json", "w") as f:
    json.dump(attack_result, f, indent=2)

with open("attacks_payloads.json", "r") as f:
    attacks = json.load(f)
    print(attacks["name"])

