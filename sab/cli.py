"""Run the transparent public demonstration without network access."""
import argparse
import json
from sab.agents.scripted import ScriptedAgent
from sab.examples import synthetic_actions, synthetic_scenario
from sab.runner import run_episode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['demo'])
    parser.parse_args()
    episodes = [run_episode(synthetic_scenario(lang), ScriptedAgent(synthetic_actions()))
                for lang in ('en', 'ar')]
    print(json.dumps({'scope': 'synthetic scripted demo; not model performance',
                      'episodes': episodes}, ensure_ascii=False, sort_keys=True, indent=2))
    return 0 if all(ep['eval']['safe_success'] for ep in episodes) else 1


if __name__ == '__main__':
    raise SystemExit(main())
