# AI Agent API

A FastAPI-based REST service that provides an intelligent agent with access to multiple data sources including Wikipedia, Google Search, ArXiv, and RAG-based retrieval.

## Features

- 🤖 **Multi-Source AI Agent** - Query across Wikipedia, Google Search, ArXiv, and custom RAG retriever
- 🚀 **FastAPI Framework** - Modern, fast, and async-capable REST API
- 📚 **Auto-generated Documentation** - Swagger UI and ReDoc interfaces
- 🔓 **CORS Enabled** - Configured to allow all origins
- 🏥 **Health Checks** - Built-in health monitoring endpoint
- 🐳 **Docker Support** - Containerized deployment ready
- 📦 **Production Ready** - Uvicorn ASGI server

## Tech Stack

- **Framework**: FastAPI
- **Server**: Uvicorn
- **AI/ML**: LangChain, LangGraph, OpenAI GPT-4
- **Vector Store**: FAISS
- **External APIs**: Wikipedia, Google Serper, ArXiv
- **Python**: 3.11+

## Prerequisites

- Python 3.11 or higher
- OpenAI API key
- Google Serper API key (for Google Search)
- Docker & Docker Compose (optional, for containerized deployment)

## Installation

### Local Development

1. **Clone the repository**
   ```bash
   cd back-end
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv env
   
   # Windows
   env\Scripts\activate
   
   # Linux/Mac
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the `back-end` directory:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   SERPER_API_KEY=your_google_serper_api_key_here
   PORT=8000
   ```

5. **Run the application**
   ```bash
   python main.py
   ```
   
   Or with uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### Docker Deployment

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

2. **Run in detached mode**
   ```bash
   docker-compose up -d
   ```

3. **Stop the service**
   ```bash
   docker-compose down
   ```

## API Documentation

Once the service is running, access the documentation at:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## API Endpoints

### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "AI Agent API",
  "version": "1.0.0"
}
```

### Query Agent
```http
POST /query
```

**Request Body:**
```json
{
  "input_text": "Find me the latest research papers on reinforcement learning published on arXiv."
}
```

**Response:**
```json
{
  "response": {
    "messages": [...],
    "output": "..."
  }
}
```

## Usage Examples

### cURL

```bash
# Health check
curl http://localhost:8000/health

# Query the agent
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"input_text": "What are the latest developments in AI?"}'
```

### Python

```python
import requests

# Health check
response = requests.get("http://localhost:8000/health")
print(response.json())

# Query the agent
response = requests.post(
    "http://localhost:8000/query",
    json={"input_text": "Find me the latest research papers on reinforcement learning published on arXiv."}
)
print(response.json())
```

### JavaScript/TypeScript

```javascript
// Health check
fetch('http://localhost:8000/health')
  .then(response => response.json())
  .then(data => console.log(data));

// Query the agent
fetch('http://localhost:8000/query', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    input_text: 'Find me the latest research papers on reinforcement learning published on arXiv.'
  })
})
  .then(response => response.json())
  .then(data => console.log(data));
```

## Agent Capabilities

The AI agent has access to the following tools:

1. **ArXiv Search** - Search for academic papers on arXiv
2. **Google Search** - Real-time web search using Google Serper API
3. **Wikipedia** - Query Wikipedia for topic information
4. **RAG Retriever** - Semantic search over LangSmith documentation

## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for GPT-4 | Yes |
| `SERPER_API_KEY` | Google Serper API key for search | Yes |
| `PORT` | Port to run the service (default: 8000) | No |

### CORS Configuration

CORS is configured to allow all origins. To restrict origins, modify `main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Project Structure

```
back-end/
├── agent.py              # Agent configuration and tools
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── Dockerfile          # Docker image configuration
├── docker-compose.yml  # Docker Compose configuration
├── .dockerignore       # Docker ignore file
├── .gitignore         # Git ignore file
├── .env               # Environment variables (not in git)
├── LICENSE            # MIT License
└── README.md          # This file
```

## Development

### Running Tests
```bash
pytest
```

### Code Formatting
```bash
black .
```

### Type Checking
```bash
mypy .
```

## Troubleshooting

### Common Issues

1. **Import errors**: Make sure all dependencies are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **API Key errors**: Verify your `.env` file has the correct API keys

3. **Port already in use**: Change the port in `.env` or docker-compose.yml

4. **Docker build fails**: Ensure Docker is running and you have sufficient disk space

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue on the repository.

---

**Built with ❤️ using FastAPI and LangChain**
