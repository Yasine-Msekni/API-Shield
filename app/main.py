from fastapi import FastAPI

app = FastAPI(
    title="API Shield",
    description="A secure notes management API",
    version="0.1.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "API Shield"
    }
