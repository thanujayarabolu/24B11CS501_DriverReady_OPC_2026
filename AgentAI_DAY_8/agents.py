
import logging
from typing import Optional

from pydantic import BaseModel, Field
from langgraph.types import interrupt

from tools import llm, PACKAGES, save_travel_enquiry

log = logging.getLogger("team")


# Structured customer details
class TravelEnquiry(BaseModel):
    name: str = Field(description="Customer name")
    destination: str = Field(description="araku, vizag, or hyderabad")
    travel_date: str = Field(description="Travel date")
    travelers: int = Field(description="Number of travelers")
    budget: int = Field(description="Budget in rupees")
    preferences: str = Field(description="Travel preferences")


extractor = llm.with_structured_output(
    TravelEnquiry,
    method="function_calling"
)


# 1. Sales Agent
def sales(state: dict) -> dict:

    message = state["message"].strip()
    lower_message = message.lower()

    faq_words = [
        "package", "packages", "price",
        "prices", "cost", "destination",
        "destinations", "travel options"
    ]

    # Answer package questions without calling AI extraction
    if any(word in lower_message for word in faq_words):

        reply = (
            "Welcome to Travel Buddy!\n\n"
            "Our available sample packages are:\n"
            "1. Araku - Rs. 4,999 per person\n"
            "2. Vizag - Rs. 1,499 per person\n"
            "3. Hyderabad - Rs. 3,999 per person\n\n"
            "To create a travel enquiry, please share:\n"
            "Name, destination, travel date, number of travelers, "
            "budget and preferences."
        )

        log.info("Sales: package information requested")

        return {
            "reply": reply,
            "done": state.get("done", []) + ["sales"]
        }

    # Extract customer information
    enquiry = extractor.invoke(
        f"""
        Extract the following travel details from the message.

        Customer message: {message}

        Return:
        name
        destination
        travel_date
        travelers
        budget
        preferences

        Destination must be one of:
        araku, vizag, hyderabad.

        Convert destination to lowercase.
        Use empty string for missing text.
        Use 0 for missing numbers.
        """
    )

    data = enquiry.model_dump()

    data["destination"] = data["destination"].lower().strip()

    # Validate missing fields
    missing = []

    for field in [
        "name",
        "destination",
        "travel_date",
        "travelers",
        "budget",
        "preferences"
    ]:
        if data[field] in ("", 0, None):
            missing.append(field)

    if missing:
        log.info("Sales: missing customer details")

        return {
            "reply": (
                "Please provide the following missing details: "
                + ", ".join(missing)
            ),
            "done": state.get("done", []) + ["sales"]
        }

    # Validate destination
    if data["destination"] not in PACKAGES:

        return {
            "reply": (
                "Please select a valid destination: "
                "Araku, Vizag or Hyderabad."
            ),
            "done": state.get("done", []) + ["sales"]
        }

    # Calculate estimated cost
    price = PACKAGES[data["destination"]]
    estimated_cost = price * data["travelers"]

    data["estimated_package_cost"] = estimated_cost

    log.info(
        "Sales: enquiry extracted for %s",
        data["destination"]
    )

    return {
        "order": data,
        "reply": (
            f"Thank you {data['name']}!\n"
            f"Estimated package cost: Rs. {estimated_cost}\n"
            "Your enquiry is waiting for owner approval."
        ),
        "done": state.get("done", []) + ["sales"]
    }


# 2. Marketing Agent
def marketing(state: dict) -> dict:

    message = state["message"]

    response = llm.invoke(
        f"""
        You are a travel marketing assistant.

        Create a short promotional social media post
        for Travel Buddy based on the owner's request.

        Keep it below 50 words.
        Do not invent discounts or offers.
        Do not publish the post.

        Owner request: {message}
        """
    )

    post = response.content

    log.info("Marketing: promotional post drafted")

    return {
        "post": post,
        "reply": "Marketing post created successfully:\n\n" + post,
        "done": state.get("done", []) + ["marketing"]
    }


# 3. Owner Approval Agent
def owner_approval(state: dict) -> dict:

    order = state["order"]

    decision = interrupt({
        "question": "Approve this travel enquiry?",
        "order": order
    })

    approved = str(decision).strip().lower() in [
        "yes", "y", "approve"
    ]

    log.info("Owner approval: %s", approved)

    return {
        "approved": approved
    }


# 4. Operations Agent
def operations(state: dict) -> dict:

    order = state["order"]

    save_travel_enquiry(order)

    invoice = (
        "========== TRAVEL ENQUIRY SUMMARY ==========\n"
        f"Customer Name: {order['name']}\n"
        f"Destination: {order['destination'].title()}\n"
        f"Travel Date: {order['travel_date']}\n"
        f"Travelers: {order['travelers']}\n"
        f"Budget: Rs. {order['budget']}\n"
        f"Preferences: {order['preferences']}\n"
        f"Estimated Cost: Rs. {order['estimated_package_cost']}\n"
        "============================================\n"
        "Status: Enquiry approved and saved.\n"
        "Note: This is not a confirmed travel booking."
    )

    log.info("Operations: approved enquiry saved to CSV")

    return {
        "invoice": invoice,
        "reply": "Your travel enquiry has been approved and saved."
    }


# Handle rejected enquiry
def decline(state: dict) -> dict:

    log.info("Owner rejected the enquiry")

    return {
        "reply": (
            "The owner rejected this travel enquiry. "
            "It was not saved."
        )
    }
