"""fleetbrief — publish conflicts between agent runs, not their raw logs."""
from __future__ import annotations


def brief(runs: list[list[str]]) -> dict:
    if len(runs) < 2:
        raise ValueError("at least two runs required")
    cleaned = []
    for run in runs:
        claims = []
        for claim in run:
            text = claim.strip()
            if not text:
                raise ValueError("blank claim")
            claims.append(text)
        if len(set(claims)) != len(claims):
            raise ValueError("duplicate claim inside a run")
        cleaned.append(set(claims))
    shared = set.intersection(*cleaned) if cleaned else set()
    only = {str(index): sorted(claims - shared) for index, claims in enumerate(cleaned)}
    return {"shared": sorted(shared), "only": only}
