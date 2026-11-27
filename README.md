# MCP Server Lab

Personal learning lab by Husnain Waleed.

## Current milestone

An MCP stdio server exposing list_runbooks and get_runbook using the official Python SDK. Tools return synthetic local text and never execute operational commands. The client initializes a real session, discovers tools, invokes a tool and checks rejection of an unknown topic.

## Run the demonstration

Python 3.12+. Run from this repository's root. No API key is required.

```sh
python -m venv .venv
# Windows PowerShell: .venv/Scripts/Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python examples/client.py
```

## Next milestone

Verify hosted client/server integration, add a host configuration example and structured tool results. Keep stdio protocol output separate from logs.

## Structure

- `src/`: implementation
- `tests/`: behavior and failure checks
- `examples/`: synthetic demonstration inputs
- `docs/`: design decisions, roadmap and demonstration notes
- `.github/workflows/`: CI

Learning reference: https://modelcontextprotocol.io/docs/develop/build-server

See [demonstration notes](docs/demo.md), [decisions](docs/decisions.md), [roadmap](docs/roadmap.md) and [provenance](CONTRIBUTING.md). Commit and push each tested milestone during active development. Scheduled future work is not configured.
