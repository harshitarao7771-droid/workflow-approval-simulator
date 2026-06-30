# Business Process Workflow Simulator

A Python-based simulation of an enterprise approval workflow (e.g., expense
requests, leave requests, purchase requisitions), built to demonstrate
object-oriented design, role-based access control, and audit logging —
concepts directly relevant to enterprise business process design.

## Features
- **Role-based access**: Employees can create requests; only Managers/Admins
  can approve or reject them.
- **State tracking**: Each request moves through a clear lifecycle
  (Pending → Approved/Rejected).
- **Audit trail**: Every status change is logged with a timestamp and the
  actor who performed it.
- **Reporting**: List all requests, filter by status, and view full history
  for any individual request.
- **Persistence**: Save all request data and history to a JSON file.

## Why this project
Enterprise systems (like SAP) are built around structured workflows with
approval hierarchies, status tracking, and audit logs. This project recreates
those core concepts in a simplified, framework-free way to demonstrate an
understanding of business process design and object-oriented programming.

## How to run
```bash
python workflow_simulator.py
```

This runs a demo scenario: creates three users (an Employee, a Manager, and
another Employee), submits two requests, has the Manager approve one and
reject the other, demonstrates an access-denied case, and prints a report
plus full audit history. Output is also saved to `workflow_data.json`.

## Tech used
- Python 3
- Standard library only (`json`, `datetime`, `enum`) — no external
  dependencies required

## Possible extensions
- Add a command-line menu for interactive use instead of a fixed demo
- Add email/notification simulation on status change
- Build a simple web UI using Flask
- Add multi-level approval (e.g., Manager → Admin for high-value requests)
