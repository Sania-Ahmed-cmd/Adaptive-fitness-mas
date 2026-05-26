from fastapi import FastAPI
from app.workflows.graph import graph

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Adaptive Fitness MAS Running"}

@app.post("/generate-plan")
def generate_plan(user_data: dict):

    result = graph.invoke(user_data)

    return {
        "workout_plan": result["workout_plan"],
        "meal_plan": result["meal_plan"],
        "recovery_plan": result["recovery_plan"]
    }