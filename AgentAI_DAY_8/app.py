
import logging
import uuid

from langgraph.types import Command
from langgraph.errors import GraphRecursionError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[
        logging.FileHandler(
            "team.log",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)

from team import graph


print("\n================================")
print("       TRAVEL BUDDY AI TEAM")
print("================================")

print("Enter customer details or an owner request.")
print("For marketing, start your message with Owner:")
print("Type quit to stop.")


while True:

    message = input("\nYou: ").strip()

    if message.lower() == "quit":
        print("Thank you for using Travel Buddy!")
        break

    if not message:
        print("Please enter a message.")
        continue

    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        },
        "recursion_limit": 15
    }

    try:

        result = graph.invoke(
            {
                "message": message,
                "done": []
            },
            config
        )

        # Owner approval
        if "__interrupt__" in result:

            order = result["__interrupt__"][0].value["order"]

            print("\n================================")
            print("          OWNER APPROVAL")
            print("================================")

            print("Name:", order["name"])
            print("Destination:", order["destination"])
            print("Travel Date:", order["travel_date"])
            print("Travelers:", order["travelers"])
            print("Budget:", order["budget"])
            print("Preferences:", order["preferences"])
            print(
                "Estimated Cost: Rs.",
                order["estimated_package_cost"]
            )

            approval = input(
                "\nApprove enquiry? (yes/no): "
            ).strip().lower()

            while approval not in ["yes", "no", "y", "n"]:

                approval = input(
                    "Please enter yes or no: "
                ).strip().lower()

            result = graph.invoke(
                Command(resume=approval),
                config
            )

        print("\n================================")
        print("          FINAL RESULT")
        print("================================")

        print(
            result.get(
                "reply",
                "Request completed."
            )
        )

        if result.get("invoice"):
            print("\n" + result["invoice"])

    except GraphRecursionError:

        print(
            "Bot: Sorry, the workflow took too long. "
            "Please try again."
        )

    except Exception as error:

        logging.getLogger("team").exception(
            "Application error"
        )

        print("\nSomething went wrong!")
        print("Error:", error)
