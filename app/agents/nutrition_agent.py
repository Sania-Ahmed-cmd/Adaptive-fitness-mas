from app.prompts import model
from app.tools.nutrition_api import search_food

def nutrition_agent(state):

    protein_foods = search_food("high protein foods")

    prompt = f"""
    Create a personalized meal plan.

    User Goal:
    {state['goal']}

    Dietary Preferences:
    {state['dietary_preferences']}

    Foods:
    {protein_foods}

    Make sure the plan supports recovery and energy.
    """

    response = model.generate_content(prompt)

    state["meal_plan"] = {
        "plan": response.text
    }

    return state