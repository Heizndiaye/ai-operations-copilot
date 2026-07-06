from fastapi import FastAPI

app = FastAPI(
    title="AI Operations Copilot",
    description="Enterprise AI Operations Platform",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        
        "message": "Welcome to the AI Operations Copilot API!"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }