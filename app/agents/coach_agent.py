from app.prompts import model
from app.tools.exercise_api import fetch_exercises

def coach_agent(state):

    injury_text = ", ".join(state["injuries"])

    if "shoulder" in injury_text.lower():
        body_part = "legs"
    else:
        body_part = "chest"

    exercises = fetch_exercises(body_part)

    prompt = f"""
    Generate a personalized workout plan.

    User:
    Goal: {state['goal']}
    Fatigue: {state['fatigue_level']}
    Injuries: {state['injuries']}

    Exercises:
    {exercises}

    Keep it practical and adaptive.
    """

    response = model.generate_content(prompt)

    state["workout_plan"] = {
        "body_part": body_part,
        "plan": response.text
    }

    return state