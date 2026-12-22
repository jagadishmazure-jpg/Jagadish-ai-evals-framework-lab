"""Data model: everything that can change output is part of the input."""
from __future__ import annotations
import hashlib, json
from dataclasses import dataclass

@dataclass(frozen=True)
class InputBundle:
    """The full evaluation input, not only the user query."""
    query: str
    retrieved_data: tuple = ()
    system_config: tuple = ()
    business_rules: tuple = ()
    session_context: tuple = ()
    user_metadata: tuple = ()

    def __post_init__(self):
        if not self.query or not self.query.strip():
            raise ValueError("query must not be empty")

    def missing_parts(self):
        parts = {"retrieved_data": self.retrieved_data, "system_config": self.system_config,
                 "business_rules": self.business_rules, "session_context": self.session_context,
                 "user_metadata": self.user_metadata}
        return [name for name, value in parts.items() if not value]

    def is_complete(self):
        return not self.missing_parts()

    def fingerprint(self):
        """Stable id: change any part and the case is a different case."""
        payload = json.dumps({"query": self.query, "retrieved_data": self.retrieved_data,
            "system_config": self.system_config, "business_rules": self.business_rules,
            "session_context": self.session_context, "user_metadata": self.user_metadata}, sort_keys=True)
        return hashlib.sha256(payload.encode()).hexdigest()[:12]

@dataclass(frozen=True)
class Rubric:
    """A rule book for one quality dimension: acceptable vs not acceptable."""
    dimension: str
    acceptable_signals: tuple
    unacceptable_signals: tuple = ()
    acceptable_example: str = ""
    unacceptable_example: str = ""

    def __post_init__(self):
        if not self.dimension.strip():
            raise ValueError("dimension must not be empty")
        if not self.acceptable_signals:
            raise ValueError("rubric needs at least one acceptable signal")

@dataclass(frozen=True)
class DimensionResult:
    dimension: str
    passed: bool
    reason: str
