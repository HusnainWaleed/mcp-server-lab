"""Pure tool implementation, separate from transport."""
RUNBOOKS = {
    'image_pull': 'Check image name, registry reachability and pull credentials.',
    'readiness': 'Inspect the readiness endpoint and application logs.',
    'recovery': 'Restore into a new database and verify expected records before cutover.',
}


def list_runbooks():
    return sorted(RUNBOOKS)


def get_runbook(topic: str) -> str:
    """Read a synthetic operations runbook by exact topic; never execute it."""
    if topic not in RUNBOOKS:
        raise ValueError('Unknown runbook topic; call list_runbooks first')
    return RUNBOOKS[topic]
