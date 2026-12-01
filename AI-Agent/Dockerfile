FROM python:3.12-slim

WORKDIR /app

COPY ["Day20 - Agent API/requirements.txt", "."]

RUN pip install --no-cache-dir -r requirements.txt

COPY ["Day20 - Agent API/", "/app/AgentAPI/"]

WORKDIR /app/AgentAPI

EXPOSE 8000

CMD ["uvicorn","main:app",  "--host","0.0.0.0","--port",  "8000"]
