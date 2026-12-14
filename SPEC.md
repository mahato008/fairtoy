# FairToy — Application Specification

## 1. Objective

Build a simple application that allows a Finisher to identify potential child labour exposure across its product line by tracing toys through parts, factories and suppliers.

## 2. Functional Requirements

### Authentication

- Users must be able to log in and log out.
- Each user belongs to one Finisher.
- Users must only be able to view and modify data belonging to their Finisher.
- User accounts are seeded during data initialization.

### Toys

- A Finisher must be able to view its toys.
- A Finisher must be able to filter affected toys.
- Each toy must have a details view showing its required parts, quantities, factories and suppliers.
- Flagged suppliers must be identifiable in the toy details view.

### Suppliers

- A Finisher must be able to view suppliers associated with its toys.
- A Finisher must be able to flag a supplier for child labour.
- A Finisher must be able to remove an existing flag.
- Flagging and unflagging require user confirmation.

### Dashboard

- Display the total number of toys.
- Display the number of affected toys.
- Display the number of flagged suppliers.
- Update these counts after a supplier flag changes.

## 3. Data Requirements

The application uses the six provided CSV files as its initial data source.

- finishers.csv
- suppliers.csv
- factories.csv
- parts.csv
- toys.csv
- bill_of_materials.csv

The data is normalized into a relational database during import.

Parts and their manufacturing sources are stored separately because a part can be manufactured by multiple suppliers.

A toy is uniquely identified by its toy ID and Finisher ID.

Missing factory address information is allowed.

## 4. Business Rules and Assumptions

- A toy is considered affected if at least one of its known supply paths leads to a flagged supplier.
- The source data does not identify which supplier was actually used when a part has multiple manufacturing sources. Therefore, affected status represents potential exposure.
- A toy without a flagged supply path is displayed as having no known exposure, rather than being considered safe.
- Five toy IDs are shared across two Finishers each. Since the bill of materials does not contain a Finisher ID, these toys are assumed to have the same parts list.
- Supplier flags belong to a Finisher rather than an individual user.
- Users belonging to the same Finisher share supplier flags.
- Removing a supplier flag does not remove a toy's affected status if another connected supplier remains flagged.
- Affected status is calculated from the current supplier flags and is not stored separately.

## 5. Non-Functional Requirements

- The backend must enforce data isolation independently of the frontend.
- Passwords must not be stored in plain text.
- The application must be easy to set up and run locally.
- Data must persist across application restarts.
- The implementation should remain simple and maintainable within the assignment's time constraints.

## 6. Acceptance Criteria

- A user with valid credentials can access the dashboard.
- Unauthenticated users cannot access protected API endpoints.
- A Finisher cannot access another Finisher's exclusive toys.
- Flagging a supplier marks connected toys as affected.
- Affected toys can be traced back to the flagged supplier.
- The affected-only filter returns only affected toys.
- Removing a flag recalculates toy exposure.
- Supplier flags are shared between users of the same Finisher but isolated from other Finishers.
- Dashboard counts reflect changes to supplier flags.

## 7. Out of Scope

- User registration and password reset
- Role-based access control
- Manual management of master data
- Deployment and infrastructure
- Real-time updates and notifications
- Recall and order-halt workflows