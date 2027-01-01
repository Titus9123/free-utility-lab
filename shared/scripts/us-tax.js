/* Generated from data/us-tax-params.json. Do not edit by hand. */
(function (root) {
  var PARAMS = {
  "defaultYear": 2027,
  "availableYears": [
    2027,
    2026
  ],
  "sources": {
    "irs2026News": "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill",
    "irs2026RevProc": "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf",
    "irs2027News": "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2027-taxpayers-continue-to-benefit-from-the-working-families-tax-cuts",
    "irs2027RevProc": "https://www.irs.gov/pub/irs-drop/rp-26-35.pdf",
    "irs401k2026": "https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500",
    "irs401k2027": "https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500",
    "irsHsa2026": "https://www.irs.gov/pub/irs-drop/rp-25-19.pdf",
    "irsHsa2027": "https://www.irs.gov/pub/irs-drop/rp-26-24.pdf",
    "ssaWageBase": "https://www.ssa.gov/oact/cola/cbb.html",
    "ssa2027FactSheet": "https://www.ssa.gov/cola/factsheets/2027.html",
    "irsAdditionalMedicare": "https://www.irs.gov/taxtopics/tc560",
    "irsNiit": "https://www.irs.gov/individuals/net-investment-income-tax"
  },
  "notes": "Federal ordinary brackets, standard deductions, LTCG thresholds, and QBI thresholds come from IRS Rev. Proc. 2025-32 (tax year 2026) and Rev. Proc. 2026-35 (tax year 2027). Social Security wage bases come from SSA. Additional Medicare Tax and NIIT thresholds are statutory and are not inflation-adjusted. 401(k) elective deferral limits come from IRS news releases. HSA limits come from IRS Rev. Proc. 2025-19 and Rev. Proc. 2026-24. State figures on salary guides remain simplified planning estimates.",
  "fica": {
    "employeeSocialSecurityRate": 0.062,
    "employeeMedicareRate": 0.0145,
    "selfEmploymentSocialSecurityRate": 0.124,
    "selfEmploymentMedicareRate": 0.029,
    "additionalMedicareRate": 0.009,
    "additionalMedicareThreshold": {
      "single": 200000,
      "mfj": 250000,
      "hoh": 200000,
      "married": 250000
    },
    "niitRate": 0.038,
    "niitThreshold": {
      "single": 200000,
      "mfj": 250000,
      "hoh": 200000,
      "married": 250000
    },
    "seNetEarningsFactor": 0.9235,
    "seMinimumNet": 400
  },
  "years": {
    "2026": {
      "standardDeduction": {
        "single": 16100,
        "mfj": 32200,
        "hoh": 24150,
        "married": 32200
      },
      "ordinaryBrackets": {
        "single": [
          [
            12400,
            0.1
          ],
          [
            50400,
            0.12
          ],
          [
            105700,
            0.22
          ],
          [
            201775,
            0.24
          ],
          [
            256225,
            0.32
          ],
          [
            640600,
            0.35
          ],
          [
            null,
            0.37
          ]
        ],
        "mfj": [
          [
            24800,
            0.1
          ],
          [
            100800,
            0.12
          ],
          [
            211400,
            0.22
          ],
          [
            403550,
            0.24
          ],
          [
            512450,
            0.32
          ],
          [
            768700,
            0.35
          ],
          [
            null,
            0.37
          ]
        ],
        "married": [
          [
            24800,
            0.1
          ],
          [
            100800,
            0.12
          ],
          [
            211400,
            0.22
          ],
          [
            403550,
            0.24
          ],
          [
            512450,
            0.32
          ],
          [
            768700,
            0.35
          ],
          [
            null,
            0.37
          ]
        ],
        "hoh": [
          [
            17700,
            0.1
          ],
          [
            67450,
            0.12
          ],
          [
            105700,
            0.22
          ],
          [
            201750,
            0.24
          ],
          [
            256200,
            0.32
          ],
          [
            640600,
            0.35
          ],
          [
            null,
            0.37
          ]
        ]
      },
      "ltcg": {
        "single": {
          "zeroMax": 49450,
          "fifteenMax": 545500
        },
        "mfj": {
          "zeroMax": 98900,
          "fifteenMax": 613700
        },
        "married": {
          "zeroMax": 98900,
          "fifteenMax": 613700
        },
        "hoh": {
          "zeroMax": 66200,
          "fifteenMax": 579600
        }
      },
      "qbiThreshold": {
        "single": 201750,
        "mfj": 403500,
        "married": 403500,
        "hoh": 201750
      },
      "socialSecurityWageBase": 184500,
      "employee401kLimit": 24500,
      "hsaSelfOnly": 4400,
      "hsaFamily": 8750
    },
    "2027": {
      "standardDeduction": {
        "single": 16600,
        "mfj": 33200,
        "hoh": 24925,
        "married": 33200
      },
      "ordinaryBrackets": {
        "single": [
          [
            12800,
            0.1
          ],
          [
            52025,
            0.12
          ],
          [
            109125,
            0.22
          ],
          [
            208325,
            0.24
          ],
          [
            264550,
            0.32
          ],
          [
            661375,
            0.35
          ],
          [
            null,
            0.37
          ]
        ],
        "mfj": [
          [
            25600,
            0.1
          ],
          [
            104050,
            0.12
          ],
          [
            218250,
            0.22
          ],
          [
            416650,
            0.24
          ],
          [
            529100,
            0.32
          ],
          [
            793650,
            0.35
          ],
          [
            null,
            0.37
          ]
        ],
        "married": [
          [
            25600,
            0.1
          ],
          [
            104050,
            0.12
          ],
          [
            218250,
            0.22
          ],
          [
            416650,
            0.24
          ],
          [
            529100,
            0.32
          ],
          [
            793650,
            0.35
          ],
          [
            null,
            0.37
          ]
        ],
        "hoh": [
          [
            18250,
            0.1
          ],
          [
            69650,
            0.12
          ],
          [
            109100,
            0.22
          ],
          [
            208300,
            0.24
          ],
          [
            264550,
            0.32
          ],
          [
            661350,
            0.35
          ],
          [
            null,
            0.37
          ]
        ]
      },
      "ltcg": {
        "single": {
          "zeroMax": 51050,
          "fifteenMax": 563200
        },
        "mfj": {
          "zeroMax": 102100,
          "fifteenMax": 633600
        },
        "married": {
          "zeroMax": 102100,
          "fifteenMax": 633600
        },
        "hoh": {
          "zeroMax": 68350,
          "fifteenMax": 598400
        }
      },
      "qbiThreshold": {
        "single": 208300,
        "mfj": 416600,
        "married": 416600,
        "hoh": 208300
      },
      "socialSecurityWageBase": 192300,
      "employee401kLimit": 25500,
      "hsaSelfOnly": 4500,
      "hsaFamily": 9000
    }
  }
};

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
    var stateTax = Math.max(0, gross - k401 - hsa) * Math.max(0, Number(opts.stateRate) || 0);
    var totalTax = fed.tax + ss + medicare + stateTax;
    var net = Math.max(0, gross - k401 - hsa - totalTax - Math.max(0, Number(opts.postTax) || 0));
    return {
      year: Number(year), status: status, gross: gross, k401: k401, hsa: hsa, stdDed: std,
      fedTaxable: fedTaxable, fedTax: fed.tax, marginal: fed.marg, ss: ss, medicare: medicare,
      stateTax: stateTax, totalTax: totalTax, netAnnual: net, ssCap: p.socialSecurityWageBase,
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
    paycheck: paycheck,
    selfEmployment: selfEmployment,
    capitalGains: capitalGains
  };
})(typeof window !== "undefined" ? window : globalThis);
