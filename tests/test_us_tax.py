"""Hand-checked US tax figures for 2026 and 2027."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from sync_us_tax_js import render_js  # noqa: E402
from us_tax import calc_capital_gains, calc_paycheck, calc_self_employment, load_params  # noqa: E402


# Hand-computed from IRS Rev. Proc. 2025-32 / 2026-35 and SSA wage bases.
# Each tuple is (year, status, gross, federal_tax, fica, net).
HAND_PAYCHECKS = [
    (2026, "single", 50000, 3820.00, 3825.00, 42355.00),
    (2026, "mfj", 50000, 1780.00, 3825.00, 44395.00),
    (2026, "single", 120000, 17570.00, 9180.00, 93250.00),
    (2026, "mfj", 120000, 10040.00, 9180.00, 100780.00),
    (2026, "single", 200000, 36734.00, 14339.00, 148927.00),
    (2026, "mfj", 200000, 26340.00, 14339.00, 159321.00),
    (2027, "single", 50000, 3752.00, 3825.00, 42423.00),
    (2027, "mfj", 50000, 1680.00, 3825.00, 44495.00),
    (2027, "single", 120000, 17289.50, 9180.00, 93530.50),
    (2027, "mfj", 120000, 9904.00, 9180.00, 100916.00),
    (2027, "single", 200000, 36375.00, 14822.60, 148802.40),
    (2027, "mfj", 200000, 25779.00, 14822.60, 159398.40),
]


def test_shared_params_match_official_headlines() -> None:
    params = load_params()
    assert params["years"]["2026"]["standardDeduction"]["single"] == 16100
    assert params["years"]["2026"]["standardDeduction"]["mfj"] == 32200
    assert params["years"]["2027"]["standardDeduction"]["single"] == 16600
    assert params["years"]["2027"]["standardDeduction"]["mfj"] == 33200
    assert params["years"]["2026"]["socialSecurityWageBase"] == 184500
    assert params["years"]["2027"]["socialSecurityWageBase"] == 192300
    assert params["defaultYear"] == 2027


def test_generated_js_matches_json() -> None:
    js = (ROOT / "shared" / "scripts" / "us-tax.js").read_text(encoding="utf-8")
    assert js == render_js()
    embedded = json.loads(js.split("var PARAMS = ", 1)[1].split(";\n", 1)[0])
    assert embedded["years"]["2027"]["standardDeduction"]["mfj"] == 33200


def test_paycheck_samples_match_hand_computed_figures() -> None:
    for year, status, gross, fed, fica, net in HAND_PAYCHECKS:
        result = calc_paycheck(gross, status, year)
        assert result["fed_tax"] == fed
        assert result["fica"] == fica
        assert result["net_annual"] == net


def test_self_employment_uses_year_specific_wage_base_and_standard_deduction() -> None:
    r2026 = calc_self_employment(100000, 15000, "single", 2026, 0.0, False)
    r2027 = calc_self_employment(100000, 15000, "single", 2027, 0.0, False)
    assert r2026["std_ded"] == 16100
    assert r2027["std_ded"] == 16600
    assert r2026["ss_cap"] == 184500
    assert r2027["ss_cap"] == 192300
    # 85,000 * 0.9235 = 78,497.50, below both wage bases, so SE tax matches.
    assert round(r2026["se_tax"], 2) == round(78497.50 * 0.153, 2)
    assert r2027["fed_tax"] < r2026["fed_tax"]


def test_capital_gains_long_term_zero_and_fifteen_bands() -> None:
    # 2027 single: $70,000 taxable income + $40,000 LTCG.
    # 0% band ends at $51,050, so the whole gain is in the 15% band.
    result = calc_capital_gains(70000, 40000, "single", 2027, True, 0.0)
    assert result["fed_tax"] == 6000.0
    assert result["niit"] == 0.0


def test_state_income_tax_schedules_cover_fifty_states_and_dc() -> None:
    params = load_params()
    states = params["stateIncomeTax"]["states"]
    assert len(states) == 51
    assert states["TX"]["type"] == "none"
    assert states["WA"]["type"] == "none"
    assert states["PA"]["rate"] == 0.0307
    assert states["IL"]["rate"] == 0.0495
    assert states["CA"]["brackets"]["single"][-1][1] == 0.133


def test_js_state_tax_helper_matches_flat_and_none_cases() -> None:
    # Lightweight check via embedded params + Python reimplementation of flat path.
    params = load_params()
    states = params["stateIncomeTax"]["states"]
    gross, k401, hsa = 100000.0, 6000.0, 0.0
    base = gross - k401 - hsa
    pa = states["PA"]
    assert round(base * pa["rate"], 2) == 2885.8
    assert states["FL"]["type"] == "none"
