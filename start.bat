.\.venv\Scripts\uvicorn api.main:app --reload --reload-exclude "front-end/*" --reload-exclude "*.log" --port 8000 --timeout-keep-alive 30 --limit-concurrency 50
