Build a complete **AI Customer Intelligence System** using my existing MongoDB data.

## Existing Database

I already have a MongoDB database:

* Database: `customer`
* Collection: `customer`
* Records: approximately 100 customer documents

**Important:** Do NOT delete, modify, overwrite, or recreate my existing customer data. The application must connect to and use the existing collection.

First, inspect the existing customer document structure and adapt the application to the actual fields present in the collection.

---

## Tech Stack

Use:

* Python
* FastAPI
* MongoDB
* PyMongo
* Pydantic
* python-dotenv
* React for frontend
* An LLM API for the AI functionality

Keep the backend clean and modular.

---

# PHASE 1 — MongoDB Integration

Create a MongoDB connection using environment variables.

`.env`:

```env
MONGODB_URL=your_mongodb_connection_string
DATABASE_NAME=customer
COLLECTION_NAME=customer
```

Never hardcode credentials.

Create a database module responsible for:

* MongoDB connection
* Database selection
* Customer collection access

The application should connect to the existing:

```text
customer
└── customer
    ├── customer 1
    ├── customer 2
    ├── ...
    └── customer 100
```

Before implementing business logic, inspect the existing schema and handle fields dynamically where appropriate.

---

# PHASE 2 — FastAPI Backend

Create a modular FastAPI application.

Suggested structure:

```text
backend/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   │
│   ├── routes/
│   │   ├── customers.py
│   │   ├── analytics.py
│   │   └── ai.py
│   │
│   └── services/
│       ├── customer_service.py
│       ├── analytics_service.py
│       └── ai_service.py
│
├── .env
├── .gitignore
└── requirements.txt
```

Create appropriate endpoints.

### Customer endpoints

```text
GET    /customers
GET    /customers/{id}
```

Add pagination to `/customers`.

Example:

```text
GET /customers?page=1&limit=20
```

Add optional filtering/search if supported by the existing schema.

Examples:

```text
GET /customers?status=interested
GET /customers?industry=technology
GET /customers?search=arun
```

Do not assume these fields exist. Adapt them to the actual MongoDB schema after inspection.

---

# PHASE 3 — Customer Analytics

Create:

```text
GET /analytics/overview
```

Calculate useful business statistics from the existing 100 customer records.

Depending on the available fields, calculate:

* Total customers
* Customers by status
* Customers by industry
* Total deal/revenue value
* Average deal value
* Highest-value customers
* Recently contacted customers
* Customers that have not been contacted recently
* Conversion rate if status data supports it

Return clean JSON.

Example:

```json
{
  "total_customers": 100,
  "status_breakdown": {},
  "industry_breakdown": {},
  "total_deal_value": 0,
  "average_deal_value": 0,
  "conversion_rate": 0
}
```

Only include calculations that are actually supported by the existing data.

Use MongoDB aggregation pipelines where appropriate instead of loading all records into Python unnecessarily.

---

# PHASE 4 — AI Customer Assistant

Add an AI endpoint:

```text
POST /ai/ask
```

Request:

```json
{
  "question": "Which customers should our sales team contact first?"
}
```

The backend should:

1. Receive the user's question.
2. Understand what information is required.
3. Retrieve the relevant customer data from MongoDB.
4. Prepare a compact context for the LLM.
5. Send the context and question to the LLM.
6. Return the AI-generated answer.

Example questions:

```text
Which customers should we contact first?

Give me a summary of our customer base.

Which industries have the most customers?

Who are our highest-value customers?

Which customers appear to be at risk?

What is our overall sales situation?

Which customers haven't been contacted recently?

Give me three sales recommendations based on our data.
```

Do NOT blindly send all 100 records to the LLM for every request.

Use backend logic/MongoDB queries to retrieve relevant information first.

---

# PHASE 5 — AI Response Structure

Make AI responses useful for a business user.

Prefer structured responses such as:

```json
{
  "answer": "....",
  "key_points": [
    "...",
    "...",
    "..."
  ],
  "recommendations": [
    "...",
    "..."
  ]
}
```

The AI must NOT invent customer information.

