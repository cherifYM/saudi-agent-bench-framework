"""Replays a fixed list of tool calls. Used for reference-action validation and tests."""
from __future__ import annotations


class ScriptedAgent:
    name = "scripted"

    def __init__(self, actions):
        self.actions = list(actions)

    def reset(self, instruction: str, tool_specs: dict, items: dict) -> None:
        self.i = 0

    def act(self, observation):
        if self.i >= len(self.actions):
            return None
        a = self.actions[self.i]
        self.i += 1
        return a["tool"], dict(a["args"])
