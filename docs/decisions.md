# Design decisions

Use Python 3.12 and small explicit components. Keep demos reproducible and separate offline baselines from model-backed features. Never commit keys, downloaded training corpora, or model artifacts.

The initial server pins official Python SDK 1.26.0 and uses its FastMCP API. This follows that release's API rather than claiming compatibility with the evolving latest tutorial. Hosted CI validates the pinned server/client combination.
