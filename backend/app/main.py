from fastapi import FastAPI

app = FastAPI(
    title = "Resume Analyzer API",
    version = "0.1.0",
)

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "resume-analyzer"
    }

