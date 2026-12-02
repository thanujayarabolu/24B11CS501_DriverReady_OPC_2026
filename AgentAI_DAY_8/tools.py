
import csv
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq


# Load API key
env_path = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY missing. Check your .env file."
    )


# Initialize AI model
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    api_key=api_key,
    max_retries=3
)


# Travel package prices per person
PACKAGES = {
    "araku": 4999,
    "vizag": 1499,
    "hyderabad": 3999
}


# Get package price
def get_package_price(destination):
    destination = destination.lower().strip()
    return PACKAGES.get(destination)


# Save approved travel enquiry
def save_travel_enquiry(enquiry):
    os.makedirs("data", exist_ok=True)

    file_path = Path(__file__).parent / "data" / "travel_enquiries.csv"

    file_exists = file_path.exists()

    fieldnames = [
        "name",
        "destination",
        "travel_date",
        "travelers",
        "budget",
        "preferences",
        "estimated_package_cost"
    ]

    with open(
        file_path,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(enquiry)

    return "Travel enquiry saved successfully!"
