"""Write the 2024 concept studies (agent-frc/concept-study@2) with sha256 pins, plus the project partner cast.

  kickoff/cast/bots/kit-shooter.json   a slow kit-class robot that scores only from the SUBWOOFER (the seeded
                                       kit-workhorse places, and no 2024 target takes a placement)
  kickoff/partners/*.json              partner sets that change only BLUE's partners (B2, B3); the seeded
                                       partners/*.json also replace RED's robots
  kickoff/study/tiny.json              two roles, one seed, one axis: checks the pipeline end to end
  kickoff/study/partners.json          reference + three candidates across five partner sets, seeds 1-3
  kickoff/study/sweeps.json            reference + three candidates, mid partners, explicit sweeps, seeds 1-3

Every role and peer plays the non-climbing cycler behavior: the native 2024 score cannot pay ONSTAGE at this
kernel, so the endgame is compared separately (scripts/run_endgame_2024.py).

Usage: python scripts/build_studies_2024.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
K = ROOT / "kickoff"
STUDY = K / "study"
CANDIDATES = ["under-stage-pivot", "turret-wing", "subwoofer-dasher"]


def write(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(data, indent=2) + "\n").encode("utf-8"))


def pin(path: Path) -> dict:
    """A {file, sha256} pin, relative to the study folder."""
    rel = Path("..") / path.relative_to(K) if path.is_relative_to(K) else path
    return {"file": rel.as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def kit_shooter() -> Path:
    doc = json.loads((ROOT / "kickoff/concepts/subwoofer-dasher.json").read_text(encoding="utf-8"))
    doc["id"], doc["name"] = "kit-shooter", "Kit-class SUBWOOFER shooter (partner cast)"
    doc["basis"] = ("Partner-cast stand-in for a kit-class 2024 robot: slow drive, slow intake, SUBWOOFER-only fixed "
                    "shooter, no climb. Not a candidate.")
    doc["drive"]["topSpeed"]["value"] = 3.6
    doc["drive"]["accel"]["value"] = 3.5
    doc["drive"]["rotation"]["value"] = 270
    doc["inputs"][0]["secondsPerPiece"]["value"] = 0.6
    doc["outputs"][0]["secondsPerPiece"]["value"] = 0.5
    doc["outputs"][0]["successFraction"]["value"] = 0.85
    doc.pop("endgame", None)
    for part in (doc["drive"]["topSpeed"], doc["drive"]["accel"], doc["drive"]["rotation"]):
        part["basis"] = "Kit drivetrain class (partner cast premise)."
    path = K / "cast/bots/kit-shooter.json"
    write(path, doc)
    return path


def partners() -> dict:
    bots = {"kit": "../cast/bots/kit-shooter.json", "mid": "../seeded-cast/bots/median-cycler.json",
            "strong": "../seeded-cast/bots/strong-cycler.json"}
    beh = "../behaviors/cycler.json"
    sets = {
        "weak": ("Two kit-class SUBWOOFER shooters, rookie drivers.", ("kit", "rookie"), ("kit", "rookie")),
        "mid": ("Two seeded median cyclers, veteran drivers (the scenario's own partners).", ("mid", "veteran"), ("mid", "veteran")),
        "strong": ("Two seeded strong cyclers, elite drivers.", ("strong", "elite"), ("strong", "elite")),
        "mixed": ("One seeded strong cycler (elite) and one kit-class shooter (rookie).", ("strong", "elite"), ("kit", "rookie")),
    }
    out = {}
    for sid, (basis, b2, b3) in sets.items():
        doc = {"schema": "agent-frc/concept-ecosystem@1", "id": f"partners-{sid}", "name": f"BLUE partners: {sid}",
               "basis": basis + " Only BLUE's partners change; RED stays three median cyclers.",
               "slots": {"B2": {"bot": bots[b2[0]], "behavior": beh, "driver": b2[1]},
                         "B3": {"bot": bots[b3[0]], "behavior": beh, "driver": b3[1]}}}
        path = K / f"partners/{sid}.json"
        write(path, doc)
        out[sid] = (path, basis)
    return out


def reference() -> Path:
    """The seeded median cycler without its mass range (a massed concept crashes the study's limit screen)."""
    doc = json.loads((K / "seeded-cast/bots/median-cycler.json").read_text(encoding="utf-8"))
    doc.pop("mass", None)
    doc["id"] = "reference-median"
    path = K / "cast/bots/reference-median.json"
    write(path, doc)
    return path


def roles(only=None) -> list[dict]:
    rows = [{"id": "reference", "basis": "Seeded median cycler: the reference a candidate must beat.",
             "concept": pin(reference()), "behavior": pin(K / "behaviors/cycler.json")}]
    for c in CANDIDATES:
        rows.append({"id": c, "basis": f"Candidate {c} (kickoff/concepts/{c}.json).",
                     "concept": pin(K / f"concepts/{c}.json"), "behavior": pin(K / "behaviors/cycler.json")})
    return [r for r in rows if only is None or r["id"] in only]


def context() -> dict:
    return {"id": "regional", "scenario": "../scenarios/regional.json", "slot": "B1",
            "basis": "Regional qualification: B1 is the candidate, BLUE partners and RED are median cyclers, native preloads and stock."}


def main() -> int:
    kit_shooter()
    psets = partners()
    base = {"schema": "agent-frc/concept-study@2", "side": "blue", "mode": "kinematic", "kernelRevision":
            "8bd82dfef428e8c203dbe37a765f139448c4a141"}

    tiny = dict(base, id="tiny-2024", seeds=[1], roles=roles(["reference", "under-stage-pivot"]), contexts=[context()],
                conceptSweeps={"defaults": False, "axes": {"under-stage-pivot": [
                    {"pointer": "/drive/topSpeed/value", "values": [4.0, 4.6]}]}})
    write(STUDY / "tiny.json", tiny)

    part = dict(base, id="partners-2024", seeds=[1, 2, 3], roles=roles(), contexts=[context()],
                conceptSweeps={"defaults": False, "axes": {}},
                referenceCandidate="reference",
                partnerSets=[{"id": sid, "basis": basis, "ecosystem": pin(path)} for sid, (path, basis) in psets.items()]
                + [{"id": "same-role", "basis": "Both BLUE partners are copies of the focal candidate.", "sameAsFocal": True}])
    write(STUDY / "partners.json", part)

    axes = {}
    for c in CANDIDATES:
        doc = json.loads((K / f"concepts/{c}.json").read_text(encoding="utf-8"))
        v = doc["drive"]["topSpeed"]["value"]
        s = doc["outputs"][0]["successFraction"]["value"]
        axes[c] = [
            {"pointer": "/drive/topSpeed/value", "values": sorted({round(v * 0.7, 2), round(v * 0.85, 2), v})},
            {"pointer": "/outputs/0/successFraction/value", "values": sorted({round(s * 0.6, 3), round(s * 0.8, 3), s})},
        ]
    sweeps = dict(base, id="sweeps-2024", seeds=[1, 2, 3], roles=roles(), contexts=[context()],
                  conceptSweeps={"defaults": False, "axes": axes})
    write(STUDY / "sweeps.json", sweeps)
    print("wrote", [p.name for p in sorted(STUDY.glob("*.json"))])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
