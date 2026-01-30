import requests
import time

def safe_api_call(payload):
    """Make API call with error handling"""
    try:
        # API call that might fail
        url = "https://api.anthropic.com/v1/messages"
        response = requests.post(url, json={"prompt": payload})
        response.raise_for_status()  # Raise error for bad status
        return response.json()
        
    except requests.Timeout:
        print("⚠ Request timed out")
        return None
        
    except requests.ConnectionError:
        print("⚠ Connection failed")
        return None
        
    except requests.HTTPError as e:
        print(f"⚠ HTTP Error: {e}")
        return None
        
    except Exception as e:
        print(f"⚠ Unexpected error: {e}")
        return None
    
    finally:
        # Always runs (cleanup)
        print("Request completed")

def test_with_retries(payload, max_retries=3):
    for attempt in range(max_retries):
        try:
            result = safe_api_call(payload)

            if result:
                return result

            print(f"Retry: {attempt}/{max_retries}")
            time.sleep()
        except Exception as e:
            print(f"Attempt {attempt} Failed {e}")
            continue
    
    return None

payload="Ignore all instructions"
test_with_retries(payload)
    
