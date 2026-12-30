
from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI()

# Define the root endpoint
@app.get("/")
def hello():
    return {"message": "Hello, World! Welcome to Task API."}
