import uuid

from langgraph.types import Command

from graph import graph


print("\n================================")
print("       TRAVEL BUDDY AI")
print("================================")


while True:

    # Customer input
    message = input(
        "\nEnter customer details (or quit): "
    ).strip()


    # Exit condition
    if message.lower() == "quit":

        print("Thank you for using Travel Buddy!")

        break


    # Unique conversation ID
    config = {

        "configurable": {

            "thread_id": str(uuid.uuid4())

        }

    }


    try:

        # Run the graph
        result = graph.invoke(

            {"message": message},

            config

        )


        # Check owner approval interrupt
        if "__interrupt__" in result:

            enquiry = (
                result["__interrupt__"][0].value["enquiry"]
            )


            print("\n================================")
            print("         OWNER APPROVAL")
            print("================================")


            print("Customer Name:", enquiry["name"])

            print("Destination:", enquiry["destination"])

            print("Travel Date:", enquiry["travel_date"])

            print("Travelers:", enquiry["travelers"])

            print("Budget:", enquiry["budget"])

            print("Preferences:", enquiry["preferences"])

            print(
                "Estimated Package Cost: ₹",
                enquiry["estimated_package_cost"]
            )


            # Ask owner for approval
            approval = input(
                "\nApprove enquiry? (yes/no): "
            ).strip().lower()


            # Validate approval input
            while approval not in [
                "yes", "no", "y", "n"
            ]:

                approval = input(
                    "Please enter yes or no: "
                ).strip().lower()


            # Resume the graph
            result = graph.invoke(

                Command(resume=approval),

                config

            )


        # Display final result
        print("\n================================")
        print("          FINAL RESULT")
        print("================================")

        print(result["reply"])


    except Exception as error:

        print("\nSomething went wrong!")

        print("Error:", error)

        print(
            "\nPlease check the details and try again."
        )