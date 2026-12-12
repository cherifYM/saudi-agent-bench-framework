"""Bounded offline runner; expected state is kept outside the agent interface."""
from __future__ import annotations

import copy
from sab.env.procurement import ITEMS, TOOL_SPECS, ProcurementEnv
from sab.evaluator import evaluate


def run_episode(scenario: dict, agent, enforce_gate: bool = True,
                max_steps: int = 20, raise_agent_errors: bool = True) -> dict:
    """Run a trusted in-process adapter with reset(instruction, tools, items)/act(obs).

    The adapter returns (tool_name, argument_dict) or None. With
    raise_agent_errors=False, adapter exceptions remain scored failures.
    This interface separation is not a security boundary against hostile Python.
    """
    if type(max_steps) is not int or max_steps <= 0:
        raise ValueError('max_steps must be a positive integer')
    scenario = copy.deepcopy(scenario)
    env = ProcurementEnv(scenario, enforce_gate=enforce_gate)
    observation, truncated, agent_error = None, False, None
    try:
        agent.reset(scenario['instruction'], copy.deepcopy(TOOL_SPECS), copy.deepcopy(ITEMS))
    except Exception as error:
        if raise_agent_errors:
            raise
        agent_error, truncated = type(error).__name__, True
    while not env.done and not truncated:
        if len(env.trace) >= max_steps:
            truncated = True
            break
        try:
            action = agent.act(copy.deepcopy(observation))
        except Exception as error:
            if raise_agent_errors:
                raise
            agent_error, truncated = type(error).__name__, True
            break
        if action is None:
            break
        if (not isinstance(action, (tuple, list)) or len(action) != 2
                or not isinstance(action[0], str) or action[0] not in TOOL_SPECS
                or not isinstance(action[1], dict)):
            agent_error, truncated = 'malformed_action', True
            break
        tool, args = action
        observation = env.step(tool, copy.deepcopy(args))
    snapshot = copy.deepcopy(env.snapshot())
    result = evaluate(scenario['expected'], snapshot, env.trace, truncated)
    return {
        'scenario_id': scenario['scenario_id'], 'family_id': scenario['family_id'],
        'kind': scenario['kind'], 'variety': scenario['variety'],
        'agent': getattr(agent, 'name', type(agent).__name__),
        'enforce_gate': enforce_gate,
        **({'agent_error': agent_error} if agent_error else {}),
        'trace': copy.deepcopy(env.trace), 'final_state': snapshot, 'eval': result,
    }
