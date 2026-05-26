from app.prompts import model

def recovery_agent(state):

    fatigue = state["fatigue_level"]

    prompt = f"""
    Generate a recovery strategy.

    Fatigue Level: {fatigue}

    Include:
    - Sleep recommendations
    - Hydration
    - Stretching
    - Rest periods
    """

    response = model.generate_content(prompt)

    state["recovery_plan"] = {
        "plan": response.text
    }

    return state