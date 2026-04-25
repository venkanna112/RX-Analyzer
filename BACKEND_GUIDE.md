# Prescription Guard Backend

This is a production-ready FastAPI backend designed for clinical-grade drug interaction analysis and prescription management.

## Tech Stack
- **Framework**: FastAPI
- **Database**: PostgreSQL with SQLAlchemy (Async)
- **Migrations**: Alembic
- **Validation**: Pydantic v2
- **Networking**: httpx (Async)
- **Caching**: In-memory TTL Cache (extensible to Redis)

## Setup Instructions

### 1. Environment Configuration
Ensure you have a PostgreSQL instance running. Create a `.env` file in the root directory (one has been pre-created for you).

```env
DATABASE_URL="postgresql+asyncpg://user:password@localhost:5432/prescription_db"
OPENFDA_API_KEY="your_api_key_here"
```

### 2. Install Dependencies
It is recommended to use a virtual environment.

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Install
pip install -r requirements.txt
```

### 3. Database Migrations
Initialize the database schema using Alembic.

```bash
# Generate the first migration
alembic revision --autogenerate -m "initial_schema"

# Apply migrations
alembic upgrade head
```

### 4. Run the Server
Start the development server with Uvicorn.

```bash
uvicorn app.main:app --reload
```

## API Documentation
Once the server is running, visit:
- **Interactive Docs (Swagger)**: http://127.0.0.1:8000/docs
- **Alternative Docs (Redoc)**: http://127.0.0.1:8000/redoc

## Key Features
- **Normalization Engine**: Cleans drug names (e.g., "Aspirin 500mg Tab" -> "aspirin") to ensure consistent lookups.
- **Async Aggregator**: Fetches data from multiple clinical sources (openFDA, DailyMed, etc.) in parallel using `asyncio`.
- **Interaction Engine**: Deductive logic to identify conflicts based on safety label context (e.g., bleeding risks, cardiac conduction).
- **Intelligent Caching**: Avoids redundant API calls to external services, improving performance and respecting rate limits.
- **Relational Intelligence**: Stores interactions once discovered, building a local knowledge base over time.
