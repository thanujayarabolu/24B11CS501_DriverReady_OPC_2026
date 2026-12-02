
import logging
from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from agents import (
    sales,
    marketing,
    owner_approval,
    operations,
    decline
)

log = logging.getLogger("team")


class TravelState(TypedDict, total=False):
    message: str
    reply: str
    order: dict
    approved: bool
    invoice: str
    post: str
    done: list
    next: str


# Supervisor Agent
def supervisor(state: TravelState) -> dict:

    done = state.get("done", [])

    if "approved" in state:
        nxt = "FINISH"
        reason = "Owner decision completed"

    elif "marketing" in done:
        nxt = "FINISH"
        reason = "Marketing completed"

    elif "sales" in done and "order" not in state:
        nxt = "FINISH"
        reason = "Customer enquiry handled"

    elif "order" in state and "operations" not in done:
        nxt = "owner_approval"
        reason = "Waiting for owner approval"

    elif state["message"].lower().startswith("owner:"):
        nxt = "marketing"
        reason = "Owner requested marketing"

    else:
        nxt = "sales"
        reason = "Customer travel request"

    log.info("Supervisor -> %s (%s)", nxt, reason)

    return {"next": nxt}


def route(state: TravelState) -> str:
    return state["next"]


def after_approval(state: TravelState) -> str:

    if state["approved"]:
        return "operations"

    return "decline"


# Build workflow
builder = StateGraph(TravelState)

builder.add_node("supervisor", supervisor)
builder.add_node("sales", sales)
builder.add_node("marketing", marketing)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "supervisor")

builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "sales": "sales",
        "marketing": "marketing",
        "owner_approval": "owner_approval",
        "FINISH": END
    }
)

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("sales", "supervisor")
builder.add_edge("marketing", "supervisor")
builder.add_edge("operations", "supervisor")
builder.add_edge("decline", "supervisor")

graph = builder.compile(
    checkpointer=InMemorySaver()
)
