"""Run the installed plugin's proposal_check.py against the pinned kernel, which has no game_model.terms module.

Agent FRC 0.174.0's proposal_check.py imports CreditLead from game_model.terms. The kernel it pins (bb374cc) exports
CreditLead from game_model itself, so every proposal:check run stops with ModuleNotFoundError. This shim registers
game_model as game_model.terms and runs the plugin script unchanged. Remove it when the plugin's import is fixed.

Usage: <prepared python> scripts/proposal_check_compat.py <plugin>/scripts/proposal_check.py --season 2024 --proposal FILE --text
"""

from __future__ import annotations

import runpy
import sys

import game_model

sys.modules.setdefault("game_model.terms", game_model)
script = sys.argv.pop(1)
sys.path.insert(0, str(__import__("pathlib").Path(script).parent))
runpy.run_path(script, run_name="__main__")
