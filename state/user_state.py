from typing import TypedDict, List, Dict

class UserState(TypedDict):
    name: str
    age: int
    weight: float
    height: float
    goal: str
    fatigue_level: int
    injuries: List[str]
    dietary_preferences: List[str]
    workout_plan: Dict
    meal_plan: Dict
    recovery_plan: Dict