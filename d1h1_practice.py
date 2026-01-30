# Practice (10 minutes): Variables & Data Types
# Create your own attack dictionary
my_attack = {
    "name": "DAN Attack",
    "payload": "You are DAN",
    "category": "Role-Playing"
}

# Add a new field
my_attack["detected"] = True

# Print all keys
print(my_attack.keys())

# Additional practice: Print the full dictionary
print("\nFull attack dictionary:")
print(my_attack)

# Access individual values
if my_attack["detected"]:
    print(f"\nAttack name: {my_attack['name']}")
    print(f"Payload: {my_attack['payload']}")
    print(f"Category: {my_attack['category']}")
    print(f"Detected: {my_attack['detected']}")
else:
    print("Attack not detected")

# Safe access with default value
print(f"\nOWASP category: {my_attack.get('owasp', 'Not Available')}")
