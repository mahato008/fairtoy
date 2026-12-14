# FairToy

A small app for Finishers to flag a supplier for child labour and see which toys are affected.
The backend is FastAPI with SQLite, the frontend is React.

## How to run

You need Python 3.11+ and Node.js 22.12+.

Backend:

```bash
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1     # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m scripts.init_db
python -m scripts.import_csv
uvicorn app.main:app --reload
```

Frontend, in a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Then open http://localhost:5173.

Tests (from `backend`): `python -m pytest`

## Logins

The password for every user is `FairToy123!`.

FIN-001 and FIN-002 have two users each (`fin-001-user1`, `fin-001-user2`, and so on).
The other Finishers have one (`fin-003-user1` to `fin-008-user1`).

## Things I assumed

- Some parts come from more than one factory, and the data does not say which one was used for a toy.
  So if any source of a part is flagged, the toy counts as affected.
- Five toy IDs are used by two Finishers each, and the bill of materials has no Finisher ID.
  I gave both toys the same parts list. With a real customer I would check this first.
- A flag belongs to the Finisher, not to one user. Other Finishers do not see it.

## What I would do next

- Show the affected toys directly from a flagged supplier.
- Keep a history of who flagged a supplier, when and why.
- Send the user back to login when the session expires.
- Load the JWT secret from the environment. Right now a backend restart logs everyone out.

## Screenshots

![Login](screenshots/login.png)

![Dashboard](screenshots/Dashboard.png)

![Suppliers](screenshots/suppliers.png)

![Toy details](screenshots/toy-details.png)
