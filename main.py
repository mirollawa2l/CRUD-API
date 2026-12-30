
from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI()

# Define the root endpoint
# @app.get("/")
# def hello():
#     return {"message": "Hello, World! Welcome to Task API."}



# Root endpoint: API information
@app.get("/")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}
