# FairToy

FairToy helps Finishers identify child labour exposure across their
product lines by tracing toys through parts, factories and suppliers.

## Tech Stack

- Backend: Python, FastAPI, SQLAlchemy, SQLite
- Frontend: React, TypeScript, Bootstrap
- Authentication: JWT with HttpOnly cookies
- Testing: Pytest

## Getting Started

Prerequisites: Python 3.11+ and Node.js 22.12+.

### Backend

From the project root:

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment.

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies, initialize the database and import the CSV data:

```bash
pip install -r requirements.txt
python -m scripts.init_db
python -m scripts.import_csv
uvicorn app.main:app --reload
```

API documentation: http://localhost:8000/docs

### Frontend

Open a separate terminal from the project root:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

## Demo Accounts

| Username | Password | Finisher |
|---|---|---|
| fin-001-user1 | FairToy123! | FIN-001 |
| fin-001-user2 | FairToy123! | FIN-001 |
| fin-002-user1 | FairToy123! | FIN-002 |
| fin-002-user2 | FairToy123! | FIN-002 |

Ten users are seeded across eight Finishers.

## Features

- View toys and their parts, factories and suppliers.
- Flag and unflag suppliers for child labour.
- Filter affected toys and trace their exposure.
- View dashboard summary counts.
- Access data belonging only to the authenticated Finisher.

## Data Assumptions

- A part can be manufactured by multiple suppliers.
- A toy is considered affected if any known supply path leads
  to a flagged supplier. The source data does not identify which
  supplier was actually used for a particular toy.
- Toy IDs can be shared across Finishers. Since the bill of materials
  does not contain a Finisher ID, shared toy IDs are assumed to have
  the same parts list.
- Supplier flags are Finisher-specific and shared between users
  belonging to the same Finisher.
- Exposure is calculated from current supplier flags rather than
  stored separately.

## Running Tests

From the backend directory:

```bash
python -m pytest -v
```

The tests cover authentication, Finisher data isolation,
affected-toy calculation and supplier flag isolation.

Tests use a separate in-memory SQLite database.

## Future Improvements

- Show affected toys directly from a flagged supplier.
- Maintain a history of supplier flagging decisions.
- Improve session expiry handling and dialog accessibility.
- Configure a persistent JWT secret for production. Currently,
  restarting the backend invalidates existing sessions.