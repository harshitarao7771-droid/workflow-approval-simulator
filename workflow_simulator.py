"""
Business Process Workflow Simulator
------------------------------------
Simulates a basic enterprise approval workflow (e.g., expense/leave/purchase
requests) with multiple user roles, status tracking, and an audit log.

Concepts demonstrated:
- Object-Oriented Programming (classes, encapsulation)
- State machine design (request status transitions)
- Role-based access logic
- Logging / audit trail (common in enterprise/ERP-style systems)
"""

import json
import os
from datetime import datetime
from enum import Enum


class RequestStatus(Enum):
    PENDING = "Pending"
    APPROVED = "Approved"
    REJECTED = "Rejected"


class Role(Enum):
    EMPLOYEE = "Employee"
    MANAGER = "Manager"
    ADMIN = "Admin"


class User:
    def __init__(self, user_id, name, role: Role):
        self.user_id = user_id
        self.name = name
        self.role = role

    def __str__(self):
        return f"{self.name} ({self.role.value})"


class Request:
    _id_counter = 1

    def __init__(self, requester: User, title, description, amount=0.0):
        self.request_id = Request._id_counter
        Request._id_counter += 1
        self.requester = requester
        self.title = title
        self.description = description
        self.amount = amount
        self.status = RequestStatus.PENDING
        self.created_at = datetime.now().isoformat(timespec="seconds")
        self.history = [f"[{self.created_at}] Created by {requester.name}"]

    def update_status(self, new_status: RequestStatus, actor: User, remarks=""):
        self.status = new_status
        timestamp = datetime.now().isoformat(timespec="seconds")
        entry = f"[{timestamp}] {new_status.value} by {actor.name}"
        if remarks:
            entry += f" — Remarks: {remarks}"
        self.history.append(entry)

    def to_dict(self):
        return {
            "request_id": self.request_id,
            "title": self.title,
            "description": self.description,
            "amount": self.amount,
            "status": self.status.value,
            "requester": self.requester.name,
            "created_at": self.created_at,
            "history": self.history,
        }


class WorkflowSystem:
    def __init__(self, data_file="workflow_data.json"):
        self.users = {}
        self.requests = {}
        self.data_file = data_file

    # ---------- User Management ----------
    def add_user(self, user_id, name, role: Role):
        user = User(user_id, name, role)
        self.users[user_id] = user
        return user

    # ---------- Request Lifecycle ----------
    def create_request(self, requester: User, title, description, amount=0.0):
        req = Request(requester, title, description, amount)
        self.requests[req.request_id] = req
        print(f"Request #{req.request_id} created: '{title}' (Status: {req.status.value})")
        return req

    def approve_request(self, request_id, approver: User, remarks=""):
        self._change_status(request_id, approver, RequestStatus.APPROVED, remarks)

    def reject_request(self, request_id, approver: User, remarks=""):
        self._change_status(request_id, approver, RequestStatus.REJECTED, remarks)

    def _change_status(self, request_id, approver: User, status: RequestStatus, remarks):
        if approver.role not in (Role.MANAGER, Role.ADMIN):
            print(f"Access denied: {approver.name} does not have approval rights.")
            return
        req = self.requests.get(request_id)
        if not req:
            print(f"Request #{request_id} not found.")
            return
        if req.status != RequestStatus.PENDING:
            print(f"Request #{request_id} already {req.status.value}. No action taken.")
            return
        req.update_status(status, approver, remarks)
        print(f"Request #{request_id} marked as {status.value} by {approver.name}.")

    # ---------- Reporting ----------
    def list_requests(self, status_filter: RequestStatus = None):
        print("\n--- Requests ---")
        for req in self.requests.values():
            if status_filter and req.status != status_filter:
                continue
            print(f"#{req.request_id} | {req.title} | {req.status.value} | "
                  f"Requested by {req.requester.name} | Amount: {req.amount}")
        print()

    def show_history(self, request_id):
        req = self.requests.get(request_id)
        if not req:
            print(f"Request #{request_id} not found.")
            return
        print(f"\n--- History for Request #{request_id} ---")
        for entry in req.history:
            print(entry)
        print()

    # ---------- Persistence ----------
    def save_to_file(self):
        data = [req.to_dict() for req in self.requests.values()]
        with open(self.data_file, "w") as f:
            json.dump(data, f, indent=4)
        print(f"Saved {len(data)} request(s) to {self.data_file}")


def demo():
    system = WorkflowSystem()

    # Create users with different roles
    alice = system.add_user(1, "Alice", Role.EMPLOYEE)
    bob = system.add_user(2, "Bob", Role.MANAGER)
    carol = system.add_user(3, "Carol", Role.EMPLOYEE)

    # Employees create requests
    r1 = system.create_request(alice, "Laptop Purchase", "New laptop for development work", 75000)
    r2 = system.create_request(carol, "Conference Travel", "Travel approval for tech conference", 30000)

    # Manager reviews requests
    system.approve_request(r1.request_id, bob, remarks="Approved within budget")
    system.reject_request(r2.request_id, bob, remarks="Budget constraints this quarter")

    # An employee tries to approve (should be denied)
    system.approve_request(r1.request_id, alice)

    # Reporting
    system.list_requests()
    system.list_requests(status_filter=RequestStatus.APPROVED)
    system.show_history(r1.request_id)

    # Save audit data
    system.save_to_file()


if __name__ == "__main__":
    demo()
