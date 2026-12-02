import csv
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq


# Load the .env file from this project folder
env_path = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=env_path)

# Get Groq API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY missing. Please check your .env file."
    )


# Initialize Groq AI model
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    api_key=api_key,
    max_retries=3
)


# Sample travel package prices per person
PACKAGES = {
    "araku": 4999,
    "vizag": 1499,
    "hyderabad": 3999
}


# Save approved travel enquiry into CSV
def save_travel_enquiry(enquiry):

    os.makedirs("data", exist_ok=True)

    file_path = "data/travel_enquiries.csv"

    file_exists = os.path.exists(file_path)

    with open(
        file_path,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "name",
                "destination",
                "travel_date",
                "travelers",
                "budget",
                "preferences",
                "estimated_package_cost"
            ]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(enquiry)

    return "Travel enquiry saved successfully!"