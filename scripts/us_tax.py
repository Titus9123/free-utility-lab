#!/usr/bin/env python3
"""Shared US federal and FICA tax helpers for Free Utility Lab.

Parameters live in data/us-tax-params.json. Do not hard-code yearly IRS/SSA
figures in calculator pages or generators.
"""

from __future__ import annotations

import json
import math
from functools import lru_cache
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PARAMS_PATH = ROOT / "data" / "us-tax-params.json"


@lru_cache(maxsize=1)
def load_params() -> dict[str, Any]:
    return json.loads(PARAMS_PATH.read_text(encoding="utf-8"))


def default_year() -> int:
    return int(load_params()["defaultYear"])


def year_params(year: int | str) -> dict[str, Any]:
    years = load_params()["years"]
    key = str(year)
    if key not in years:
        raise KeyError(f"Unsupported tax year: {year}")
    return years[key]


def normalize_status(status: str) -> str:
    value = (status or "single").strip().lower()
    if value in {"married", "mfj", "joint"}:
        return "mfj"
    if value in {"hoh", "head", "headofhousehold"}:
        return "hoh"
    return "single"


def _brackets(year: int | str, status: str) -> list[tuple[float, float]]:
    raw = year_params(year)["ordinaryBrackets"][normalize_status(status)]
    out: list[tuple[float, float]] = []
    for top, rate in raw:
        out.append((math.inf if top is None else float(top), float(rate)))
    return out


def calc_progressive(taxable: float, brackets: list[tuple[float, float]]) -> tuple[float, int]:
    prev = 0.0
    tax = 0.0
    marg = 0
    remaining_base = max(0.0, taxable)
    for top, rate in brackets:
        if remaining_base > prev:
            slice_amt = min(remaining_base, top) - prev
            tax += slice_amt * rate
            marg = int(round(rate * 100))
            prev = top
        else:
            break
    return tax, (marg if remaining_base > 0 else 0)


def ordinary_tax(taxable: float, status: str, year: int | str) -> tuple[float, int]:
    return calc_progressive(max(0.0, taxable), _brackets(year, status))


def calc_paycheck(
    gross: float,
    status: str = "single",
    year: int | str | None = None,
    k401_pct: float = 0.0,
    hsa: float = 0.0,
    state_rate: float = 0.0,
    post_tax: float = 0.0,
) -> dict[str, float | int]:
    year = default_year() if year is None else year
    params = year_params(year)
    fica = load_params()["fica"]
    status_key = normalize_status(status)
    gross = max(0.0, float(gross))
    k401 = min(float(params["employee401kLimit"]), gross * max(0.0, k401_pct))
    hsa = max(0.0, float(hsa))
    std = float(params["standardDeduction"][status_key])
    fed_taxable = max(0.0, gross - k401 - hsa - std)
    fed_tax, marginal = ordinary_tax(fed_taxable, status_key, year)
    fica_wages = max(0.0, gross - hsa)
    ss_cap = float(params["socialSecurityWageBase"])
    ss = min(fica_wages, ss_cap) * float(fica["employeeSocialSecurityRate"])
    med_thresh = float(fica["additionalMedicareThreshold"][status_key])
    medicare = fica_wages * float(fica["employeeMedicareRate"]) + max(0.0, fica_wages - med_thresh) * float(
        fica["additionalMedicareRate"]
    )
    state_tax = max(0.0, gross - k401 - hsa) * max(0.0, state_rate)
    total_tax = fed_tax + ss + medicare + state_tax
    net = max(0.0, gross - k401 - hsa - total_tax - max(0.0, post_tax))
    return {
        "gross": gross,
        "k401": k401,
        "hsa": hsa,
        "std_ded": std,
        "fed_taxable": fed_taxable,
        "fed_tax": fed_tax,
        "marginal": marginal,
        "ss": ss,
        "medicare": medicare,
        "fica": ss + medicare,
        "state_tax": state_tax,
        "total_tax": total_tax,
        "net_annual": net,
        "ss_cap": ss_cap,
        "year": int(year),
    }


def calc_self_employment(
    gross: float,
    expenses: float,
    status: str = "single",
    year: int | str | None = None,
    state_rate: float = 0.0,
    apply_qbi: bool = True,
) -> dict[str, float | int]:
    year = default_year() if year is None else year
    params = year_params(year)
    fica = load_params()["fica"]
    status_key = normalize_status(status)
    net = max(0.0, float(gross) - float(expenses))
    se_base = net * float(fica["seNetEarningsFactor"])
    ss_cap = float(params["socialSecurityWageBase"])
    ss = min(se_base, ss_cap) * float(fica["selfEmploymentSocialSecurityRate"])
    med_thresh = float(fica["additionalMedicareThreshold"][status_key])
    medicare = se_base * float(fica["selfEmploymentMedicareRate"]) + max(0.0, se_base - med_thresh) * float(
        fica["additionalMedicareRate"]
    )
    se_tax = (ss + medicare) if net >= float(fica["seMinimumNet"]) else 0.0
    agi = max(0.0, net - se_tax * 0.5)
    std = float(params["standardDeduction"][status_key])
    after_std = max(0.0, agi - std)
    qbi = min(net * 0.20, after_std * 0.20) if apply_qbi else 0.0
    fed_tax, marginal = ordinary_tax(max(0.0, after_std - qbi), status_key, year)
    state_tax = max(0.0, agi - std * 0.5) * max(0.0, state_rate)
    total = se_tax + fed_tax + state_tax
    return {
        "net": net,
        "se_base": se_base,
        "se_tax": se_tax,
        "agi": agi,
        "std_ded": std,
        "qbi": qbi,
        "fed_tax": fed_tax,
        "marginal": marginal,
        "state_tax": state_tax,
        "total_tax": total,
        "take_home": max(0.0, net - total),
        "ss_cap": ss_cap,
        "year": int(year),
    }


def calc_capital_gains(
    taxable_income: float,
    gain: float,
    status: str = "single",
    year: int | str | None = None,
    long_term: bool = True,
    state_rate: float = 0.0,
) -> dict[str, float | int]:
    year = default_year() if year is None else year
    params = year_params(year)
    fica = load_params()["fica"]
    status_key = normalize_status(status)
    income = max(0.0, float(taxable_income))
    gain = max(0.0, float(gain))
    if long_term:
        bands = params["ltcg"][status_key]
        start = income
        end = income + gain
        tax = 0.0

        def band(a: float, c: float, rate: float) -> None:
            nonlocal tax
            lo = max(start, a)
            hi = min(end, c)
            if hi > lo:
                tax += (hi - lo) * rate

        band(0.0, float(bands["zeroMax"]), 0.0)
        band(float(bands["zeroMax"]), float(bands["fifteenMax"]), 0.15)
        band(float(bands["fifteenMax"]), math.inf, 0.20)
        fed = tax
    else:
        fed = max(0.0, ordinary_tax(income + gain, status_key, year)[0] - ordinary_tax(income, status_key, year)[0])
    magi = income + gain
    niit_thresh = float(fica["niitThreshold"][status_key])
    niit = max(0.0, min(gain, magi - niit_thresh)) * float(fica["niitRate"])
    state = gain * max(0.0, state_rate)
    total = fed + niit + state
    return {
        "fed_tax": fed,
        "niit": niit,
        "state_tax": state,
        "total_tax": total,
        "after_tax": gain - total,
        "year": int(year),
    }
