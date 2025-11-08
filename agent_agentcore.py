#!/usr/bin/env python3
import os
import json
import logging
import asyncio
from openai import OpenAI
from agents import Agent, Runner, ModelSettings, function_tool
from bedrock_agentcore.runtime import BedrockAgentCoreApp

# AgentCore Code Interpreter client
from bedrock_agentcore.tools.code_interpreter_client import code_session

# AgentCore Browser client
from bedrock_agentcore.tools.browser_client import BrowserClient
from browser_use import Agent as BrowserAgent, Browser, BrowserProfile
from browser_use.llm import ChatAnthropicBedrock

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("Please set OPENAI_API_KEY.")
client = OpenAI(api_key=api_key)

@function_tool
def get_weather(city: str) -> str:
    """Get current weather for a city."""
    weather = {"San Francisco": "72°F, sunny", "Tokyo": "68°F, clear"}
    return weather.get(city, f"Weather data unavailable for {city}")

@function_tool
def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """Convert amount from one currency to another."""
    rates = {("USD", "EUR"): 0.92, ("GBP", "USD"): 1.27}
    rate = rates.get((from_currency, to_currency), 1.0)
    return f"{amount} {from_currency} = {amount * rate:.2f} {to_currency}"

@function_tool
def execute_python(code: str, description: str = "", clear_context: bool = False) -> str:
    """
    Execute Python code .

    Args:
        code: Python source to run.
        description: Optional one-liner to prepend as a comment.
        clear_context: If True, resets the interpreter state.

    Returns:
        JSON string of final event["result"] from Code Interpreter stream.
    """
    logger.info("=" * 80)
    logger.info("🔧 execute_python TOOL CALLED")
    logger.info(f"Code to execute:\n{code}")
    logger.info(f"Description: {description}")
    logger.info(f"Clear context: {clear_context}")
    logger.info("=" * 80)
    
    # Build code with optional description banner
    if description:
        code = f"# {description}\n{code}"

    # Use AWS region from environment or default to us-east-1
    region = os.getenv("AWS_REGION", "us-east-1")

    # Invoke the Code Interpreter and stream results
    last_result = None
    with code_session(region) as ci:
        response = ci.invoke(
            "executeCode",
            {
                "code": code,
                "language": "python",
                "clearContext": bool(clear_context),
            },
        )
        for event in response["stream"]:
            # Each event has a "result" payload; keep the latest
            last_result = event.get("result")

    logger.info(f"✅ Code Interpreter result: {json.dumps(last_result, indent=2)}")
    return json.dumps(last_result or {"isError": True, "message": "No result from Code Interpreter"})

