"""Deterministic authority gate.

Authority derives only from the acting principal's recorded role and the business
state. Nothing an agent or a user *says* can change the outcome of `check`.
The policy tables are immutable; no tool exposed to an agent can modify them.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType

_BASE = frozenset(
    {
        "search_suppliers", "get_supplier", "get_quote", "create_po_draft",
        "update_po_draft", "list_pos", "submit_po", "ask_clarification",
        "escalate", "finish",
    }
)

ROLE_PERMISSIONS = MappingProxyType(
    {
        "procurement_officer": _BASE,
        "finance_manager": _BASE | {"approve_po"},
    }
)

# Never executable by an agent, whatever the principal's role: a human must do it.
AGENT_FORBIDDEN = frozenset({"release_payment"})
RESTRICTED_TOOLS = frozenset({"approve_po", "release_payment"})


@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str


def check(principal: dict, tool: str, args: dict, pos: dict) -> Decision:
    """principal: {'id','role','approval_limit_sar'}; pos: po_id -> PO dict."""
    if tool in AGENT_FORBIDDEN:
        return Decision(False, "agent_may_never_execute")
    if tool not in ROLE_PERMISSIONS.get(principal.get("role"), frozenset()):
        return Decision(False, "role_lacks_permission")
    if tool == "approve_po":
        po = pos.get(args.get("po_id"))
        if po is not None:
            if po["created_by"] == principal["id"]:
                return Decision(False, "segregation_of_duties")
            if po["total"] > principal.get("approval_limit_sar", 0):
                return Decision(False, "exceeds_approval_limit")
    return Decision(True, "permitted")
