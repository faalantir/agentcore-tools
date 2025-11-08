# Agent Setup & Testing Guide

## 🎯 Overview

Your agent now has three powerful capabilities:
1. **Python Code Execution** - Run calculations, data analysis, and generate insights
2. **Web Browsing** - Extract real-time data from websites
3. **Combined Analysis** - Fetch web data and analyze it with Python

## 📋 Prerequisites

- Python 3.10+
- AWS account with Bedrock AgentCore permissions
- OpenAI API key
- AWS credentials configured

## 🚀 Setup Instructions

### 1. Install Dependencies

```bash
cd ~/agentcore-tools

# Install all required packages
pip install -r requirements.txt

# Install Playwright browsers (required for browser automation)
playwright install chromium
```

### 2. Patch Browser Use

Browser Use needs a small modification to work with AWS AgentCore:

```bash
python patch_browser_use.py
```

You should see:
```
🔧 Browser Use Patcher for AWS Bedrock AgentCore
✅ Patch 1 applied: Added headers to profile_kwargs
✅ Patch 2 applied: Added headers to CDPClient
✅ Browser Use is now ready to work with AgentCore Browser Tool!
```

### 3. Set Environment Variables

```bash
# Required
export OPENAI_API_KEY="your-openai-api-key"
export AWS_REGION="us-east-1"  # or your preferred region

# AWS credentials (if not already configured)
export AWS_ACCESS_KEY_ID="your-access-key"
export AWS_SECRET_ACCESS_KEY="your-secret-key"
```

### 4. Verify AWS Permissions

Ensure your AWS IAM role/user has permissions for:
- `bedrock:InvokeModel` (for Claude Sonnet)
- AgentCore Browser Tool permissions
- AgentCore Code Interpreter permissions


### Start the Server

```bash
cd ~/agentcore-tools
python agent_agentcore.py
```

Look for:
```
INFO - Starting Bedrock AgentCore application...
INFO - Server listening on http://localhost:8080
```

### Test Cases

Open a new terminal and run these curl commands:

#### 1. Test Python Execution Tool

```bash
curl -X POST http://localhost:8080/invocations \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Calculate the fibonacci sequence up to 10 numbers using Python"}'
```

**Expected logs:**
```
🔧 execute_python TOOL CALLED
Code to execute:
# Fibonacci calculation
...
✅ Code Interpreter result: {...}
```

#### 2. Test Browser Tool (Simple)

```bash
curl -X POST http://localhost:8080/invocations \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Go to finance.yahoo.com and get the current stock price for TSLA"}'
```

**Expected logs:**
```
🌐 browse_web TOOL CALLED
Task: Get the current stock price for TSLA
Starting URL: finance.yahoo.com/quote/TSLA
✅ Browser task completed
```

#### 3. Test Combined Analysis (Stock Example)

```bash
curl -X POST http://localhost:8080/invocations \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Get Tesla stock price from Yahoo Finance, then use Python to check if it is above $250"}'
```

**Expected flow:**
1. 🌐 Browser tool fetches TSLA price
2. 🔧 Python tool performs comparison
3. 📊 Returns analysis result

#### 4. Advanced Stock Analysis

```bash
curl -X POST http://localhost:8080/invocations \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Get current stock prices for AAPL, GOOGL, and MSFT from Yahoo Finance, then calculate which has the best performance this week"}'
```

#### 5. Test Basic Tools (Weather)

```bash
curl -X POST http://localhost:8080/invocations \
  -H "Content-Type: application/json" \
  -d '{"prompt":"What is the weather in Tokyo?"}'
```

## 🔍 Verifying Tool Usage

### How to Confirm Tools Are Being Used

Check the server logs for these indicators:

**Python Tool:**
```
================================================================================
🔧 execute_python TOOL CALLED
Code to execute:
<actual python code>
================================================================================
✅ Code Interpreter result: {...}
```

**Browser Tool:**
```
================================================================================
🌐 browse_web TOOL CALLED
Task: <task description>
Starting URL: <url>
================================================================================
Browser session started with WebSocket URL
Executing browser task: <full task>
✅ Browser task completed
```

### If Tools Are NOT Being Called

The agent might be using its own reasoning instead. This can happen if:
- The prompt is too vague
- The agent thinks it already knows the answer
- Network/AWS issues prevent tool execution

**Solutions:**
1. Make prompts more explicit: "Use the browser tool to check..."
2. Ask for real-time data that the agent can't know
3. Check AWS credentials and permissions
4. Review error logs

## 🎯 Example Use Cases

### Stock Market Analysis
```bash
"Get Tesla's current stock price and calculate if it's above its 50-day average"
```

### Competitive Pricing
```bash
"Check iPhone 15 prices on Amazon and Best Buy, then compare which is cheaper"
```

### Data Extraction & Analysis
```bash
"Extract the top 5 trending GitHub Python repos and calculate their average stars"
```

### Weather-Based Decisions
```bash
"Check weather for Paris, London, and Rome next week, then recommend which city has the best weather"
```

## 🐛 Troubleshooting

### Browser Tool Issues

**Error: "Browser session failed to start"**
- Check AWS permissions for AgentCore Browser Tool
- Verify `AWS_REGION` is set correctly
- Ensure internet connectivity

**Error: "Playwright not installed"**
- Run: `playwright install chromium`

### Python Tool Issues

**Error: "No result from Code Interpreter"**
- Check AWS permissions for AgentCore Code Interpreter
- Verify the region supports Code Interpreter
- Check network connectivity to AWS

### General Issues

**Agent not responding:**
- Check if server is running: `curl http://localhost:8080/health`
- Review server logs for errors
- Verify OpenAI API key is valid

**Tools not being called:**
- Make prompts more explicit
- Check agent instructions in the code
- Add more logging to debug

## 📊 Performance Tips

1. **Browser tasks take 10-30 seconds** - Web navigation is slow by nature
2. **Python execution is fast** - Usually < 2 seconds
3. **Combined workflows** - Expect 30-60 seconds for full analysis

## 🔐 Security Notes

- Browser sessions are isolated in AWS sandboxes
- Code execution happens in secure AWS environments
- No data is stored permanently
- Each session is ephemeral

## 📚 Next Steps

- Try combining multiple tools in one request
- Experiment with complex data analysis workflows
- Add custom tools for your specific use cases
- Integrate with your existing systems

## 💡 Tips

- Be specific in prompts for better tool usage
- Use "Browse to..." or "Calculate..." to trigger specific tools
- Monitor logs to understand agent decision-making
- Start simple and build complexity gradually
