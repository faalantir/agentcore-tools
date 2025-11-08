#!/bin/bash

# LinkedIn Demo: AWS Bedrock AgentCore with Browser and Code Interpreter Tools
# Three compelling examples showcasing agent capabilities

echo "=============================================================================="
echo "🚀 AWS Bedrock AgentCore Demo"
echo "   Browser Tool + Code Interpreter Integration"
echo "=============================================================================="
echo ""

# Make sure the agent is running
if ! lsof -i:8080 > /dev/null 2>&1; then
    echo "❌ Error: Agent not running on port 8080"
    echo "   Start it with: python agent_agentcore.py"
    exit 1
fi

echo "✅ Agent is running"
echo ""

# Example 1: Browser Tool - Web Research
echo "=============================================================================="
echo "📖 Example 1: Web Research with Browser Tool"
echo "=============================================================================="
echo "Query: Tell me about Python programming language by visiting python.org"
echo ""
echo "Response:"
curl -s -X POST http://localhost:8080/invocations \
-H "Content-Type: application/json" \
-d '{"prompt":"Visit https://www.python.org and tell me what Python is in 2-3 sentences"}' | python3 -c "import sys, json; print(json.load(sys.stdin)['result'])"

echo ""
echo ""
sleep 2

# Example 2: Code Interpreter - Data Analysis
echo "=============================================================================="
echo "🧮 Example 2: Data Analysis with Code Interpreter"
echo "=============================================================================="
echo "Query: Calculate compound interest on \$10,000 at 5% annual rate for 10 years"
echo ""
echo "Response:"
curl -s -X POST http://localhost:8080/invocations \
-H "Content-Type: application/json" \
-d '{"prompt":"Calculate the final amount for $10,000 invested at 5% annual compound interest for 10 years. Show the calculation and result."}' | python3 -c "import sys, json; print(json.load(sys.stdin)['result'])"

echo ""
echo ""
sleep 2

# Example 3: Combined - Research + Analysis
echo "=============================================================================="
echo "🔬 Example 3: Combined Browser + Code Interpreter"
echo "=============================================================================="
echo "Query: Visit Wikipedia to get the founding year of Python, then calculate how many years it's been around"
echo ""
echo "Response:"
curl -s -X POST http://localhost:8080/invocations \
-H "Content-Type: application/json" \
-d '{"prompt":"Visit https://en.wikipedia.org/wiki/Python_(programming_language) and find what year Python was first released. Then use Python code to calculate exactly how many years, months, and days it has been from that date until January 1, 2025."}' | python3 -c "import sys, json; print(json.load(sys.stdin)['result'])"

echo ""
echo ""
sleep 2

# Example 4: Advanced - Multi-Source Data Comparison
echo "=============================================================================="
echo "📊 Example 4: Multi-Source Data Aggregation (Advanced)"
echo "=============================================================================="
echo "Query: Compare programming languages by gathering data from multiple Wikipedia pages"
echo ""
echo "Response:"
curl -s -X POST http://localhost:8080/invocations \
-H "Content-Type: application/json" \
-d '{"prompt":"Visit Wikipedia pages for Python, JavaScript, Java, GoLang and Rust programming languages. For each language, extract: 1) Year first appeared, 2) Original designer/creator name. Then use Python to create a formatted comparison table showing all three languages side-by-side with their creation year and age (years since creation to 2025)."}' | python3 -c "import sys, json; print(json.load(sys.stdin)['result'])"

echo ""
echo ""
sleep 2

# Example 5: UK Competitive Pricing Intelligence - Multi-Product Report
echo "=============================================================================="
echo "💷 Example 5: UK Competitive Pricing Report (Multi-Product Analysis)"
echo "=============================================================================="
echo "Query: Generate weekly competitive pricing report across multiple products"
echo ""
echo "Response:"
curl -s -X POST http://localhost:8080/invocations \
-H "Content-Type: application/json" \
-d '{"prompt":"Visit Currys.co.uk and John Lewis websites. For each site, search for and extract current prices for these 3 products: 1) iPhone 15 Pro 256GB, 2) Samsung Galaxy S24 Ultra, 3) MacBook Air M3 13-inch. Then use Python to create a formatted comparison table showing: Product name, Currys price, John Lewis price, and Market Average. Also calculate which retailer is the price leader and provide pricing insights."}' | python3 -c "import sys, json; print(json.load(sys.stdin)['result'])"

echo ""
echo ""
sleep 2

# Example 6: E-commerce Product Research
echo "=============================================================================="
echo "🛒 Example 6: E-commerce Product Research"
echo "=============================================================================="
echo "Query: Search for MacBooks on Amazon and extract the first product details"
echo ""
echo "Response:"
curl -s -X POST http://localhost:8080/invocations \
-H "Content-Type: application/json" \
-d '{"prompt":"Search for macbooks on amazon.co.uk and extract the details of the first one including title, price, and key specifications."}' | python3 -c "import sys, json; print(json.load(sys.stdin)['result'])"

echo ""
echo "Note: This uses the same approach as AWS official examples."
echo "      May take longer due to Amazon's complex page structure."
echo ""

echo "=============================================================================="
echo "✅ Demo Complete!"
echo "=============================================================================="
echo ""
echo "Key Capabilities Demonstrated:"
echo "  1. 🌐 Browser Tool - Navigate and extract information from websites"
echo "  2. 🐍 Code Interpreter - Execute Python for calculations and data analysis"
echo "  3. 🤝 Tool Combination - Chain browser research with computational analysis"
echo "  4. 📊 Multi-Source Aggregation - Gather and compare data from multiple websites"
echo "  5. 💷 Competitive Pricing - Real-time UK market pricing intelligence and strategy"
echo "  6. 🛒 E-commerce Intelligence - Extract product data from retail sites"
echo ""
echo "Use Cases:"
echo "  • Automated research and fact-checking"
echo "  • Financial calculations and projections"
echo "  • Data gathering combined with analysis"
echo "  • Real-time competitive pricing intelligence"
echo "  • UK/International market monitoring"
echo "  • Dynamic pricing strategy optimization"
echo "  • E-commerce competitive intelligence"
echo "  • Product comparison and analysis"
echo "  • Content summarization and processing"
echo ""