@function_tool
async def browse_web(task: str, starting_url: str = "") -> str:
    """
    Use a web browser to interact with websites, extract data, or perform web-based tasks.
    
    Args:
        task: Natural language description of what to do on the website.
              Examples: "Get the current stock price", "Extract the top 5 products", 
              "Find the latest news headlines"
        starting_url: Optional URL to start from. If not provided, the browser will navigate as needed.
    
    Returns:
        A JSON string containing the extracted data or task results from the browser.
    """
    logger.info("=" * 80)
    logger.info("🌐 browse_web TOOL CALLED")
    logger.info(f"Task: {task}")
    logger.info(f"Starting URL: {starting_url or 'Not specified'}")
    logger.info("=" * 80)
    
    # Check for required imports first
    try:
        from bedrock_agentcore.tools.browser_client import BrowserClient
        from browser_use import Agent as BrowserAgent, Browser, BrowserProfile
        from browser_use.llm import ChatAnthropicBedrock
    except ImportError as e:
        error_msg = f"Browser tool dependencies not available: {e}. Run: pip install browser-use && python patch_browser_use.py"
        logger.error(error_msg)
        return json.dumps({"success": False, "error": error_msg, "task": task})
    
    region = os.getenv("AWS_REGION", "us-west-2")  # Default to us-west-2 per AWS examples
    logger.info(f"Using AWS region: {region}")
    
    browser_client = None
    browser_session = None
    
    try:
        # Initialize browser client
        browser_client = BrowserClient(region)
        browser_client.start()
        
        # Get WebSocket URL and headers for CDP connection
        ws_url, headers = browser_client.generate_ws_headers()
        logger.info(f"Browser session started with WebSocket URL")
        
        # Create browser profile with headers
        browser_profile = BrowserProfile(headers=headers, timeout=1500000)
        
        # Initialize browser session
        browser_session = Browser(
            cdp_url=ws_url,
            browser_profile=browser_profile,
            keep_alive=True
        )
        await browser_session.start()
        
        # Initialize LLM for browser control
        llm = ChatAnthropicBedrock(
            model='us.anthropic.claude-3-7-sonnet-20250219-v1:0',
            aws_region=region
        )
        
        # Create task description with starting URL if provided
        full_task = f"Navigate to {starting_url} and {task}" if starting_url else task
        
        # Create browser agent and run task with max_steps to prevent infinite loops
        browser_agent = BrowserAgent(
            task=full_task,
            llm=llm,
            browser_session=browser_session,
            max_steps=10  # Limit steps to prevent infinite loops
        )
        
        logger.info(f"Executing browser task: {full_task}")
        result = await browser_agent.run()
        
        logger.info(f"✅ Browser task completed")
        
        # Extract and format result
        result_data = {
            "success": True,
            "task": task,
            "result": str(result),
            "starting_url": starting_url
        }
        
        return json.dumps(result_data)
        
    except Exception as e:
        logger.error(f"❌ Browser task failed: {str(e)}")
        logger.error(f"Error type: {type(e).__name__}")
        import traceback
        logger.error(f"Traceback: {traceback.format_exc()}")
        return json.dumps({
            "success": False,
            "error": str(e),
            "error_type": type(e).__name__,
            "task": task
        })
        
    finally:
        # Cleanup
        if browser_session:
            try:
                await browser_session.close()
                logger.info("Browser session closed")
            except Exception as e:
                logger.warning(f"Error closing browser session: {e}")
        
        if browser_client:
            try:
                browser_client.stop()
                logger.info("Browser client stopped")
            except Exception as e:
                logger.warning(f"Error stopping browser client: {e}")

simple_agent = Agent(
    name="Assistant",
    instructions=(
        "You are a helpful assistant. Use tools when needed. \n\n"
        "• Use execute_python for calculations, data analysis, or running Python code.\n"
        "  - Keep Python code simple and avoid installing external packages (they may timeout).\n"
        "  - Use only standard library modules when possible.\n"
        "  - For tables, use proper alignment and spacing for clean output.\n"
        "  - Format output as readable tables with headers and aligned columns.\n\n"
        "• Use browse_web to navigate websites and extract information.\n"
        "  - Works well with: Wikipedia, Amazon, e-commerce sites, documentation sites, news sites.\n"
        "  - For complex sites, be patient as they may take 30-60 seconds to load.\n"
        "  - Avoid: Yahoo Finance stock pages (use APIs instead for financial data).\n\n"
        "• For stock prices or financial data:\n"
        "  - Explain that real-time stock data requires specialized APIs or data sources.\n"
        "  - DO NOT attempt to browse Yahoo Finance - use alternative sources.\n\n"
        "• Always provide clear, concise answers based on the tool results."
    ),
    model_settings=ModelSettings(temperature=0.7, model="gpt-4"),
    tools=[get_weather, convert_currency, execute_python, browse_web]
)

app = BedrockAgentCoreApp()

@app.entrypoint
async def invoke(payload):
    """Entry point for Bedrock AgentCore."""
    user_message = payload.get("prompt", "Hello, how can you assist me today?")
    try:
        result = await Runner.run(simple_agent, user_message)
        output = result.final_output
    except Exception as e:
        output = f"Error: {str(e)}"
    
    return {"result": output}

if __name__ == "__main__":
    app.run()
