def orchestrator(state):

    fatigue = state["fatigue_level"]

    if fatigue > 7:
        state["goal"] = "Recovery and light fitness"

    return state