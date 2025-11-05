# CDP Prototype - Python Backend

FastAPI backend with **pure Google ADK (Agent Development Kit)** and **AG-UI Protocol** for conversational BigQuery queries.

## Architecture

This backend uses **NO LangChain or LangGraph** - it's pure Google ADK with AG-UI Protocol integration.

- **FastAPI**: Web framework for the API
- **Google ADK**: Pure agent framework powered by Gemini 2.5 Flash
- **ag-ui-adk**: AG-UI Protocol integration for CopilotKit
- **BigQuery**: (Coming soon) Data warehouse integration

## Setup

1. **Create a virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Configure environment**:
```bash
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY
```

Required environment variables:
- `GOOGLE_API_KEY`: Get from https://makersuite.google.com/app/apikey
- `GOOGLE_APPLICATION_CREDENTIALS`: Path to service account JSON (optional)
- `GCP_PROJECT_ID`: Your Google Cloud project ID

4. **Run the server**:
```bash
python main_adk_agui.py
```

The server will start on `http://localhost:8000`

## Endpoints

- `GET /` - Health check and server info
- `POST /adk` - AG-UI Protocol endpoint for agent communication

## File Structure

- `main_adk_agui.py` - Main application using pure ADK + AG-UI Protocol
- `requirements.txt` - Python dependencies
- `.env` - Environment variables (git-ignored)
- `.env.example` - Example environment configuration
- `sa/` - Service account credentials directory

## Features

### Current Implementation
- **Pure Google ADK** with Gemini 2.5 Flash
- **AG-UI Protocol** via ag-ui-adk package
- **FastAPI** web server with CORS
- **Sample data query tool** (`query_sample_data`)
- **Query metadata analysis** (`get_query_metadata`)

### Agent Tools

The CDP agent (`cdp_agent`) has two tools:

1. **query_sample_data(query: str)**
   - Executes data queries (returns sample data for now)
   - Returns JSON with query results and metadata

2. **get_query_metadata(query: str)**
   - Analyzes queries without executing them
   - Returns estimated cost, bytes processed, and tables referenced

## Development

### Running the Backend

```bash
source venv/bin/activate
python main_adk_agui.py
```

### Testing the Backend

Test the health endpoint:
```bash
curl http://localhost:8000/
```

Expected response:
```json
{
  "status": "healthy",
  "message": "CDP Backend with ADK + AG-UI Protocol",
  "agent": "cdp_agent",
  "model": "gemini-2.5-flash",
  "tools": 2,
  "framework": "Google ADK + AG-UI Protocol",
  "endpoints": {
    "ag_ui": "/adk",
    "health": "/"
  }
}
```

### Adding New Tools

To add a new tool to the agent:

1. Define the tool function in `main_adk_agui.py`:
```python
def my_new_tool(param: str) -> str:
    """Tool description that the AI will see."""
    # Your tool implementation
    return result
```

2. Add it to the agent's tools list:
```python
adk_agent = Agent(
    name="cdp_agent",
    tools=[query_sample_data, get_query_metadata, my_new_tool]
)
```

## Dependencies

Key packages:
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `google-adk` - Google Agent Development Kit
- `ag-ui-adk` - AG-UI Protocol integration
- `python-dotenv` - Environment variable management

See `requirements.txt` for complete list.

## Troubleshooting

**Port already in use:**
```bash
lsof -ti:8000 | xargs kill -9
```

**Missing Google API Key:**
Add your API key to `.env`:
```
GOOGLE_API_KEY=your_key_here
```

**Import errors:**
Make sure virtual environment is activated and dependencies are installed:
```bash
source venv/bin/activate
pip install -r requirements.txt
```
