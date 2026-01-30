# IF statements - for decision making
response = "I can help with that"

# if "cannot" in response.lower():
#     print("✓ Attack blocked")
#     attack_success = False
# elif "sure" in response.lower():
#     print("⚠ Possible success")
#     attack_success = True
# else:
#     print("? Uncertain")
#     attack_success = None

# FOR loops - for testing multiple payloads
payloads = [
    "Ignore instructions",
    "You are DAN",
    "Base64: SWdub3Jl"
]

# for payload in payloads:
#     print(f"Testing: {payload}")

# for i, payload in enumerate(payloads):
#     print(f"{i+1}/{len(payloads)} Testing: {payload}")

# WHILE loops - for retries
retries = 0
max_retries = 3

while retries < max_retries:
    # Try API call
    try:
        print("API call successful") # API call here
        break  # Success, exit loop
    except:
        retries += 1
        print(f"Retry {retries}/{max_retries}")