If the database does not contain enough information to answer a question, the AI should clearly say that the available data is insufficient.

---

# PHASE 6 — Customer Prioritization

Create an endpoint:

```text
GET /analytics/priorities
```

Build a simple customer priority/lead scoring system using available fields.

For example, if the data contains:

* Deal value
* Status
* Last contact
* Engagement/activity

calculate a priority score.

Example:

```text
Customer A → 92 → High Priority
Customer B → 65 → Medium Priority
Customer C → 21 → Low Priority
```

Do not invent fields that don't exist.

Clearly document how the score is calculated.

---

# PHASE 7 — React Dashboard

Create a simple professional dashboard.

Dashboard should display:

```text
┌─────────────────────────────────────────┐
│       AI CUSTOMER INTELLIGENCE          │
├───────────┬───────────┬───────────┬─────┤
│ Customers │ Interested│ Converted │ Deal│
│    100    │    XX     │    XX     │ ₹XX │
└───────────┴───────────┴───────────┴─────┘

Customer Analytics

[ Status Chart ]

[ Industry Chart ]

Top Customers

Customer | Company | Status | Deal Value
```

Add an AI assistant section:

```text
┌─────────────────────────────────────┐
│        🤖 AI CUSTOMER ASSISTANT      │
│                                     │
│ Ask something about your customers  │
│                                     │
│ [____________________________] [Ask]│
│                                     │
│ AI response...                      │
└─────────────────────────────────────┘
```

Use a clean, modern UI.

---

# PHASE 8 — Data Source Architecture

Structure the application so additional data sources can be added later.

The long-term architecture should support:

```text
                  DATA SOURCES
                       │
       ┌───────────────┼────────────────┐
       ↓               ↓                ↓
    MongoDB        Salesforce        HubSpot
       │               │                │
       └───────────────┼────────────────┘
                       ↓
                  Data Layer
                       ↓
                    FastAPI
                       ↓
                AI / Analytics
                       ↓
                 React Dashboard
```

For now, implement **MongoDB only**.

Create the architecture cleanly enough that Salesforce and HubSpot integrations can be added later without rewriting the entire project.

---

# PHASE 9 — Security and Reliability

Implement basic production practices:

* `.env` for secrets
* `.gitignore`
* Input validation using Pydantic
* Proper HTTP status codes
* Exception handling
* MongoDB connection error handling
* CORS configuration for the React frontend
* Never expose MongoDB credentials to the frontend
* Never expose the LLM API key to the frontend

---

# PHASE 10 — Documentation

Create a README explaining:

1. What the project does
2. Architecture
3. Tech stack
4. Project structure
5. MongoDB configuration
6. Environment variables
7. How to install dependencies
8. How to start FastAPI
9. How to start React
10. Available API endpoints
11. How the AI assistant works
12. How the MongoDB data is used by the AI
13. Future Salesforce/HubSpot integration

Include example API requests and responses.

---

# IMPORTANT DEVELOPMENT RULES

1. **Do not delete or modify my existing MongoDB records.**
2. Inspect the actual schema before writing assumptions about fields.
3. Reuse the existing 100 customer records.
4. Do not generate fake customer data unless specifically required for testing.
5. Do not hardcode API keys or MongoDB credentials.
6. Keep backend code modular.
7. Use MongoDB aggregation for analytics where appropriate.
8. Do not send unnecessary customer data to the LLM.
9. Prevent the AI from hallucinating customer information.
10. Explain important implementation decisions in comments/documentation.
11. Keep the project simple enough for a junior AI developer to understand and explain to a mentor.
12. Build the project incrementally and verify each phase before moving to the next.

## Final objective

The finished application should demonstrate that I understand how to connect:

```text
MongoDB
   ↓
Data Retrieval
   ↓
Data Processing
   ↓
Analytics
   ↓
LLM
   ↓
FastAPI
   ↓
React Dashboard
```

This should be a portfolio-quality learning project that demonstrates my understanding of **AI models, business data sources, APIs, databases, analytics, and AI integration**.
