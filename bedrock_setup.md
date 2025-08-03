# AWS Bedrock Setup for Cursor

## Option 1: Direct Bedrock Integration

### 1. Install AWS CLI
```bash
# macOS
brew install awscli

# Or download from AWS website
```

### 2. Configure AWS Credentials
```bash
aws configure
# Enter your credentials when prompted
```

### 3. Set Environment Variables
Add to your shell profile (~/.zshrc):
```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

### 4. Install Bedrock SDK
```bash
pip install boto3
```

## Option 2: Use Claude API Directly

Since you have Bedrock credits, you can also use Claude's API directly:

### 1. Get Claude API Key
- Go to https://console.anthropic.com/
- Create an account and get an API key

### 2. Configure in Cursor
- Open Cursor Settings
- Go to AI settings
- Add your Claude API key

## Option 3: Use Google Notebook LM Separately

1. Go to https://notebook.google.com/
2. Create a new notebook
3. Paste your condensed prompt
4. Upload your earnings call materials
5. Get the analysis output
6. Copy the results into Cursor for slide creation

## Recommended Workflow

1. **Use Google Notebook LM** for the earnings call analysis (since that's what the prompt is designed for)
2. **Use Cursor with Claude** for building the actual slides
3. **Use your Bedrock credits** for other AI tasks in Cursor

Would you like me to help you set up any of these options? 