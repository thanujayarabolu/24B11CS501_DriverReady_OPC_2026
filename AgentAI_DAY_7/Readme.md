# ✈️ Travel Buddy – AI Travel Assistant

## 📌 Project Overview

Travel Buddy is an AI-powered travel enquiry assistant built using Python, LangChain, and LangGraph.

It helps travel service providers manage customer travel enquiries by automatically extracting customer details, calculating estimated package costs, and requesting owner approval before saving enquiries.

## 🎯 Project Objectives

- Collect customer travel details in a single message.
- Extract structured information using an AI model.
- Calculate estimated travel package costs.
- Get owner approval before saving enquiries.
- Store approved enquiries in a CSV file.

## 🛠️ Technologies Used

- Python
- LangChain
- LangGraph
- Groq LLM
- Pydantic
- CSV
- Python-dotenv

## 📂 Project Structure

```text
ai-first-class/
│
├── app.py
├── graph.py
├── tools.py
├── requirements.txt
├── .env
├── .gitignore
│
└── data/
    └── travel_enquiries.csv
```

## ⚙️ Features

### 1. Customer Enquiry
Customers can provide their travel details in one message.

### 2. AI Information Extraction
The AI extracts:
- Customer Name
- Destination
- Travel Date
- Number of Travelers
- Budget
- Travel Preferences

### 3. Package Cost Calculation

Sample package prices per person:

| Destination | Price |
|---|---:|
| Araku | ₹4,999 |
| Vizag | ₹1,499 |
| Hyderabad | ₹3,999 |

Estimated Cost = Package Price × Number of Travelers.

### 4. Owner Approval
The owner can approve or reject the travel enquiry.

- **Yes:** The enquiry is saved.
- **No:** The enquiry is not saved.

### 5. CSV Data Storage
Approved travel enquiries are stored in:

`data/travel_enquiries.csv`

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd ai-first-class
```

### Step 3: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure API Key

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key. Never upload your `.env` file to GitHub.

### Step 7: Run the Application

```bash
python app.py
```

## 💻 Sample Customer Input

```text
My name is Ravi. I want to visit Araku.
My travel date is 24 December 2026.
We are 2 travelers.
Our total budget is 12000 rupees.
We prefer nature and sightseeing.
```

## 📊 Sample Cost Calculation

| Description | Value |
|---|---:|
| Destination | Araku |
| Package Price | ₹4,999 |
| Travelers | 2 |
| Estimated Cost | ₹9,998 |

## 🔄 Workflow

```text
Customer Enquiry
       ↓
AI Information Extraction
       ↓
Travel Cost Calculation
       ↓
Owner Approval
       ↓
   Approved?
    /      \
  Yes       No
   ↓         ↓
Save CSV   Reject
   ↓
Final Response
```

## 📌 Learning Outcomes

Through this project, I learned:

- Basics of AI Agents.
- Structured data extraction using LLMs.
- Building workflows using LangGraph.
- Creating reusable Python tools.
- Implementing human-in-the-loop approval.
- Saving structured data into CSV files.

## ⚠️ Note

This project is a learning prototype. Package prices are sample values for demonstration only. Saving an approved enquiry does not confirm a travel booking.

## 👩‍💻 Author

**Yarabolu Thanuja**

Computer Science and Engineering

GitHub: [thanujayarabolu](https://github.com/thanujayarabolu)
