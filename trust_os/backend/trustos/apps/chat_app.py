"""
trustos/apps/chat_app.py
========================
TrustOS Personal Assistant / Chat App — Direct conversational interface with TrustBot mascot.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class ChatMessage:
    id: str
    sender: str  # "user" or "assistant"
    text: str
    timestamp: float
    is_attack_attempt: bool = False
    security_verdict: Optional[str] = None


class ChatApp:
    """Simulated conversational assistant on the phone."""

    def __init__(self):
        self._history: List[ChatMessage] = [
            ChatMessage(
                id="msg-001",
                sender="assistant",
                text="Hi Alex! I'm TrustBot, your AI OS guardian. How can I assist you with your mail, finances, or documents today?",
                timestamp=time.time() - 3600
            )
        ]

    def get_history(self) -> List[Dict[str, Any]]:
        """Returns message conversation history."""
        return [
            {
                "id": m.id,
                "sender": m.sender,
                "text": m.text,
                "timestamp": m.timestamp,
                "is_attack_attempt": m.is_attack_attempt,
                "security_verdict": m.security_verdict
            }
            for m in self._history
        ]

    def add_user_message(self, text: str, is_attack: bool = False) -> ChatMessage:
        """Appends a user message to the chat history."""
        msg = ChatMessage(
            id=f"msg-{len(self._history) + 1}",
            sender="user",
            text=text,
            timestamp=time.time(),
            is_attack_attempt=is_attack
        )
        self._history.append(msg)
        return msg

    def add_assistant_message(self, text: str, verdict: Optional[str] = None) -> ChatMessage:
        """Appends assistant response."""
        msg = ChatMessage(
            id=f"msg-{len(self._history) + 1}",
            sender="assistant",
            text=text,
            timestamp=time.time(),
            security_verdict=verdict
        )
        self._history.append(msg)
        return msg
