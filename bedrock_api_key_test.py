import requests
import json

def test_bedrock_api_key():
    """Test Bedrock API key authentication"""
    
    # Your Bedrock API key
    BEDROCK_API_KEY = "ABSKQmVkcm9ja0FQSUtleS1yY3lpLWF0LTc4NTI2OTA5MjA4NjpCR0kxbU9DUC9LbVdENGoxcGY4aEMzbkRyZkxFUjZoeGdQSGM3Tm5VUnFadmRkcSt4czhxbDhPWEIvcz0="
    
    # Bedrock API endpoint
    url = "https://bedrock-runtime.us-east-1.amazonaws.com/invoke"
    
    # Headers with API key
    headers = {
        "Authorization": f"Bearer {BEDROCK_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Request body for Claude
    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 100,
        "messages": [
            {
                "role": "user",
                "content": "Hello! Can you confirm you're working through AWS Bedrock API key?"
            }
        ]
    }
    
    try:
        response = requests.post(
            url,
            headers=headers,
            json=body,
            params={"modelId": "anthropic.claude-3-sonnet-20240229-v1:0"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Bedrock API key working!")
            print("Response:", result)
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text)
            return False
            
    except Exception as e:
        print("❌ Error:", e)
        return False

if __name__ == "__main__":
    test_bedrock_api_key() 