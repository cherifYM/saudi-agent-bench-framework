# Contributing

Open an issue with a reproducible problem or a proposed change. Pull requests
should explain the behavior change and include meaningful tests. Run:

```sh
python3 -m unittest discover -s tests -v
python3 -m sab.cli demo
```

Keep the core compatible with Python 3.9+ and dependency-free. Changes to scoring
semantics require an instrument-version change and documentation. Never weaken the
authority gate to make an agent pass. Keep gate-off behavior solely as a documented
negative control. New examples must be clearly fictional, machine authorship and
review status must be honest, and performance claims need reproducible evidence.

Do not submit private/held-out benchmark cases, solutions, real customer records,
credentials, proprietary code or assets without clear redistribution rights.
Contributions are accepted under this repository's MIT license; retain required
attribution and disclose any upstream obligations. Automated/AI-assisted work is
welcome when its provenance and validation are stated accurately.
