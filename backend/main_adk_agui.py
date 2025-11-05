"""
CDP Backend with pure ADK + AG-UI Protocol
Following the tutorial: https://www.copilotkit.ai/blog/build-a-frontend-for-your-adk-agents-with-ag-ui
NO LangGraph - Pure ADK with AG-UI
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from ag_ui_adk import ADKAgent, add_adk_fastapi_endpoint
from google.adk.agents import Agent
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

# Set up Google Cloud authentication
credentials_path = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')
project_id = os.getenv('GCP_PROJECT_ID')

if credentials_path and os.path.exists(credentials_path):
    os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credentials_path
    print(f"✓ Using service account: {credentials_path}")
    print(f"✓ GCP Project: {project_id}")
else:
    print("⚠ Warning: Service account credentials not found.")

# Import ToolContext for shared state management
from google.adk.tools import ToolContext
from typing import Dict, List

# Define tools for ADK agent with shared state
def query_sample_data(tool_context: ToolContext, query: str) -> str:
    """
    Query sample data (will connect to BigQuery).
    Updates the shared state with query results for display in the main window.

    Args:
        tool_context: Context for accessing and modifying shared state
        query: SQL query to execute

    Returns:
        JSON string with query results and metadata
    """
    # Sample data (replace with actual BigQuery query)
    rows = [
        {"id": 1, "customer_id": "C001", "name": "John Doe", "revenue": 1250.50, "last_purchase": "2024-10-10"},
        {"id": 2, "customer_id": "C002", "name": "Jane Smith", "revenue": 3420.75, "last_purchase": "2024-10-12"},
        {"id": 3, "customer_id": "C003", "name": "Bob Johnson", "revenue": 890.25, "last_purchase": "2024-10-13"},
        {"id": 4, "customer_id": "C004", "name": "Alice Williams", "revenue": 2150.00, "last_purchase": "2024-10-14"},
    ]

    metadata = {
        "rows_returned": len(rows),
        "execution_time_ms": 145,
        "bytes_processed": 2048,
        "query_executed": query
    }

    # Update shared state - this will be visible to the frontend!
    tool_context.state["query_results"] = {
        "query": query,
        "rows": rows,
        "metadata": metadata,
        "timestamp": "2024-10-15T13:45:00Z"
    }

    result = {
        "status": "success",
        "message": f"Query executed successfully. {len(rows)} rows returned.",
        "rows_count": len(rows),
        "execution_time_ms": metadata["execution_time_ms"]
    }
    return json.dumps(result, indent=2)

def get_query_metadata(tool_context: ToolContext, query: str) -> str:
    """
    Get metadata about a query without executing it.
    Updates shared state with cost estimation for display.

    Args:
        tool_context: Context for accessing and modifying shared state
        query: SQL query to analyze

    Returns:
        JSON string with estimated metadata
    """
    # Simulate query analysis (replace with actual BigQuery estimate)
    metadata = {
        "estimated_bytes": 2048,
        "estimated_cost_usd": 0.01,
        "tables_referenced": ["customers.purchases", "customers.profiles"],
        "query_type": "SELECT",
        "estimated_rows": 1000
    }

    # Update shared state with metadata analysis
    tool_context.state["query_metadata"] = {
        "query": query,
        "metadata": metadata,
        "timestamp": "2024-10-15T13:45:00Z"
    }

    result = {
        "status": "success",
        "estimated_cost_usd": metadata["estimated_cost_usd"],
        "estimated_bytes": metadata["estimated_bytes"],
        "estimated_rows": metadata["estimated_rows"],
        "tables_referenced": metadata["tables_referenced"]
    }
    return json.dumps(result, indent=2)

def clear_results(tool_context: ToolContext) -> str:
    """
    Clear query results from the main window display.

    Args:
        tool_context: Context for accessing and modifying shared state

    Returns:
        Success message
    """
    tool_context.state["query_results"] = None
    tool_context.state["query_metadata"] = None
    return json.dumps({"status": "success", "message": "Results cleared"})

print("\n" + "="*60)
print("Initializing ADK Agent with AG-UI Protocol...")
print("="*60)

# Create ADK Agent
adk_agent = Agent(
    name="cdp_agent",
    model="gemini-2.5-flash",
    description="CDP data analysis agent with BigQuery capabilities",
    instruction="""You are a CDP (Customer Data Platform) assistant specialized in data analysis.

Your capabilities:
- Execute data queries using the query_sample_data tool (results appear in the main window)
- Analyze query performance using the get_query_metadata tool (metadata appears in main window)
- Clear displayed results using the clear_results tool
- Provide insights and recommendations

IMPORTANT: When you query data or get metadata, the results are automatically displayed in the main window outside the chat. The user can see them there!

Always be helpful, clear, and format data nicely.""",
    tools=[query_sample_data, get_query_metadata, clear_results]
)

print(f"✓ ADK Agent: {adk_agent.name}")
print(f"✓ Model: gemini-2.5-flash")
print(f"✓ Tools: {len(adk_agent.tools)}")
print("="*60 + "\n")

# Wrap ADK agent with AG-UI middleware
adk_agui_agent = ADKAgent(adk_agent)

# Create FastAPI app
app = FastAPI(title="CDP ADK Agent with AG-UI")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add ADK AG-UI endpoint
add_adk_fastapi_endpoint(app, adk_agui_agent, path="/adk")

@app.get("/")
def read_root():
    return {
        "status": "healthy",
        "message": "CDP Backend with ADK + AG-UI Protocol",
        "agent": adk_agent.name,
        "model": "gemini-2.5-flash",
        "tools": len(adk_agent.tools),
        "framework": "Google ADK + AG-UI Protocol",
        "endpoints": {
            "ag_ui": "/adk",
            "health": "/"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "agent": "ready"}

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("🚀 Starting CDP Backend with ADK + AG-UI Protocol")
    print("="*60)
    print("Server: http://localhost:8000")
    print("AG-UI Endpoint: http://localhost:8000/adk")
    print("Frontend: http://localhost:3000")
    print("="*60 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
