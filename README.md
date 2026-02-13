This repository contains a simple proof-of-concept RAG agent wrapped in FastAPI.

## Setup
1. Clone this repository.
2. Create a `.env` file in the project root and add your OpenAI API key (see .env.example).
3. Install dependencies: `pip install -r requirements.txt`.
4. Test agent without running the application server: `python test_agent.py`.
5. Run the application: `uvicorn src.main:app`.
6. Test the application: `python test_api.py`

## Docker instructions
1. `docker build -t fastapi-agent-app .`
2. `docker run --env-file .env -p 8000:8000 fastapi-agent-app`
