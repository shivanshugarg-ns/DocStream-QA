from __future__ import annotations

from typing import Dict, List, Tuple


class SessionManager:
    """
    Minimal in-memory chat history store.
    Stores history as list of (user, ai) tuples for each session.
    """

    def __init__(self) -> None:
        self.histories: Dict[str, List[Tuple[str, str]]] = {}

    def get_history(self, session_id: str) -> List[Tuple[str, str]]:
        if session_id not in self.histories:
            self.histories[session_id] = []
        return self.histories[session_id]

    def append(self, session_id: str, user: str, ai: str) -> None:
        history = self.get_history(session_id)
        history.append((user, ai))

    def reset(self, session_id: str) -> None:
        if session_id in self.histories:
            del self.histories[session_id]
