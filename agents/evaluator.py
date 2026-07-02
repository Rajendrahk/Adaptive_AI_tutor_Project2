from graph.state import TutorState


def evaluator_agent(state: TutorState):

    if state["quiz_score"] >= 80:
        state["feedback"] = "Excellent"

    elif state["quiz_score"] >= 60:
        state["feedback"] = "Good"

    elif state["quiz_score"] >= 40:
        state["feedback"] = "Needs Improvement"

    else:
        state["feedback"] = "Teacher Review Required"

    state["answer"] = state["feedback"]

    return state