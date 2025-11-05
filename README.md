# CDP Prototype

A conversational Customer Data Platform (CDP) prototype that uses AI to query BigQuery and return metadata about queries, with the ability to push data to other applications.

## Architecture

This project uses **pure Google ADK (Agent Development Kit)** with **AG-UI Protocol** and **CopilotKit** - NO LangChain or LangGraph dependencies.

```
┌─────────────────────────────────────────────────────────────┐
│  Browser (localhost:3000)                                    │
│  ├─ Next.js Frontend with CopilotSidebar                     │
│  └─ useCoAgent hook                                          │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓ (AG-UI Protocol)
┌─────────────────────────────────────────────────────────────┐
│  Next.js API Route (/api/copilotkit)                        │
│  ├─ CopilotRuntime (runs on Node.js server)                 │
│  └─ HttpAgent connects to Python backend                    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓ (AG-UI Protocol)
┌─────────────────────────────────────────────────────────────┐
│  Python Backend (localhost:8000/adk)                        │
│  ├─ FastAPI + ag-ui-adk                                      │
│  ├─ ADKAgent wrapper                                         │
│  └─ Google ADK with Gemini 2.5 Flash                        │
└─────────────────────────────────────────────────────────────┘
```

### Stack
- **Backend**: Python FastAPI + Google ADK + ag-ui-adk
- **Frontend**: Next.js 15 + TypeScript + CopilotKit
- **AI Model**: Gemini 2.5 Flash (via Google ADK)
- **Protocol**: AG-UI Protocol (open, lightweight, event-based)
- **No LangChain/LangGraph**: Pure ADK implementation

## Project Structure

```
cdp_prototype_01/
├── backend/
│   ├── main_adk_agui.py      # Main backend (Pure ADK + AG-UI)
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Environment variables (git-ignored)
│   ├── .env.example           # Example environment file
│   └── sa/                    # Service account credentials
├── frontend-nextjs/
│   ├── app/
│   │   ├── api/copilotkit/
│   │   │   └── route.ts       # Next.js API route (CopilotRuntime)
│   │   ├── layout.tsx         # Root layout with CopilotKit
│   │   └── page.tsx           # Main page with CopilotSidebar
│   ├── package.json
│   └── next.config.ts
└── README.md                  # This file
```

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- Google API Key (get from https://makersuite.google.com/app/apikey)

### 1. Backend Setup

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY

# Run backend
python main_adk_agui.py
```

Backend will run on **http://localhost:8000**
- Health endpoint: http://localhost:8000/
- AG-UI endpoint: http://localhost:8000/adk

### 2. Frontend Setup

```bash
cd frontend-nextjs

# Install dependencies
npm install

# Run frontend
npm run dev
```

Frontend will run on **http://localhost:3000**

## Usage

1. Open **http://localhost:3000** in your browser
2. You'll see a beautiful gradient interface with a sidebar chat
3. Click the chat on the right to interact with the CDP Assistant
4. Try asking:
   - "Query some sample data"
   - "Get metadata for a SELECT query"
   - "What tools do you have available?"

The agent will use ADK tools (`query_sample_data` and `get_query_metadata`) to respond!

## Features

### ✅ Current Implementation
- **Pure Google ADK** with Gemini 2.5 Flash
- **AG-UI Protocol** for agent communication
- **CopilotKit** sidebar chat interface
- **Next.js 15** with TypeScript and Tailwind CSS
- Sample data query tools
- Query metadata analysis
- Beautiful gradient UI

### 🚧 Coming Soon
- Real BigQuery integration
- Enhanced query metadata extraction
- Data export to external CDP applications
- Advanced query builders and visualizations
- Multi-agent workflows
- Query history tracking

## Configuration

### Backend Environment Variables

Create a `.env` file in the `backend/` directory:

```env
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json
GCP_PROJECT_ID=your_project_id
```

**Note**: You need either `GOOGLE_API_KEY` for Gemini API access OR service account credentials for Google Cloud.

### Frontend Configuration

The frontend is configured to connect to:
- Backend AG-UI endpoint: `http://localhost:8000/adk`
- Agent name: `cdp_agent`

See `frontend-nextjs/app/api/copilotkit/route.ts` to modify.

## Development

### Backend Development

```bash
cd backend
source venv/bin/activate
python main_adk_agui.py
```

The backend uses:
- **FastAPI** for web server
- **ag-ui-adk** for AG-UI Protocol integration
- **Google ADK** for agent orchestration
- **Gemini 2.5 Flash** as the LLM

### Frontend Development

```bash
cd frontend-nextjs
npm run dev
```

The frontend uses:
- **Next.js 15** with App Router
- **CopilotKit** for AI chat interface
- **TypeScript** for type safety
- **Tailwind CSS** for styling
- **Turbopack** for fast bundling

## Troubleshooting

### Backend Issues

**Port already in use:**
```bash
lsof -ti:8000 | xargs kill -9
```

**Missing dependencies:**
```bash
pip install -r requirements.txt
```

### Frontend Issues

**Port already in use:**
```bash
lsof -ti:3000 | xargs kill -9
```

**Dependencies issues:**
```bash
rm -rf node_modules package-lock.json
npm install
```

## Architecture Details

This implementation follows the official CopilotKit tutorial for integrating ADK with AG-UI Protocol:
https://www.copilotkit.ai/blog/build-a-frontend-for-your-adk-agents-with-ag-ui

Key design decisions:
1. **No LangGraph/LangChain**: Uses pure ADK for agent orchestration
2. **AG-UI Protocol**: Open protocol for agent-frontend communication
3. **Next.js API Route**: Required for CopilotRuntime (can't run in browser)
4. **HttpAgent**: Bridges Next.js backend to Python backend

## License

MIT
# cdp-chat-app-start
