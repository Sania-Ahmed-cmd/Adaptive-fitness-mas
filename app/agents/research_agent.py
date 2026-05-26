from app.tools.tavily_tool import research_topic

def research_agent(state):

    injuries = state["injuries"]

    if injuries:
        query = f"Best safe workouts for {injuries}"

        result = research_topic(query)

        state["research"] = result

    return state