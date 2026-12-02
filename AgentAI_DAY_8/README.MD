
# Day 8 - Travel Buddy AI Team

## Project Overview
Travel Buddy is an AI-powered travel assistant that helps customers
with travel enquiries and package information.

## Features
- Sales Agent
- Marketing Agent
- Owner Approval Agent
- Operations Agent
- Supervisor Agent
- Structured customer information extraction
- Travel package cost calculation
- Human approval workflow
- CSV enquiry storage
- Logging

## Sample Travel Packages

| Destination | Price per Person |
|---|---:|
| Araku | Rs. 4,999 |
| Vizag | Rs. 1,499 |
| Hyderabad | Rs. 3,999 |

## Technologies Used
- Python
- LangChain
- LangGraph
- Groq API
- Pydantic
- CSV

## Installation

```bash
pip install -r requirements.txt
```

## Environment Setup

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your `.env` file to GitHub.

## Run the Project

```bash
python app.py
```

## Workflow
1. Customer sends a travel enquiry.
2. Sales Agent extracts customer details.
3. Package cost is calculated.
4. Owner reviews the enquiry.
5. Approved enquiries are saved in CSV.
6. Rejected enquiries are not saved.

## Note
An approved enquiry is not a confirmed travel booking.
