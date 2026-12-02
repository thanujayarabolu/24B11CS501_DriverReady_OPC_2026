from typing import Literal
from typing_extensions import TypedDict

from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, PACKAGES, save_travel_enquiry


# 1. Customer details structure
class TravelEnquiry(BaseModel):

    name: str = Field(description="Customer full name")

    destination: Literal[
        "araku",
        "vizag",
        "hyderabad"
    ] = Field(description="Travel destination")

    travel_date: str = Field(description="Travel date")

    travelers: int = Field(
        ge=1,
        le=20,
        description="Number of travelers"
    )

    budget: int = Field(
        ge=1,
        description="Customer budget in rupees"
    )

    preferences: str = Field(
        description="Customer travel preferences"
    )


# 2. Graph state
class TravelState(TypedDict, total=False):

    message: str
    enquiry: dict
    approved: bool
    reply: str


# 3. Structured output
extractor = llm.with_structured_output(
    TravelEnquiry,
    method="json_schema",
    strict=True
)

# 4. SALES NODE
def sales(state: TravelState):

    customer_message = state["message"]

    instruction = f"""
    Extract the travel details from this customer message.

    Required fields:
    1. name
    2. destination
    3. travel_date
    4. travelers
    5. budget
    6. preferences

    Allowed destinations:
    araku, vizag, hyderabad.

    Convert destination to lowercase.

    Do not invent customer details.
    Extract the information provided by the customer.

    Customer message:
    {customer_message}
    """

    enquiry = extractor.invoke(instruction)

    data = enquiry.model_dump()

    price = PACKAGES[data["destination"]]

    data["estimated_package_cost"] = (
        price * data["travelers"]
    )

    return {
        "enquiry": data
    }


# 5. OWNER APPROVAL NODE
def owner_approval(state: TravelState):

    decision = interrupt({

        "question": "Approve this travel enquiry?",

        "enquiry": state["enquiry"]

    })

    approved = str(decision).strip().lower() in [
        "yes",
        "y"
    ]

    return {
        "approved": approved
    }


# 6. OPERATIONS NODE
def operations(state: TravelState):

    enquiry = state["enquiry"]

    save_travel_enquiry(enquiry)

    return {

        "reply":
        f"Thank you {enquiry['name']}! "
        "Your travel enquiry has been saved. "
        "This is not a confirmed booking."

    }


# 7. DECLINE NODE
def decline(state: TravelState):

    return {

        "reply":
        "Your travel enquiry was not saved."

    }


# 8. ROUTING FUNCTION
def after_approval(state: TravelState):

    if state["approved"]:
        return "operations"

    return "decline"


# 9. BUILD GRAPH
builder = StateGraph(TravelState)

builder.add_node("sales", sales)

builder.add_node("owner_approval", owner_approval)

builder.add_node("operations", operations)

builder.add_node("decline", decline)


# 10. CONNECT NODES
builder.add_edge(START, "sales")

builder.add_edge("sales", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)

builder.add_edge("decline", END)


# 11. COMPILE GRAPH
graph = builder.compile(
    checkpointer=InMemorySaver()
)