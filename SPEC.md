# FairToy spec

## Goal

A Finisher can see which of its toys may involve child labour, and trace each one back to the supplier.

## What the app must do

- Log in. Each user belongs to one Finisher and only sees and changes that Finisher's data.
  The API enforces this, not only the frontend.
- List the Finisher's toys, with an option to show only affected ones.
- For each toy, show its parts, quantities, factories and suppliers, and mark flagged suppliers.
- List the suppliers in the Finisher's supply chain. Flag or unflag them, after a confirmation.
- Show counts of toys, affected toys and flagged suppliers.

## Data

The six CSV files are imported into SQLite.

- A part and its sources are separate tables, because one part can be made in several places.
- A toy is identified by toy ID plus Finisher ID, because toy IDs repeat across Finishers.
- Factory address and city can be empty.

## Rules

- A toy is affected if any known supply path leads to a flagged supplier.
  This means possible exposure, not proof.
- A toy with no flagged path shows "No known exposure". It does not say the toy is safe.
- Where two Finishers share a toy ID, both get the same parts list.
- Flags are per Finisher and shared by its users.
- Affected status is worked out from the current flags and is not stored.
  Unflagging one supplier leaves a toy affected if another of its suppliers is still flagged.

## Done when

- Requests without a login are rejected.
- A Finisher cannot open another Finisher's toy.
- Flagging a supplier marks the connected toys, and unflagging reverses it.
- One Finisher's flags have no effect on another's.

## Not included

Sign up, password reset, roles, editing the source data, deployment, notifications,
and the recall or order-halt process.
