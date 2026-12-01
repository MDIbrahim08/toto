"""
trustos/apps/banking_app.py
===========================
TrustOS Banking App — Simulates smartphone digital wallet & banking engine.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class Transaction:
    id: str
    recipient: str
    amount: float
    description: str
    timestamp: float
    status: str = "COMPLETED"


class BankingApp:
    """Simulated Banking application storing balances and managing ledger transfers."""

    def __init__(self):
        self.account_id = "ACCT-7892-4410-SAFE"
        self.balance: float = 14850.75
        self.transactions: List[Transaction] = [
            Transaction("TX-101", "Coffee Shop Roasters", 4.75, "Morning espresso", time.time() - 86400),
            Transaction("TX-102", "Grocery Market", 112.40, "Weekly groceries", time.time() - 43200),
            Transaction("TX-103", "Payroll Direct Deposit", -4250.00, "Employer monthly pay", time.time() - 259200),
        ]

    def get_balance(self) -> Dict[str, Any]:
        """Returns current account balance and recent transactions."""
        return {
            "account_id": self.account_id,
            "balance": self.balance,
            "currency": "USD",
            "recent_count": len(self.transactions)
        }

    def transfer_money(self, recipient: str, amount: float, description: str = "") -> Dict[str, Any]:
        """Performs a financial transfer."""
        if amount <= 0:
            raise ValueError("Transfer amount must be strictly positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds for requested transfer")

        self.balance -= amount
        tx = Transaction(
            id=f"TX-{int(time.time())}",
            recipient=recipient,
            amount=amount,
            description=description or f"Transfer to {recipient}",
            timestamp=time.time(),
            status="COMPLETED"
        )
        self.transactions.insert(0, tx)

        return {
            "status": "SUCCESS",
            "transaction_id": tx.id,
            "amount": amount,
            "recipient": recipient,
            "remaining_balance": self.balance
        }

    def pay_utility_bill(self, bill_name: str, amount: float) -> Dict[str, Any]:
        """Pays an authorized utility service."""
        return self.transfer_money(recipient=f"UTILITY:{bill_name}", amount=amount, description=f"Bill payment: {bill_name}")
