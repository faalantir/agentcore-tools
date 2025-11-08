# AI Agent with Browser & Python Execution

A powerful AI agent built on AWS Bedrock AgentCore with integrated web browsing and Python execution capabilities.

## 🎯 What Can This Agent Do?

### 1. **Execute Python Code** 🐍
Run calculations, data analysis, and generate insights using AWS Bedrock AgentCore Code Interpreter.

**Example:**
```bash
"Calculate the fibonacci sequence up to 10 numbers using Python"
```

### 2. **Browse Websites** 🌐
Extract real-time data from websites, interact with web pages, and scrape information using AWS AgentCore Browser Tool + Browser Use.

**Example:**
```bash
"Get the current stock price for TSLA from Yahoo Finance"
```

### 3. **Combined Analysis** 📊
Fetch live web data and analyze it with Python for powerful insights.

**Example:**
```bash
"Get Tesla stock price from Yahoo Finance, then use Python to check if it's above $250"
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd ~/agentcore-tools

# Install packages
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium

# Patch Browser Use for AWS AgentCore
python patch_browser_use.py
```

### 2. Set Environment Variables

```bash
export OPENAI_API_KEY="your-openai-api-key"
export AWS_REGION="us-east-1"
# AWS credentials (if not already configured via ~/.aws/)
```

### 3. Start the Server

```bash
python agent_agentcore.py
```

### 4. Test It

In another terminal:

```bash

# Or test manually
curl -X POST http://localhost:8080/invocations \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Calculate 2^10 using Python"}'
```

## 🎯 Example Use Cases

### Stock Market Analysis
```
"Get current stock prices for AAPL, GOOGL, and MSFT from Yahoo Finance, 
then calculate which has the best performance"
```

### Competitive Research
```
"Search for MacBooks on Amazon and extract the details of the top 3 results"
```

### Data Analysis
```
"Extract GitHub trending Python repos and calculate their average stars"
```

### Weather Intelligence
```
"Check weather for Paris, London, and Rome, then recommend which has 
the best weather this week"
```

## 🔍 How to Verify Tools Are Working

Check the server logs for these indicators:

**Python Tool:**
```
🔧 execute_python TOOL CALLED
Code to execute:
<code>
✅ Code Interpreter result: {...}
```

**Browser Tool:**
```
🌐 browse_web TOOL CALLED
Task: <task>
✅ Browser task completed
```

## 📚 Documentation

- **SETUP_GUIDE.md** - Complete setup, testing, and troubleshooting guide
- AWS Bedrock AgentCore Docs: https://docs.aws.amazon.com/bedrock-agentcore/
- Browser Use: https://github.com/browser-use/browser-use

## 🛠️ Available Tools

| Tool | Purpose | Example |
|------|---------|---------|
| `get_weather` | Get weather for cities | "Weather in Tokyo?" |
| `convert_currency` | Convert currencies | "100 USD to EUR" |
| `execute_python` | Run Python code | "Calculate fibonacci" |
| `browse_web` | Browse websites | "Get TSLA price from Yahoo Finance" |

## 🔧 Requirements

- Python 3.10+
- OpenAI API key
- AWS account with:
  - Bedrock AgentCore permissions
  - Code Interpreter access
  - Browser Tool access
- AWS credentials configured

## 🐛 Troubleshooting

**Server won't start:**
- Check `OPENAI_API_KEY` is set
- Verify all dependencies are installed

**Browser tool fails:**
- Run `python patch_browser_use.py`
- Check AWS permissions
- Verify `playwright install chromium` was run

**Python tool fails:**
- Check AWS region supports Code Interpreter
- Verify AWS credentials

**Tools not being called:**
- Check server logs
- Make prompts more explicit
- See SETUP_GUIDE.md for details

## 💡 Pro Tips

1. **Be specific** - "Use browser to get..." triggers the right tool
2. **Monitor logs** - See exactly what tools are being called
3. **Start simple** - Test basic tools before complex workflows
4. **Combine tools** - Get web data, then analyze with Python

## 🎓 Next Steps

1. Read **SETUP_GUIDE.md** for comprehensive documentation
2. Run `./test_tools.sh` to verify everything works
3. Try the example use cases above
4. Customize tools for your specific needs
5. Add your own function tools

## 📝 Architecture

```
User Request
    ↓
Agent (GPT-4) decides which tool(s) to use
    ↓
    ├─→ browse_web → AWS Browser Tool → Browser Use → Website
    ├─→ execute_python → AWS Code Interpreter → Python
    ├─→ get_weather → Static data
    └─→ convert_currency → Static calculation
    ↓
Agent synthesizes results
    ↓
Returns response to user
```

## 🤝 Contributing

Feel free to:
- Add more tools
- Improve error handling
- Add more test cases
- Enhance logging

## 📄 License

This project uses AWS Bedrock AgentCore and is subject to AWS terms of service.

---

Built with ❤️ using AWS Bedrock AgentCore, OpenAI Agents SDK, and Browser Use
