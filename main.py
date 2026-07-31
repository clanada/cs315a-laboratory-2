# Import the FastAPI class from the fastapi module
from fastapi import FastAPI

# Use the FastAPI class to create an instance of the FastAPI application
app = FastAPI()

# 
@app.get('/')
def 