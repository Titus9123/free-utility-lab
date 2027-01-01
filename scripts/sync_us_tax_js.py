#!/usr/bin/env python3
"""Generate shared/scripts/us-tax.js from data/us-tax-params.json."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARAMS_PATH = ROOT / "data" / "us-tax-params.json"
OUT_PATH = ROOT / "shared" / "scripts" / "us-tax.js"

JS_TEMPLATE = """/* Generated from data/us-tax-params.json. Do not edit by hand. */
(function (root) {
  var PARAMS = __PARAMS__;

  function normalizeStatus(status) {
    var value = String(status || "single").toLowerCase();
    if (value === "married" || value === "mfj" || value === "joint") return "mfj";
    if (value === "hoh" || value === "head" || value === "headofhousehold") return "hoh";
    return "single";
  }

  function yearParams(year) {
    var key = String(year || PARAMS.defaultYear);
    if (!PARAMS.years[key]) throw new Error("Unsupported tax year: " + year);
    return PARAMS.years[key];
  }

  function brackets(year, status) {
    return yearParams(year).ordinaryBrackets[normalizeStatus(status)].map(function (row) {
      return [row[0] == null ? Infinity : row[0], row[1]];
    });
  }

  function ordinaryTax(taxable, status, year) {
    var b = brackets(year, status);
    var prev = 0, tax = 0, marg = 0;
    taxable = Math.max(0, taxable);
    for (var i = 0; i < b.length; i++) {
      var top = b[i][0], rate = b[i][1];
      if (taxable > prev) {
        tax += (Math.min(taxable, top) - prev) * rate;
        marg = Math.round(rate * 100);
        prev = top;
      } else break;
    }
    return { tax: tax, marg: taxable > 0 ? marg : 0 };
  }

  function progressiveFromRows(taxable, rows) {
    var prev = 0, tax = 0, marg = 0;
    taxable = Math.max(0, taxable);
    for (var i = 0; i < rows.length; i++) {
      var top = rows[i][0] == null ? Infinity : rows[i][0];
      var rate = rows[i][1];
      if (taxable > prev) {
        tax += (Math.min(taxable, top) - prev) * rate;
        marg = Math.round(rate * 1000) / 10;
        prev = top;
      } else break;
    }
    return { tax: tax, marg: taxable > 0 ? marg : 0 };
  }

  function stateLookup(code) {
    if (!PARAMS.stateIncomeTax || !PARAMS.stateIncomeTax.states) return null;
    return PARAMS.stateIncomeTax.states[String(code || "").toUpperCase()] || null;
  }

  function amountForStatus(map, status) {
    if (!map) return 0;
    if (map[status] != null) return Number(map[status]) || 0;
    if (status === "hoh" && map.single != null) return Number(map.single) || 0;
    return Number(map.single) || 0;
  }

  function computeStateTax(opts) {
    opts = opts || {};
    var status = normalizeStatus(opts.status);
    var gross = Math.max(0, Number(opts.gross) || 0);
    var k401 = Math.max(0, Number(opts.k401) || 0);
    var hsa = Math.max(0, Number(opts.hsa) || 0);
    var base = Math.max(0, gross - k401 - hsa);
    if (opts.stateRate != null && opts.stateRate !== "" && !isNaN(Number(opts.stateRate))) {
      return {
        stateTax: base * Math.max(0, Number(opts.stateRate)),
        mode: "manual",
        stateCode: String(opts.stateCode || "CUSTOM").toUpperCase(),
        taxable: base,
        effectiveRate: base > 0 ? (Math.max(0, Number(opts.stateRate)) * 100) : 0
      };
    }
    var code = String(opts.stateCode || "NONE").toUpperCase();
    if (!code || code === "NONE" || code === "CUSTOM") {
      return { stateTax: 0, mode: "none", stateCode: code || "NONE", taxable: 0, effectiveRate: 0 };
    }
    var st = stateLookup(code);
    if (!st || st.type === "none") {
      return { stateTax: 0, mode: "none", stateCode: code, taxable: 0, effectiveRate: 0, name: st && st.name };
    }
    var taxable = base;
    taxable = Math.max(0, taxable - amountForStatus(st.stdDed, status));
    taxable = Math.max(0, taxable - amountForStatus(st.exemption, status));
    var threshold = amountForStatus(st.threshold, status);
    if (threshold > 0) taxable = Math.max(0, taxable - threshold);
    var stateTax = 0, marg = 0;
    if (st.type === "flat") {
      stateTax = taxable * Math.max(0, Number(st.rate) || 0);
      marg = Math.round((Number(st.rate) || 0) * 1000) / 10;
    } else if (st.type === "progressive") {
      var rows = (st.brackets && (st.brackets[status] || st.brackets.single)) || [];
      var calc = progressiveFromRows(taxable, rows);
      stateTax = calc.tax;
      marg = calc.marg;
    }
    return {
      stateTax: stateTax,
      mode: st.type,
      stateCode: code,
      name: st.name,
      taxable: taxable,
      marginal: marg,
      effectiveRate: base > 0 ? (stateTax / base) * 100 : 0
    };
  }

  function paycheck(opts) {
    opts = opts || {};
    var year = opts.year || PARAMS.defaultYear;
    var p = yearParams(year);
    var status = normalizeStatus(opts.status);
    var gross = Math.max(0, Number(opts.gross) || 0);
    var k401 = Math.min(p.employee401kLimit, gross * Math.max(0, Number(opts.k401Pct) || 0));
    var hsa = Math.max(0, Number(opts.hsa) || 0);
    var std = p.standardDeduction[status];
    var fedTaxable = Math.max(0, gross - k401 - hsa - std);
    var fed = ordinaryTax(fedTaxable, status, year);
    var ficaWages = Math.max(0, gross - hsa);
    var ss = Math.min(ficaWages, p.socialSecurityWageBase) * PARAMS.fica.employeeSocialSecurityRate;
    var medThresh = PARAMS.fica.additionalMedicareThreshold[status];
    var medicare = ficaWages * PARAMS.fica.employeeMedicareRate + Math.max(0, ficaWages - medThresh) * PARAMS.fica.additionalMedicareRate;
    var state = computeStateTax({
      gross: gross, k401: k401, hsa: hsa, status: status,
      stateCode: opts.stateCode, stateRate: opts.stateRate
    });
    var stateTax = state.stateTax;
    var totalTax = fed.tax + ss + medicare + stateTax;
    var net = Math.max(0, gross - k401 - hsa - totalTax - Math.max(0, Number(opts.postTax) || 0));
    return {
      year: Number(year), status: status, gross: gross, k401: k401, hsa: hsa, stdDed: std,
      fedTaxable: fedTaxable, fedTax: fed.tax, marginal: fed.marg, ss: ss, medicare: medicare,
      stateTax: stateTax, state: state, totalTax: totalTax, netAnnual: net, ssCap: p.socialSecurityWageBase,
      k401Limit: p.employee401kLimit, hsaSelfOnly: p.hsaSelfOnly, hsaFamily: p.hsaFamily
    };
  }

  function selfEmployment(opts) {
    opts = opts || {};
    var year = opts.year || PARAMS.defaultYear;
    var p = yearParams(year);
    var status = normalizeStatus(opts.status);
    var net = Math.max(0, (Number(opts.gross) || 0) - (Number(opts.expenses) || 0));
    var seBase = net * PARAMS.fica.seNetEarningsFactor;
    var ss = Math.min(seBase, p.socialSecurityWageBase) * PARAMS.fica.selfEmploymentSocialSecurityRate;
    var medThresh = PARAMS.fica.additionalMedicareThreshold[status];
    var medicare = seBase * PARAMS.fica.selfEmploymentMedicareRate + Math.max(0, seBase - medThresh) * PARAMS.fica.additionalMedicareRate;
    var seTax = net >= PARAMS.fica.seMinimumNet ? (ss + medicare) : 0;
    var agi = Math.max(0, net - seTax * 0.5);
    var std = p.standardDeduction[status];
    var afterStd = Math.max(0, agi - std);
    var qbi = opts.applyQbi ? Math.min(net * 0.20, afterStd * 0.20) : 0;
    var fed = ordinaryTax(Math.max(0, afterStd - qbi), status, year);
    var stateTax = Math.max(0, agi - std * 0.5) * Math.max(0, Number(opts.stateRate) || 0);
    var total = seTax + fed.tax + stateTax;
    return {
      year: Number(year), status: status, net: net, seTax: seTax, agi: agi, stdDed: std, qbi: qbi,
      fedTax: fed.tax, marginal: fed.marg, stateTax: stateTax, totalTax: total,
      takeHome: Math.max(0, net - total), ssCap: p.socialSecurityWageBase
    };
  }

  function capitalGains(opts) {
    opts = opts || {};
    var year = opts.year || PARAMS.defaultYear;
    var p = yearParams(year);
    var status = normalizeStatus(opts.status);
    var income = Math.max(0, Number(opts.income) || 0);
    var gain = Math.max(0, Number(opts.gain) || 0);
    var fed;
    if (opts.longTerm !== false) {
      var bands = p.ltcg[status];
      var start = income, end = income + gain, tax = 0;
      function band(a, c, rate) {
        var lo = Math.max(start, a), hi = Math.min(end, c);
        if (hi > lo) tax += (hi - lo) * rate;
      }
      band(0, bands.zeroMax, 0);
      band(bands.zeroMax, bands.fifteenMax, 0.15);
      band(bands.fifteenMax, Infinity, 0.20);
      fed = tax;
    } else {
      fed = Math.max(0, ordinaryTax(income + gain, status, year).tax - ordinaryTax(income, status, year).tax);
    }
    var magi = income + gain;
    var niit = Math.max(0, Math.min(gain, magi - PARAMS.fica.niitThreshold[status])) * PARAMS.fica.niitRate;
    var state = gain * Math.max(0, Number(opts.stateRate) || 0);
    var total = fed + niit + state;
    return { year: Number(year), fedTax: fed, niit: niit, stateTax: state, totalTax: total, afterTax: gain - total };
  }

  root.FULTax = {
    params: PARAMS,
    defaultYear: PARAMS.defaultYear,
    yearParams: yearParams,
    ordinaryTax: ordinaryTax,
    computeStateTax: computeStateTax,
    stateLookup: stateLookup,
    paycheck: paycheck,
    selfEmployment: selfEmployment,
    capitalGains: capitalGains
  };
})(typeof window !== "undefined" ? window : globalThis);
"""


def render_js() -> str:
    params = json.loads(PARAMS_PATH.read_text(encoding="utf-8"))
    return JS_TEMPLATE.replace("__PARAMS__", json.dumps(params, indent=2))


def main() -> int:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(render_js(), encoding="utf-8")
    print(f"Wrote {OUT_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
