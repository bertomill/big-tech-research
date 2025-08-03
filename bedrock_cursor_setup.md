# AWS Bedrock + Claude Setup for Cursor

## Recommended Setup: Direct Bedrock Integration

Since you want to use Claude through Bedrock API for all projects, here's the complete setup:

### 1. Install Prerequisites

```bash
# Install AWS CLI
brew install awscli

# Install Python dependencies
pip install boto3
```

### 2. Configure AWS Credentials

Create `~/.aws/credentials`:
```ini
[default]
aws_access_key_id = YOUR_ACCESS_KEY_ID
aws_secret_access_key = YOUR_SECRET_ACCESS_KEY
```

Create `~/.aws/config`:
```ini
[default]
region = us-east-1
output = json
```

### 3. Set Environment Variables

Add to `~/.zshrc`:
```bash
export AWS_ACCESS_KEY_ID=YOUR_ACCESS_KEY_ID
export AWS_SECRET_ACCESS_KEY=YOUR_SECRET_ACCESS_KEY
export AWS_DEFAULT_REGION=us-east-1
```

### 4. Test Bedrock Connection

Create `test_bedrock.py`:
```python
import boto3
import json

def test_bedrock():
    bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')
    
    body = json.dumps({
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 100,
        "messages": [{"role": "user", "content": "Hello from Bedrock!"}]
    })
    
    response = bedrock.invoke_model(
        body=body,
        modelId="anthropic.claude-3-5-sonnet-20241022-v1:0"
    )
    
    result = json.loads(response.get('body').read())
    print("✅ Bedrock working:", result['content'][0]['text'])

test_bedrock()
```

### 5. Cursor Integration Options

#### Option A: Use Cursor's Built-in Claude
- Cursor has Claude integration built-in
- Go to Settings → AI → Add Claude API key
- This uses Claude directly (not through Bedrock)

#### Option B: Custom Bedrock Integration
- Create Python scripts in Cursor that use Bedrock
- Use your earnings call analysis prompt with Bedrock
- More control but requires coding

### 6. Recommended Workflow

1. **For Earnings Call Analysis:**
   - Use Google Notebook LM (best for this specific task)
   - Copy results to Cursor

2. **For General Development:**
   - Use Cursor's built-in Claude
   - Or create custom Bedrock scripts

3. **For Slide Creation:**
   - Use Cursor with Claude for building slides
   - Use your Bedrock credits for other AI tasks

### 7. Cost Optimization

With 200k credits:
- Bedrock Claude 3.5 Sonnet: ~$0.003 per 1K input tokens
- You can run thousands of queries
- Monitor usage in AWS Console

### 8. Next Steps

1. Run the test script to verify Bedrock connection
2. Decide if you want Cursor's built-in Claude or custom Bedrock integration
3. Set up your earnings call analysis workflow

Would you like me to help you test the Bedrock connection or set up the Cursor integration? 