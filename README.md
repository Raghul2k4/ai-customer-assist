# AI Customer Intelligence System

An AI-powered customer intelligence platform that connects MongoDB data to a FastAPI backend and a React dashboard. It provides customer analytics, lead prioritization, and an AI assistant for business insights.

## Architecture

```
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

Currently, the application uses **MongoDB** as the sole data source. The architecture is structured so Salesforce and HubSpot integrations can be added later without rewriting the project.

## Tech Stack

- **Backend:** Python, FastAPI, PyMongo, Pydantic, python-dotenv
- **Frontend:** React, Vite, Axios, Recharts
- **Database:** MongoDB
- **AI:** OpenAI-compatible LLM API

## Project Structure

```
C:\projects\Python\ai-customer-assist
├── Agent.md
├── backend/
│   ├── .env
│   ├── .gitignore
│   ├── requirements.txt
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       ├── database.py
│       ├── models.py
│       ├── routes/
│       │   ├── customers.py
│       │   ├── analytics.py
│       │   └── ai.py
│       └── services/
│           ├── customer_service.py
│           ├── analytics_service.py
│           └── ai_service.py
└── frontend/
    ├── package.json
    ├── vite.config.js
    ├── index.html
    └── src/
        ├── main.jsx
        ├── App.jsx
        ├── App.css
        ├── index.css
        ├── services/
        │   └── api.js
        └── components/
            ├── Dashboard.jsx
            ├── StatsCards.jsx
            ├── Charts.jsx
            ├── TopCustomers.jsx
            └── AIAssistant.jsx
```

## MongoDB Configuration

The application connects to an existing MongoDB database:

- **Database:** `customer`
- **Collection:** `customer`
- **Records:** ~100 customer documents

### Document Schema

| Field | Type | Description |
|-------|------|-------------|
| `_id` | ObjectId | Unique identifier |
| `name` | string | Customer name |
| `company` | string | Company name |
| `email` | string | Email address |
| `industry` | string | Industry category |
| `status` | string | Lead/Won/Lost/Qualified/etc |
| `deal_value` | number | Deal value in currency |
| `last_contact` | string | Last contact date |

## Environment Variables

### Backend (`backend/.env`)

```env
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=customer
COLLECTION_NAME=customer

LLM_API_KEY=your_openai_compatible_api_key_here
LLM_BASE_URL=https://api.openai.com/v1
LLM_MODEL=gpt-4o-mini

FASTAPI_URL=http://localhost:8000
```

**Important:**
- Never commit `.env` to version control.
- MongoDB credentials and LLM API keys are never exposed to the frontend.

## Installation

### Backend

```bash
cd backend
python -m pip install -r requirements.txt
```

### Frontend

```bash
cd frontend
npm install
```

## Running the Application

### Start MongoDB

Ensure MongoDB is running locally on port 27017.

### Start FastAPI Backend

```bash
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

API available at: `http://localhost:8000`
Interactive docs at: `http://localhost:8000/docs`

### Start React Frontend

```bash
cd frontend
npm run dev
```

Dashboard available at: `http://localhost:5173`

## Available API Endpoints

### Customers

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/customers` | List customers with pagination and filters |
| GET | `/customers/{id}` | Get a single customer by ID |

**Query Parameters for `/customers`:**
- `page` (default: 1)
- `limit` (default: 20, max: 100)
- `status` (optional filter)
- `industry` (optional filter)
- `search` (optional, searches name, company, email)

### Analytics

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/analytics/overview` | Customer analytics overview |
| GET | `/analytics/priorities` | Customer priority scoring |

### AI Assistant

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/ai/ask` | Ask the AI assistant about customers |

**Request Body:**
```json
{
  "question": "Which customers should our sales team contact first?"
}
```

## How the AI Assistant Works

1. The backend receives the user's question.
2. `build_context()` retrieves relevant customer data from MongoDB using aggregation pipelines and targeted queries.
3. The context and question are sent to the LLM API with a system prompt that instructs the model to use only the provided context.
4. The AI returns a structured JSON response with `answer`, `key_points`, and `recommendations`.

**Context Optimization:**
- Only relevant data is fetched based on the question keywords.
- The AI never receives all 100 records blindly.
- If the database lacks sufficient information, the AI clearly states that the data is insufficient.

## Customer Prioritization

The `/analytics/priorities` endpoint calculates a priority score (0-100) based on:

- **Deal value** (up to 40 points)
- **Status** (up to 25 points: Won, Negotiation, Qualified, etc.)
- **Last contact recency** (up to 20 points)

Priority levels:
- **High Priority:** Score >= 75
- **Medium Priority:** Score >= 45
- **Low Priority:** Score < 45

## Security and Reliability

- `.env` for all secrets (never hardcoded)
- `.gitignore` excludes sensitive files
- Input validation using Pydantic models
- Proper HTTP status codes
- MongoDB connection error handling
- CORS configured for React frontend only
- LLM API key never exposed to frontend

## Future Salesforce/HubSpot Integration

To add a new data source:

1. Create a new service in `backend/app/services/` (e.g., `salesforce_service.py`)
2. Implement the same interface methods as `customer_service.py`
3. Add new routes in `backend/app/routes/` or extend existing ones
4. Update `backend/app/database.py` to support multiple data sources

The modular service architecture ensures the core analytics and AI logic remains unchanged when new data sources are added.

## Example API Requests

### Get customers with pagination

```bash
curl "http://localhost:8000/customers?page=1&limit=20"
```

### Filter by status

```bash
curl "http://localhost:8000/customers?status=Won"
```

### Search customers

```bash
curl "http://localhost:8000/customers?search=amber"
```

### Get analytics overview

```bash
curl "http://localhost:8000/analytics/overview"
```

### Ask the AI assistant

```bash
curl -X POST "http://localhost:8000/ai/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "Give me three sales recommendations based on our data"}'
```

## License

This project is a portfolio learning project.
