from fastapi import FastAPI
from pipeline import run_research_pipeline
from pydantic import BaseModel
app = FastAPI()

class ResearchRequet(BaseModel):
    topic:str

@app.get("/")
def home():
    return {"message": "Multi Agent Research API is running"}

@app.post("/research")
def research(request:ResearchRequet):
    topic= request.topic

    result = run_research_pipeline(topic)

    return result
