from graph.state import TutorState


def router_agent(state: TutorState):

    # If the API already decided which node to execute,
    # don't overwrite it.
    if state.get("next_node"):
        print("Router: Using preset node ->", state["next_node"])
        return state

    question = state["question"].lower()

    if "quiz" in question:
        state["intent"] = "quiz"
        state["next_node"] = "quiz"

    elif "plan" in question:
        state["intent"] = "planner"
        state["next_node"] = "planner"

    elif "progress" in question:
        state["intent"] = "evaluator"
        state["next_node"] = "evaluator"

    else:
        state["intent"] = "tutor"
        state["next_node"] = "tutor"

    print("Router:", state["intent"])

    return state