# FairToy

A small app for Finishers to flag a supplier for child labour and see which toys are affected.
The backend is FastAPI with SQLite, the frontend is React.

## How to run

Tested with Python 3.14.7. Node.js 22.12+ is required.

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

The available users are:

- FIN-001: `fin-001-user1`, `fin-001-user2`
- FIN-002: `fin-002-user1`, `fin-002-user2`
- FIN-003: `fin-003-user1`
- FIN-004: `fin-004-user1`
- FIN-005: `fin-005-user1`
- FIN-006: `fin-006-user1`
- FIN-007: `fin-007-user1`
- FIN-008: `fin-008-user1`

## Things I assumed

- Some parts come from more than one factory, and the data does not say which one was used for a toy.
  So if any source of a part is flagged, the toy counts as affected.
- Five toy IDs are used by two Finishers each, and the bill of materials has no Finisher ID.
  I gave both toys the same parts list. With a real customer I would check this first.
- A flag belongs to the Finisher, not to one user. Other Finishers do not see it.

## Known Limitations

- Toy and supplier lists are not paginated. Dashboard counts are calculated from the full API responses.
- Authentication uses JWT tokens stored in HttpOnly cookies. A token is issued on successful login and 
  expires after 60 minutes. The signing secret is generated at backend startup, so restarting the backend invalidates existing sessions.
- Authentication is configured for local HTTP usage, and seeded users share a demo password.
- The CSV importer adds and updates records but does not remove records deleted from the source files.

## Future Improvements

With more time, I would:

- Allow users to view affected toys and parts directly from a flagged supplier.
- Add a dedicated dashboard summary endpoint and pagination.
- Improve session expiry handling and production authentication configuration.
- Maintain supplier flag history, including who flagged a supplier, when and why.
- Introduce recall and order-halt tracking.
- Extend automated test coverage and improve keyboard accessibility.

## Screenshots

![Login](screenshots/login.png)

![Dashboard](screenshots/Dashboard.png)

![Suppliers](screenshots/suppliers.png)

![Toy details](screenshots/toy-details.png)
