"""Versatility: rehearse each 2024 candidate in B1 with a spread of BLUE partners.

Run like scripts/run_study_2024.py (runtime interpreter, PYTHON and AGENT_FRC_PLUGIN set). Each partner set is a
native agent-frc/concept-alliance@1 file in kickoff/partners/ passed with --blue-alliance; B1 is swapped to the
candidate with --swap-bot, which takes precedence. RED stays the regional cast. Agent FRC has no native sweep over
partner sets that a 2024 study can use, so this loop is project code. Writes kickoff/evidence/partners.json.
"""

from __future__ import annotations

import json
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_study_2024 as study  # noqa: E402

PARTNERS = ("weak", "mid", "strong", "mixed", "climb-overlap")
CONTEXTS = ("regional-subwoofer", "regional-podium")
SEEDS = (1, 2)


def main() -> None:
    jobs = [(c, ctx, s, p) for c in study.CANDIDATES for p in PARTNERS for ctx in CONTEXTS for s in SEEDS]

    def go(job):
        c, ctx, s, p = job
        r = study.run_one(c, ctx, s, [], "partners", ("--blue-alliance", f"partners/{p}.json"), f"--{p}")
        return r | {"partners": p}

    with ThreadPoolExecutor(8) as pool:
        rows = list(pool.map(go, jobs))
    ok = [r for r in rows if "error" not in r]
    table = {}
    for c in study.CANDIDATES:
        per = {}
        for p in PARTNERS:
            m = [r["margin"] for r in ok if r["candidate"] == c and r["partners"] == p]
            per[p] = {"meanMargin": round(statistics.fmean(m), 2) if m else None, "n": len(m),
                      "byContext": {ctx: round(statistics.fmean([r["margin"] for r in ok if r["candidate"] == c and r["partners"] == p and r["context"] == ctx]), 2)
                                    for ctx in CONTEXTS if any(r["candidate"] == c and r["partners"] == p and r["context"] == ctx for r in ok)},
                      "b1Speaker": round(statistics.fmean([r["b1"]["speakerAuto"] + r["b1"]["speakerTeleop"] for r in ok if r["candidate"] == c and r["partners"] == p]), 2) if m else None,
                      "b1Climbs": sum(1 for r in ok if r["candidate"] == c and r["partners"] == p and r["b1"]["onstage"])}
        means = [v["meanMargin"] for v in per.values() if v["meanMargin"] is not None]
        table[c] = {"byPartners": per, "meanAcrossPartners": round(statistics.fmean(means), 2),
                    "spread": round(max(means) - min(means), 2), "stdevAcrossPartners": round(statistics.stdev(means), 2),
                    "worstPartners": min(per, key=lambda k: per[k]["meanMargin"])}
    # Paired versatility: candidate minus the reference shooter, per partner set, so partner strength cancels.
    for c in study.CANDIDATES:
        if c == "reference":
            continue
        lift = {p: round(table[c]["byPartners"][p]["meanMargin"] - table["reference"]["byPartners"][p]["meanMargin"], 2) for p in PARTNERS}
        table[c]["liftOverReferenceByPartners"] = lift
        table[c]["liftSpread"] = round(max(lift.values()) - min(lift.values()), 2)
    doc = {"schema": "agent-frc-2024-poc/concept-partners@1", "provenance": study.provenance(),
           "basis": "B1 swapped to each candidate; B2-B3 from each native concept-alliance@1 partner set; RED, field, "
                    "stock and starts fixed; regional SUBWOOFER and PODIUM contexts, seeds 1-2, paired across candidates. "
                    "Points from scripts/score_crescendo.py.",
           "summary": table, "errors": [r for r in rows if "error" in r], "runs": rows}
    (study.KICKOFF / "evidence" / "partners.json").write_bytes((json.dumps(doc, indent=1) + "\n").encode("utf-8"))
    print(json.dumps({c: {k: v for k, v in t.items() if k != "byPartners"} | {"byPartners": {p: x["meanMargin"] for p, x in t["byPartners"].items()}} for c, t in table.items()}, indent=1))
    print("errors", len(doc["errors"]))


if __name__ == "__main__":
    main()
