"""Write the 2024 concept studies (agent-frc/concept-study@2) with sha256 pins, plus the project partner sets.

  kickoff/partners/project-*.json   partner sets that change only BLUE's partners (B2, B3), on the seeded bots, with
                                    the project behaviors, so partners play the same behavior as every other robot in the
                                    scenario (the seeded partners/*.json use the seeded behaviors; not retested here)
  kickoff/study/tiny.json           two roles, one seed, one axis: checks the pipeline end to end
  kickoff/study/partners.json       reference + three candidates across five partner sets
  kickoff/study/sweeps.json         reference + three candidates, the scenario's own partners, explicit sweeps
  kickoff/study/partners-red.json   the partner study played from RED (R1; partner sets in R2, R3), for side pooling

Candidates with a climber play project-cycler-climb; turret-wing, which cannot fit under the STAGE to reach a chain,
plays project-cycler. The reference is the seeded median cycler with the climbing behavior, the same as every
other robot in the scenario.

Usage: python scripts/build_studies_2024.py [--seeds N]
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
K = ROOT / "kickoff"
STUDY = K / "study"
KERNEL = "bd608d1046a208a0a5c50d6d10b6d6a8c8f57f1e"
CANDIDATES = {"under-stage-pivot": "project-cycler-climb", "turret-wing": "project-cycler",
              "subwoofer-dasher": "project-cycler-climb", "low-turret": "project-cycler-climb"}


def write(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(data, indent=2) + "\n").encode("utf-8"))


def pin(path: Path) -> dict:
    """A {file, sha256} pin, relative to the study folder."""
    return {"file": (Path("..") / path.relative_to(K)).as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def partners(al: str = "BLUE") -> dict:
    climb, cycle = "../behaviors/project-cycler-climb.json", "../behaviors/project-cycler.json"
    slot = {"kit": ("../bots/kit-workhorse.json", cycle), "mid": ("../bots/median-cycler.json", climb),
            "strong": ("../bots/strong-cycler.json", climb)}
    sets = {
        "weak": ("Two seeded kit workhorses (3.6 m/s, no turret, no climber), rookie drivers.", ("kit", "rookie"), ("kit", "rookie")),
        "mid": ("Two seeded median cyclers that climb, veteran drivers (the scenario's own partners).", ("mid", "veteran"), ("mid", "veteran")),
        "strong": ("Two seeded strong cyclers that climb, elite drivers.", ("strong", "elite"), ("strong", "elite")),
        "mixed": ("One seeded strong cycler (elite) and one kit workhorse (rookie).", ("strong", "elite"), ("kit", "rookie")),
    }
    out = {}
    other = "RED" if al == "BLUE" else "BLUE"
    a = al[0]
    for sid, (basis, b2, b3) in sets.items():
        doc = {"schema": "agent-frc/concept-ecosystem@1", "id": f"project-{sid}" + ("" if al == "BLUE" else "-red"),
               "name": f"{al} partners: {sid}",
               "basis": basis + f" Only {al}'s partners change; {other} stays three climbing median cyclers.",
               "slots": {s: {"bot": slot[b[0]][0], "behavior": slot[b[0]][1], "driver": b[1]}
                         for s, b in ((f"{a}2", b2), (f"{a}3", b3))}}
        path = K / (f"partners/project-{sid}.json" if al == "BLUE" else f"partners/project-{sid}-red.json")
        write(path, doc)
        out[sid] = (path, basis)
    return out


def roles(only=None) -> list[dict]:
    rows = [{"id": "reference", "basis": "Seeded median cycler with the climbing behavior: the robot a candidate must beat.",
             "concept": pin(K / "bots/median-cycler.json"), "behavior": pin(K / "behaviors/project-cycler-climb.json")}]
    for c, beh in CANDIDATES.items():
        rows.append({"id": c, "basis": f"Candidate {c} (kickoff/concepts/{c}.json), behavior {beh}.",
                     "concept": pin(K / f"concepts/{c}.json"), "behavior": pin(K / f"behaviors/{beh}.json")})
    return [r for r in rows if only is None or r["id"] in only]


def context(slot: str = "B1") -> dict:
    return {"id": "regional", "scenario": "../scenarios/regional.json", "slot": slot,
            "basis": (f"Regional qualification: {slot} is the candidate; its partners and the opponents are climbing median cyclers; "
                      "native preloads, SPIKE MARK stock and own-SOURCE feeds.")}


def main() -> int:
    seeds = list(range(1, int(sys.argv[sys.argv.index("--seeds") + 1]) + 1)) if "--seeds" in sys.argv else list(range(1, 13))
    psets = partners()
    base = {"schema": "agent-frc/concept-study@2", "side": "blue", "mode": "kinematic", "kernelRevision": KERNEL}

    write(STUDY / "tiny.json", dict(base, id="tiny-2024", seeds=[1], roles=roles(["reference", "under-stage-pivot"]),
                                    contexts=[context()], conceptSweeps={"defaults": False, "axes": {"under-stage-pivot": [
                                        {"pointer": "/drive/topSpeed/value", "values": [4.0, 4.6]}]}}))

    write(STUDY / "partners.json", dict(
        base, id="partners-2024", seeds=seeds, roles=roles(), contexts=[context()],
        conceptSweeps={"defaults": False, "axes": {}}, referenceCandidate="reference",
        partnerSets=[{"id": sid, "basis": basis, "ecosystem": pin(path)} for sid, (path, basis) in psets.items()]
        + [{"id": "same-role", "basis": "Both BLUE partners are copies of the focal candidate.", "sameAsFocal": True}]))

    # The same partner study played from RED (R1, partners in R2 and R3): the project scenario is not side-fair,
    # and a one-sided study can name a different leader.
    rsets = partners("RED")
    write(STUDY / "partners-red.json", dict(
        base, side="red", id="partners-red-2024", seeds=seeds, roles=roles(), contexts=[context("R1")],
        conceptSweeps={"defaults": False, "axes": {}}, referenceCandidate="reference",
        partnerSets=[{"id": sid, "basis": basis, "ecosystem": pin(path)} for sid, (path, basis) in rsets.items()]
        + [{"id": "same-role", "basis": "Both RED partners are copies of the focal candidate.", "sameAsFocal": True}]))

    axes = {}
    for c in CANDIDATES:
        doc = json.loads((K / f"concepts/{c}.json").read_text(encoding="utf-8"))
        v = doc["drive"]["topSpeed"]["value"]
        s = doc["outputs"][0]["successFraction"]["value"]
        rows = [
            {"pointer": "/drive/topSpeed/value", "values": sorted({round(v * 0.7, 2), round(v * 0.85, 2), v})},
            {"pointer": "/outputs/0/successFraction/value", "values": sorted({round(s * 0.6, 3), round(s * 0.8, 3), s})},
        ]
        fwm = doc["outputs"][0]["ranged"].get("firesWhileMoving")
        if fwm:
            m = fwm["successFraction"]["value"]
            rows.append({"pointer": "/outputs/0/ranged/firesWhileMoving/successFraction/value",
                         "values": sorted({round(m * 0.75, 3), m, round(min(1.0, m * 1.15), 3)})})
        if "endgame" in doc:
            t = doc["endgame"]["climbTime"]["value"]
            rows.append({"pointer": "/endgame/climbTime/value", "values": sorted({t, t * 2, t * 4})})
        axes[c] = rows
    write(STUDY / "sweeps.json", dict(base, id="sweeps-2024", seeds=seeds, roles=roles(), contexts=[context()],
                                      conceptSweeps={"defaults": False, "axes": axes}))
    print("wrote", [p.name for p in sorted(STUDY.glob("*.json"))], "seeds", seeds)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
