"""Build all 2024 CRESCENDO concept studies with live SHA-256 hashes and pinned kernel revision.

Run from the repository root with Python >= 3.14:

    python scripts/build_studies_2024.py

Writes LF-only JSON study specs under ``kickoff/study/``:
  - solo-scoring.json
  - speaker-vs-amp-coop.json
  - stage-climb-ensemble.json
  - human-source-routes.json
  - ranking.json
  - partners.json
  - sweeps.json
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KICKOFF = ROOT / "kickoff"
STUDY_DIR = KICKOFF / "study"

KERNEL = "2418630d644f0159671d6830879f1d8c727abe6e"
SCHEMA = "agent-frc/concept-study@2"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pin(rel_from_study: str) -> dict[str, str]:
    target = (STUDY_DIR / rel_from_study).resolve()
    if not target.is_file():
        raise FileNotFoundError(f"Missing study asset: {target}")
    return {"file": rel_from_study, "sha256": sha256_file(target)}


def role_entry(
    role_id: str,
    concept_rel: str,
    behavior_rel: str,
    basis: str,
) -> dict:
    return {
        "id": role_id,
        "basis": basis,
        "concept": pin(concept_rel),
        "behavior": pin(behavior_rel),
    }


def core_roles() -> list[dict]:
    return [
        role_entry(
            "reference",
            "../bots/median-cycler.json",
            "../behaviors/project-cycler-climb.json",
            "Seeded median cycler with chain climb: baseline the candidate concepts must beat.",
        ),
        role_entry(
            "under-stage-pivot",
            "../concepts/under-stage-pivot.json",
            "../behaviors/project-cycler-climb.json",
            "Low-profile (0.60 m) pivoting-arm shooter; routes under the 0.711 m STAGE and climbs a chain.",
        ),
        role_entry(
            "low-turret",
            "../concepts/low-turret.json",
            "../behaviors/project-cycler-climb.json",
            "Turreted, hooded shooter packaged to 0.60 m under the STAGE with fire-on-the-move and chain climb.",
        ),
        role_entry(
            "turret-wing",
            "../concepts/turret-wing.json",
            "../behaviors/project-cycler.json",
            "Tall (0.84 m) turret shooter firing while moving from the WING; routes around STAGE and does not climb.",
        ),
        role_entry(
            "subwoofer-dasher",
            "../concepts/subwoofer-dasher.json",
            "../behaviors/project-cycler-climb.json",
            "Light, fast (5.0 m/s) fixed-angle (64 deg) close-range shooter under the STAGE with chain climb.",
        ),
    ]


def partner_sets() -> list[dict]:
    return [
        {
            "id": "weak",
            "basis": "Two seeded kit workhorses (3.6 m/s, no turret, no climber), rookie drivers.",
            "ecosystem": pin("../partners/project-weak.json"),
        },
        {
            "id": "mid",
            "basis": "Two seeded median cyclers that climb, veteran drivers.",
            "ecosystem": pin("../partners/project-mid.json"),
        },
        {
            "id": "strong",
            "basis": "Two seeded strong cyclers that climb, elite drivers.",
            "ecosystem": pin("../partners/project-strong.json"),
        },
        {
            "id": "mixed",
            "basis": "One seeded strong cycler (elite) and one kit workhorse (rookie).",
            "ecosystem": pin("../partners/project-mixed.json"),
        },
        {
            "id": "same-role",
            "basis": "Both BLUE partners are copies of the focal candidate.",
            "sameAsFocal": True,
        },
    ]


def write_study(filename: str, doc: dict) -> None:
    STUDY_DIR.mkdir(parents=True, exist_ok=True)
    (STUDY_DIR / filename).write_bytes((json.dumps(doc, indent=2) + "\n").encode("utf-8"))


def main() -> int:
    roles = core_roles()
    regional_ctx = [
        {
            "id": "regional",
            "scenario": "../scenarios/regional.json",
            "slot": "B1",
            "basis": "Regional qualification: B1 is the focal candidate; partners and opponents are climbing median cyclers.",
        }
    ]

    # 1. Solo 3D Foundation Study
    write_study(
        "solo-scoring.json",
        {
            "schema": SCHEMA,
            "side": "blue",
            "mode": "physics3d",
            "kernelRevision": KERNEL,
            "id": "solo-scoring-2024",
            "seeds": [1, 2, 3],
            "roles": roles,
            "contexts": [
                {
                    "id": "solo",
                    "scenario": "../scenarios/solo-scenario.json",
                    "slot": "B1",
                    "basis": "Solo B1 capability evaluation on the full native 2024 CRESCENDO field.",
                }
            ],
            "conceptSweeps": {"defaults": False, "axes": {}},
            "referenceCandidate": "reference",
        },
    )

    # 2. Opportunity Study 1: Speaker vs Amp vs Coopertition & Amplify timing
    write_study(
        "speaker-vs-amp-coop.json",
        {
            "schema": SCHEMA,
            "side": "blue",
            "mode": "physics3d",
            "kernelRevision": KERNEL,
            "id": "speaker-vs-amp-coop-2024",
            "seeds": [1, 2, 3],
            "roles": roles,
            "contexts": [
                {
                    "id": "speaker-only-solo",
                    "scenario": "../scenarios/scenario-speaker-only-solo.json",
                    "slot": "B1",
                    "basis": "Solo SPEAKER-only cycling without AMP banking or Amplification.",
                },
                {
                    "id": "speaker-only-alliance",
                    "scenario": "../scenarios/scenario-speaker-only-alliance.json",
                    "slot": "B1",
                    "basis": "3v3 pure SPEAKER cycling without AMP or Coopertition.",
                },
                {
                    "id": "amp-coop-alliance",
                    "scenario": "../scenarios/scenario-amp-coop-alliance.json",
                    "slot": "B1",
                    "basis": "3v3 full SPEAKER + AMP banking + Coopertition + Amplification.",
                },
            ],
            "conceptSweeps": {"defaults": False, "axes": {}},
            "referenceCandidate": "reference",
        },
    )

    # 3. Opportunity Study 2: Stage underpass vs perimeter, Chain climbs + Trap, Ensemble RP
    stage_roles = [
        role_entry(
            "stage-trap-climber",
            "../concepts/stage-trap-climber.json",
            "../behaviors/trap-and-climb.json",
            "Under-STAGE Trap placer + Chain climber targeting Trap + ONSTAGE toward ENSEMBLE RP.",
        ),
        *roles[1:],
    ]
    write_study(
        "stage-climb-ensemble.json",
        {
            "schema": SCHEMA,
            "side": "blue",
            "mode": "physics3d",
            "kernelRevision": KERNEL,
            "id": "stage-climb-ensemble-2024",
            "seeds": [1, 2, 3],
            "roles": stage_roles,
            "contexts": [
                {
                    "id": "stage-solo",
                    "scenario": "../scenarios/scenario-stage-solo.json",
                    "slot": "B1",
                    "basis": "Solo under-STAGE clearance, Chain climb, and Trap opportunity check.",
                },
                {
                    "id": "stage-ensemble",
                    "scenario": "../scenarios/scenario-stage-ensemble.json",
                    "slot": "B1",
                    "basis": "3v3 alliance STAGE climb + Trap toward the ENSEMBLE RP (>= 2 ONSTAGE and >= 10 STAGE pts).",
                },
            ],
            "conceptSweeps": {"defaults": False, "axes": {}},
            "referenceCandidate": "under-stage-pivot",
        },
    )

    # 4. Opportunity Study 3: Human Source delivery routes (Chute vs Floor/Over-Wall)
    source_roles = [r for r in roles if r["id"] in ("reference", "under-stage-pivot", "low-turret", "turret-wing")]
    write_study(
        "human-source-routes.json",
        {
            "schema": SCHEMA,
            "side": "blue",
            "mode": "physics3d",
            "kernelRevision": KERNEL,
            "id": "human-source-routes-2024",
            "seeds": [1, 2, 3],
            "roles": source_roles,
            "contexts": [
                {
                    "id": "source-chute",
                    "scenario": "../scenarios/scenario-source-chute.json",
                    "slot": "B1",
                    "basis": "Native SOURCE chute human-assisted Note feeds with BLUE-only inward-facing human QC.",
                },
                {
                    "id": "source-overwall",
                    "scenario": "../scenarios/scenario-source-overwall.json",
                    "slot": "B1",
                    "basis": "Over-wall human Note drop near the SOURCE zone.",
                },
            ],
            "conceptSweeps": {"defaults": False, "axes": {}},
            "referenceCandidate": "reference",
        },
    )

    # 5. Primary Multi-Seed Ranking (3D MuJoCo)
    write_study(
        "ranking.json",
        {
            "schema": SCHEMA,
            "side": "blue",
            "mode": "physics3d",
            "kernelRevision": KERNEL,
            "id": "ranking-2024",
            "seeds": [1, 2, 3, 4],
            "roles": roles,
            "contexts": regional_ctx,
            "conceptSweeps": {"defaults": False, "axes": {}},
            "referenceCandidate": "reference",
        },
    )

    # 6. Partner Ecosystem Study (multi-seed across 5 partner contexts)
    write_study(
        "partners.json",
        {
            "schema": SCHEMA,
            "side": "blue",
            "mode": "kinematic",
            "kernelRevision": KERNEL,
            "id": "partners-2024",
            "seeds": [1, 2],
            "roles": roles,
            "contexts": regional_ctx,
            "conceptSweeps": {"defaults": False, "axes": {}},
            "referenceCandidate": "reference",
            "partnerSets": partner_sets(),
        },
    )

    # 7. Concept Parameter Sweeps
    write_study(
        "sweeps.json",
        {
            "schema": SCHEMA,
            "side": "blue",
            "mode": "kinematic",
            "kernelRevision": KERNEL,
            "id": "sweeps-2024",
            "seeds": [1, 2],
            "roles": roles,
            "contexts": regional_ctx,
            "conceptSweeps": {
                "defaults": False,
                "axes": {
                    "under-stage-pivot": [
                        {"pointer": "/drive/topSpeed/value", "values": [3.22, 3.91, 4.6]},
                        {"pointer": "/outputs/0/successFraction/value", "values": [0.552, 0.736, 0.92]},
                        {"pointer": "/endgame/climbTime/value", "values": [2.0, 4.0, 8.0]},
                    ],
                    "turret-wing": [
                        {"pointer": "/drive/topSpeed/value", "values": [3.05, 3.7, 4.38]},
                        {"pointer": "/outputs/0/successFraction/value", "values": [0.65, 0.8, 0.95]},
                        {"pointer": "/outputs/0/ranged/firesWhileMoving/successFraction/value", "values": [0.6, 0.74, 0.88]},
                    ],
                    "subwoofer-dasher": [
                        {"pointer": "/drive/topSpeed/value", "values": [3.5, 4.25, 5.0]},
                        {"pointer": "/outputs/0/successFraction/value", "values": [0.582, 0.776, 0.97]},
                        {"pointer": "/endgame/climbTime/value", "values": [2.0, 4.0, 8.0]},
                    ],
                    "low-turret": [
                        {"pointer": "/drive/topSpeed/value", "values": [3.08, 3.74, 4.4]},
                        {"pointer": "/outputs/0/successFraction/value", "values": [0.54, 0.72, 0.9]},
                        {"pointer": "/outputs/0/ranged/firesWhileMoving/successFraction/value", "values": [0.6, 0.8, 0.92]},
                        {"pointer": "/endgame/climbTime/value", "values": [2.0, 4.0, 8.0]},
                    ],
                },
            },
            "referenceCandidate": "reference",
        },
    )

    print("wrote", sorted(p.name for p in STUDY_DIR.glob("*.json")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
