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
  },
  "stateIncomeTax": {
    "taxYear": 2026,
    "source": "https://taxfoundation.org/data/all/state/state-income-tax-rates-2026",
    "notes": "Published 2026 state individual income tax schedules from Tax Foundation (as of Jan 1, 2026). Used for paycheck planning estimates only. Local income taxes, credits, phaseouts, and benefit-recapture rules are excluded. Washington is treated as no wage income tax. Keep the manual % override for local taxes or custom planning rates.",
    "states": {
      "AL": {
        "name": "Alabama",
        "type": "progressive",
        "stdDed": {
          "single": 3000,
          "mfj": 8500,
          "hoh": 3000
        },
        "exemption": {
          "single": 1500,
          "mfj": 3000,
          "hoh": 1500
        },
        "brackets": {
          "single": [
            [
              500,
              0.02
            ],
            [
              3000,
              0.04
            ],
            [
              null,
              0.05
            ]
          ],
          "mfj": [
            [
              1000,
              0.02
            ],
            [
              6000,
              0.04
            ],
            [
              null,
              0.05
            ]
          ],
          "hoh": [
            [
              500,
              0.02
            ],
            [
              3000,
              0.04
            ],
            [
              null,
              0.05
            ]
          ]
        }
      },
      "AK": {
        "name": "Alaska",
        "type": "none"
      },
      "AZ": {
        "name": "Arizona",
        "type": "flat",
        "rate": 0.025,
        "stdDed": {
          "single": 8350,
          "mfj": 16700,
          "hoh": 8350
        }
      },
      "AR": {
        "name": "Arkansas",
        "type": "progressive",
        "stdDed": {
          "single": 2470,
          "mfj": 4940,
          "hoh": 2470
        },
        "brackets": {
          "single": [
            [
              4600,
              0.02
            ],
            [
              null,
              0.039
            ]
          ],
          "mfj": [
            [
              4600,
              0.02
            ],
            [
              null,
              0.039
            ]
          ],
          "hoh": [
            [
              4600,
              0.02
            ],
            [
              null,
              0.039
            ]
          ]
        }
      },
      "CA": {
        "name": "California",
        "type": "progressive",
        "stdDed": {
          "single": 5540,
          "mfj": 11080,
          "hoh": 5540
        },
        "brackets": {
          "single": [
            [
              11079,
              0.01
            ],
            [
              26264,
              0.02
            ],
            [
              41452,
              0.04
            ],
            [
              57542,
              0.06
            ],
            [
              72724,
              0.08
            ],
            [
              371479,
              0.093
            ],
            [
              445771,
              0.103
            ],
            [
              742953,
              0.113
            ],
            [
              1000000,
              0.123
            ],
            [
              null,
              0.133
            ]
          ],
          "mfj": [
            [
              22158,
              0.01
            ],
            [
              52528,
              0.02
            ],
            [
              82904,
              0.04
            ],
            [
              115084,
              0.06
            ],
            [
              145448,
              0.08
            ],
            [
              742958,
              0.093
            ],
            [
              891542,
              0.103
            ],
            [
              1000000,
              0.113
            ],
            [
              1485906,
              0.123
            ],
            [
              null,
              0.133
            ]
          ],
          "hoh": [
            [
              11079,
              0.01
            ],
            [
              26264,
              0.02
            ],
            [
              41452,
              0.04
            ],
            [
              57542,
              0.06
            ],
            [
              72724,
              0.08
            ],
            [
              371479,
              0.093
            ],
            [
              445771,
              0.103
            ],
            [
              742953,
              0.113
            ],
            [
              1000000,
              0.123
            ],
            [
              null,
              0.133
            ]
          ]
        }
      },
      "CO": {
        "name": "Colorado",
        "type": "flat",
        "rate": 0.044,
        "stdDed": {
          "single": 16100,
          "mfj": 32200,
          "hoh": 24150
        },
        "federalStdDedStartingPoint": true
      },
      "CT": {
        "name": "Connecticut",
        "type": "progressive",
        "exemption": {
          "single": 15000,
          "mfj": 24000,
          "hoh": 15000
        },
        "brackets": {
          "single": [
            [
              10000,
              0.02
            ],
            [
              50000,
              0.045
            ],
            [
              100000,
              0.055
            ],
            [
              200000,
              0.06
            ],
            [
              250000,
              0.065
            ],
            [
              500000,
              0.069
            ],
            [
              null,
              0.0699
            ]
          ],
          "mfj": [
            [
              20000,
              0.02
            ],
            [
              100000,
              0.045
            ],
            [
              200000,
              0.055
            ],
            [
              400000,
              0.06
            ],
            [
              500000,
              0.065
            ],
            [
              1000000,
              0.069
            ],
            [
              null,
              0.0699
            ]
          ],
          "hoh": [
            [
              10000,
              0.02
            ],
            [
              50000,
              0.045
            ],
            [
              100000,
              0.055
            ],
            [
              200000,
              0.06
            ],
            [
              250000,
              0.065
            ],
            [
              500000,
              0.069
            ],
            [
              null,
              0.0699
            ]
          ]
        }
      },
      "DE": {
        "name": "Delaware",
        "type": "progressive",
        "stdDed": {
          "single": 3250,
          "mfj": 6500,
          "hoh": 3250
        },
        "brackets": {
          "single": [
            [
              2000,
              0.0
            ],
            [
              5000,
              0.022
            ],
            [
              10000,
              0.039
            ],
            [
              20000,
              0.048
            ],
            [
              25000,
              0.052
            ],
            [
              60000,
              0.0555
            ],
            [
              null,
              0.066
            ]
          ],
          "mfj": [
            [
              2000,
              0.0
            ],
            [
              5000,
              0.022
            ],
            [
              10000,
              0.039
            ],
            [
              20000,
              0.048
            ],
            [
              25000,
              0.052
            ],
            [
              60000,
              0.0555
            ],
            [
              null,
              0.066
            ]
          ],
          "hoh": [
            [
              2000,
              0.0
            ],
            [
              5000,
              0.022
            ],
            [
              10000,
              0.039
            ],
            [
              20000,
              0.048
            ],
            [
              25000,
              0.052
            ],
            [
              60000,
              0.0555
            ],
            [
              null,
              0.066
            ]
          ]
        }
      },
      "DC": {
        "name": "District of Columbia",
        "type": "progressive",
        "stdDed": {
          "single": 16100,
          "mfj": 32200,
          "hoh": 24150
        },
        "brackets": {
          "single": [
            [
              10000,
              0.04
            ],
            [
              40000,
              0.06
            ],
            [
              60000,
              0.065
            ],
            [
              250000,
              0.085
            ],
            [
              500000,
              0.0925
            ],
            [
              1000000,
              0.0975
            ],
            [
              null,
              0.1075
            ]
          ],
          "mfj": [
            [
              10000,
              0.04
            ],
            [
              40000,
              0.06
            ],
            [
              60000,
              0.065
            ],
            [
              250000,
              0.085
            ],
            [
              500000,
              0.0925
            ],
            [
              1000000,
              0.0975
            ],
            [
              null,
              0.1075
            ]
          ],
          "hoh": [
            [
              10000,
              0.04
            ],
            [
              40000,
              0.06
            ],
            [
              60000,
              0.065
            ],
            [
              250000,
              0.085
            ],
            [
              500000,
              0.0925
            ],
            [
              1000000,
              0.0975
            ],
            [
              null,
              0.1075
            ]
          ]
        }
      },
      "FL": {
        "name": "Florida",
        "type": "none"
      },
      "GA": {
        "name": "Georgia",
        "type": "flat",
        "rate": 0.0519,
        "stdDed": {
          "single": 12000,
          "mfj": 24000,
          "hoh": 12000
        }
      },
      "HI": {
        "name": "Hawaii",
        "type": "progressive",
        "stdDed": {
          "single": 4400,
          "mfj": 8800,
          "hoh": 4400
        },
        "exemption": {
          "single": 1144,
          "mfj": 2288,
          "hoh": 1144
        },
        "brackets": {
          "single": [
            [
              9600,
              0.014
            ],
            [
              14400,
              0.032
            ],
            [
              19200,
              0.055
            ],
            [
              24000,
              0.064
            ],
            [
              36000,
              0.068
            ],
            [
              48000,
              0.072
            ],
            [
              125000,
              0.076
            ],
            [
              175000,
              0.079
            ],
            [
              225000,
              0.0825
            ],
            [
              275000,
              0.09
            ],
            [
              325000,
              0.1
            ],
            [
              null,
              0.11
            ]
          ],
          "mfj": [
            [
              19200,
              0.014
            ],
            [
              28800,
              0.032
            ],
            [
              38400,
              0.055
            ],
            [
              48000,
              0.064
            ],
            [
              72000,
              0.068
            ],
            [
              96000,
              0.072
            ],
            [
              250000,
              0.076
            ],
            [
              350000,
              0.079
            ],
            [
              450000,
              0.0825
            ],
            [
              550000,
              0.09
            ],
            [
              650000,
              0.1
            ],
            [
              null,
              0.11
            ]
          ],
          "hoh": [
            [
              9600,
              0.014
            ],
            [
              14400,
              0.032
            ],
            [
              19200,
              0.055
            ],
            [
              24000,
              0.064
            ],
            [
              36000,
              0.068
            ],
            [
              48000,
              0.072
            ],
            [
              125000,
              0.076
            ],
            [
              175000,
              0.079
            ],
            [
              225000,
              0.0825
            ],
            [
              275000,
              0.09
            ],
            [
              325000,
              0.1
            ],
            [
              null,
              0.11
            ]
          ]
        }
      },
      "ID": {
        "name": "Idaho",
        "type": "flat",
        "rate": 0.053,
        "threshold": {
          "single": 4811,
          "mfj": 9622,
          "hoh": 4811
        },
        "stdDed": {
          "single": 16100,
          "mfj": 32200,
          "hoh": 24150
        },
        "federalStdDedStartingPoint": true
      },
      "IL": {
        "name": "Illinois",
        "type": "flat",
        "rate": 0.0495,
        "exemption": {
          "single": 2925,
          "mfj": 5850,
          "hoh": 2925
        }
      },
      "IN": {
        "name": "Indiana",
        "type": "flat",
        "rate": 0.0295,
        "exemption": {
          "single": 1000,
          "mfj": 2000,
          "hoh": 1000
        }
      },
      "IA": {
        "name": "Iowa",
        "type": "flat",
        "rate": 0.038,
        "stdDed": {
          "single": 16100,
          "mfj": 32200,
          "hoh": 24150
        },
        "federalStdDedStartingPoint": true
      },
      "KS": {
        "name": "Kansas",
        "type": "progressive",
        "stdDed": {
          "single": 3605,
          "mfj": 8240,
          "hoh": 3605
        },
        "exemption": {
          "single": 9160,
          "mfj": 18320,
          "hoh": 9160
        },
        "brackets": {
          "single": [
            [
              23000,
              0.052
            ],
            [
              null,
              0.0558
            ]
          ],
          "mfj": [
            [
              46000,
              0.052
            ],
            [
              null,
              0.0558
            ]
          ],
          "hoh": [
            [
              23000,
              0.052
            ],
            [
              null,
              0.0558
            ]
          ]
        }
      },
      "KY": {
        "name": "Kentucky",
        "type": "flat",
        "rate": 0.035,
        "stdDed": {
          "single": 3360,
          "mfj": 3360,
          "hoh": 3360
        }
      },
      "LA": {
        "name": "Louisiana",
        "type": "flat",
        "rate": 0.03,
        "stdDed": {
          "single": 12875,
          "mfj": 25750,
          "hoh": 12875
        }
      },
      "ME": {
        "name": "Maine",
        "type": "progressive",
        "stdDed": {
          "single": 8350,
          "mfj": 16700,
          "hoh": 8350
        },
        "exemption": {
          "single": 5300,
          "mfj": 10600,
          "hoh": 5300
        },
        "brackets": {
          "single": [
            [
              27399,
              0.058
            ],
            [
              64849,
              0.0675
            ],
            [
              null,
              0.0715
            ]
          ],
          "mfj": [
            [
              54849,
              0.058
            ],
            [
              129749,
              0.0675
            ],
            [
              null,
              0.0715
            ]
          ],
          "hoh": [
            [
              27399,
              0.058
            ],
            [
              64849,
              0.0675
            ],
            [
              null,
              0.0715
            ]
          ]
        }
      },
      "MD": {
        "name": "Maryland",
        "type": "progressive",
        "stdDed": {
          "single": 3350,
          "mfj": 6700,
          "hoh": 3350
        },
        "exemption": {
          "single": 3200,
          "mfj": 6400,
          "hoh": 3200
        },
        "brackets": {
          "single": [
            [
              1000,
              0.02
            ],
            [
              2000,
              0.03
            ],
            [
              3000,
              0.04
            ],
            [
              100000,
              0.0475
            ],
            [
              125000,
              0.05
            ],
            [
              150000,
              0.0525
            ],
            [
              250000,
              0.055
            ],
            [
              500000,
              0.0575
            ],
            [
              1000000,
              0.0625
            ],
            [
              null,
              0.065
            ]
          ],
          "mfj": [
            [
              1000,
              0.02
            ],
            [
              2000,
              0.03
            ],
            [
              3000,
              0.04
            ],
            [
              150000,
              0.0475
            ],
            [
              175000,
              0.05
            ],
            [
              225000,
              0.0525
            ],
            [
              300000,
              0.055
            ],
            [
              600000,
              0.0575
            ],
            [
              1200000,
              0.0625
            ],
            [
              null,
              0.065
            ]
          ],
          "hoh": [
            [
              1000,
              0.02
            ],
            [
              2000,
              0.03
            ],
            [
              3000,
              0.04
            ],
            [
              100000,
              0.0475
            ],
            [
              125000,
              0.05
            ],
            [
              150000,
              0.0525
            ],
            [
              250000,
              0.055
            ],
            [
              500000,
              0.0575
            ],
            [
              1000000,
              0.0625
            ],
            [
              null,
              0.065
            ]
          ]
        }
      },
      "MA": {
        "name": "Massachusetts",
        "type": "progressive",
        "exemption": {
          "single": 4400,
          "mfj": 8800,
          "hoh": 4400
        },
        "brackets": {
          "single": [
            [
              1083150,
              0.05
            ],
            [
              null,
              0.09
            ]
          ],
          "mfj": [
            [
              1083150,
              0.05
            ],
            [
              null,
              0.09
            ]
          ],
          "hoh": [
            [
              1083150,
              0.05
            ],
            [
              null,
              0.09
            ]
          ]
        }
      },
      "MI": {
        "name": "Michigan",
        "type": "flat",
        "rate": 0.0425,
        "exemption": {
          "single": 5900,
          "mfj": 11800,
          "hoh": 5900
        }
      },
      "MN": {
        "name": "Minnesota",
        "type": "progressive",
        "stdDed": {
          "single": 15300,
          "mfj": 30600,
          "hoh": 15300
        },
        "brackets": {
          "single": [
            [
              33310,
              0.0535
            ],
            [
              109430,
              0.068
            ],
            [
              203150,
              0.0785
            ],
            [
              null,
              0.0985
            ]
          ],
          "mfj": [
            [
              48700,
              0.0535
            ],
            [
              193480,
              0.068
            ],
            [
              337930,
              0.0785
            ],
            [
              null,
              0.0985
            ]
          ],
          "hoh": [
            [
              33310,
              0.0535
            ],
            [
              109430,
              0.068
            ],
            [
              203150,
              0.0785
            ],
            [
              null,
              0.0985
            ]
          ]
        }
      },
      "MS": {
        "name": "Mississippi",
        "type": "flat",
        "rate": 0.04,
        "threshold": {
          "single": 10000,
          "mfj": 10000,
          "hoh": 10000
        },
        "stdDed": {
          "single": 2300,
          "mfj": 4600,
          "hoh": 2300
        },
        "exemption": {
          "single": 6000,
          "mfj": 12000,
          "hoh": 6000
        }
      },
      "MO": {
        "name": "Missouri",
        "type": "progressive",
        "stdDed": {
          "single": 16100,
          "mfj": 32200,
          "hoh": 24150
        },
        "brackets": {
          "single": [
            [
              1348,
              0.0
            ],
            [
              2696,
              0.02
            ],
            [
              4044,
              0.025
            ],
            [
              5392,
              0.03
            ],
            [
              6740,
              0.035
            ],
            [
              8088,
              0.04
            ],
            [
              9436,
              0.045
            ],
            [
              null,
              0.047
            ]
          ],
          "mfj": [
            [
              1348,
              0.0
            ],
            [
              2696,
              0.02
            ],
            [
              4044,
              0.025
            ],
            [
              5392,
              0.03
            ],
            [
              6740,
              0.035
            ],
            [
              8088,
              0.04
            ],
            [
              9436,
              0.045
            ],
            [
              null,
              0.047
            ]
          ],
          "hoh": [
            [
              1348,
              0.0
            ],
            [
              2696,
              0.02
            ],
            [
              4044,
              0.025
            ],
            [
              5392,
              0.03
            ],
            [
              6740,
              0.035
            ],
            [
              8088,
              0.04
            ],
            [
              9436,
              0.045
            ],
            [
              null,
              0.047
            ]
          ]
        }
      },
      "MT": {
        "name": "Montana",
        "type": "progressive",
        "stdDed": {
          "single": 16100,
          "mfj": 32200,
          "hoh": 24150
        },
        "federalStdDedStartingPoint": true,
        "brackets": {
          "single": [
            [
              47500,
              0.047
            ],
            [
              null,
              0.0565
            ]
          ],
          "mfj": [
            [
              95000,
              0.047
            ],
            [
              null,
              0.0565
            ]
          ],
          "hoh": [
            [
              47500,
              0.047
            ],
            [
              null,
              0.0565
            ]
          ]
        }
      },
      "NE": {
        "name": "Nebraska",
        "type": "progressive",
        "stdDed": {
          "single": 8850,
          "mfj": 17700,
          "hoh": 8850
        },
        "brackets": {
          "single": [
            [
              4130,
              0.0246
            ],
            [
              24760,
              0.0351
            ],
            [
              null,
              0.0455
            ]
          ],
          "mfj": [
            [
              8250,
              0.0246
            ],
            [
              49530,
              0.0351
            ],
            [
              null,
              0.0455
            ]
          ],
          "hoh": [
            [
              4130,
              0.0246
            ],
            [
              24760,
              0.0351
            ],
            [
              null,
              0.0455
            ]
          ]
        }
      },
      "NV": {
        "name": "Nevada",
        "type": "none"
      },
      "NH": {
        "name": "New Hampshire",
        "type": "none"
      },
      "NJ": {
        "name": "New Jersey",
        "type": "progressive",
        "exemption": {
          "single": 1000,
          "mfj": 2000,
          "hoh": 1000
        },
        "brackets": {
          "single": [
            [
              20000,
              0.014
            ],
            [
              35000,
              0.0175
            ],
            [
              40000,
              0.035
            ],
            [
              75000,
              0.0553
            ],
            [
              500000,
              0.0637
            ],
            [
              1000000,
              0.0897
            ],
            [
              null,
              0.1075
            ]
          ],
          "mfj": [
            [
              20000,
              0.014
            ],
            [
              50000,
              0.0175
            ],
            [
              70000,
              0.0245
            ],
            [
              80000,
              0.035
            ],
            [
              150000,
              0.0553
            ],
            [
              500000,
              0.0637
            ],
            [
              1000000,
              0.0897
            ],
            [
              null,
              0.1075
            ]
          ],
          "hoh": [
            [
              20000,
              0.014
            ],
            [
              35000,
              0.0175
            ],
            [
              40000,
              0.035
            ],
            [
              75000,
              0.0553
            ],
            [
              500000,
              0.0637
            ],
            [
              1000000,
              0.0897
            ],
            [
              null,
              0.1075
            ]
          ]
        }
      },
      "NM": {
        "name": "New Mexico",
        "type": "progressive",
        "stdDed": {
          "single": 16100,
          "mfj": 32200,
          "hoh": 24150
        },
        "federalStdDedStartingPoint": true,
        "brackets": {
          "single": [
            [
              5500,
              0.015
            ],
            [
              16500,
              0.032
            ],
            [
              33500,
              0.043
            ],
            [
              66500,
              0.047
            ],
            [
              210000,
              0.049
            ],
            [
              null,
              0.059
            ]
          ],
          "mfj": [
            [
              8000,
              0.015
            ],
            [
              25000,
              0.032
            ],
            [
              50000,
              0.043
            ],
            [
              100000,
              0.047
            ],
            [
              315000,
              0.049
            ],
            [
              null,
              0.059
            ]
          ],
          "hoh": [
            [
              5500,
              0.015
            ],
            [
              16500,
              0.032
            ],
            [
              33500,
              0.043
            ],
            [
              66500,
              0.047
            ],
            [
              210000,
              0.049
            ],
            [
              null,
              0.059
            ]
          ]
        }
      },
      "NY": {
        "name": "New York",
        "type": "progressive",
        "stdDed": {
          "single": 8000,
          "mfj": 16050,
          "hoh": 11200
        },
        "brackets": {
          "single": [
            [
              8500,
              0.039
            ],
            [
              11700,
              0.044
            ],
            [
              13900,
              0.0515
            ],
            [
              80650,
              0.054
            ],
            [
              215400,
              0.059
            ],
            [
              1077550,
              0.0685
            ],
            [
              5000000,
              0.0965
            ],
            [
              25000000,
              0.103
            ],
            [
              null,
              0.109
            ]
          ],
          "mfj": [
            [
              17150,
              0.039
            ],
            [
              23600,
              0.044
            ],
            [
              27900,
              0.0515
            ],
            [
              161550,
              0.054
            ],
            [
              323200,
              0.059
            ],
            [
              2155350,
              0.0685
            ],
            [
              5000000,
              0.0965
            ],
            [
              25000000,
              0.103
            ],
            [
              null,
              0.109
            ]
          ],
          "hoh": [
            [
              12800,
              0.039
            ],
            [
              17650,
              0.044
            ],
            [
              20900,
              0.0515
            ],
            [
              107650,
              0.054
            ],
            [
              269300,
              0.059
            ],
            [
              1616350,
              0.0685
            ],
            [
              5000000,
              0.0965
            ],
            [
              25000000,
              0.103
            ],
            [
              null,
              0.109
            ]
          ]
        }
      },
      "NC": {
        "name": "North Carolina",
        "type": "flat",
        "rate": 0.0399,
        "stdDed": {
          "single": 12750,
          "mfj": 25500,
          "hoh": 19125
        }
      },
      "ND": {
        "name": "North Dakota",
        "type": "progressive",
        "stdDed": {
          "single": 16100,
          "mfj": 32200,
          "hoh": 24150
        },
        "federalStdDedStartingPoint": true,
        "brackets": {
          "single": [
            [
              48475,
              0.0
            ],
            [
              244825,
              0.0195
            ],
            [
              null,
              0.025
            ]
          ],
          "mfj": [
            [
              80975,
              0.0
            ],
            [
              298075,
              0.0195
            ],
            [
              null,
              0.025
            ]
          ],
          "hoh": [
            [
              48475,
              0.0
            ],
            [
              244825,
              0.0195
            ],
            [
              null,
              0.025
            ]
          ]
        }
      },
      "OH": {
        "name": "Ohio",
        "type": "flat",
        "rate": 0.0275,
        "threshold": {
          "single": 26050,
          "mfj": 26050,
          "hoh": 26050
        },
        "exemption": {
          "single": 2400,
          "mfj": 4800,
          "hoh": 2400
        }
      },
      "OK": {
        "name": "Oklahoma",
        "type": "progressive",
        "stdDed": {
          "single": 6350,
          "mfj": 12700,
          "hoh": 6350
        },
        "exemption": {
          "single": 1000,
          "mfj": 2000,
          "hoh": 1000
        },
        "brackets": {
          "single": [
            [
              3750,
              0.0
            ],
            [
              4900,
              0.025
            ],
            [
              7200,
              0.035
            ],
            [
              null,
              0.045
            ]
          ],
          "mfj": [
            [
              7500,
              0.0
            ],
            [
              9800,
              0.025
            ],
            [
              14400,
              0.035
            ],
            [
              null,
              0.045
            ]
          ],
          "hoh": [
            [
              3750,
              0.0
            ],
            [
              4900,
              0.025
            ],
            [
              7200,
              0.035
            ],
            [
              null,
              0.045
            ]
          ]
        }
      },
      "OR": {
        "name": "Oregon",
        "type": "progressive",
        "stdDed": {
          "single": 2910,
          "mfj": 5820,
          "hoh": 2910
        },
        "brackets": {
          "single": [
            [
              4550,
              0.0475
            ],
            [
              11400,
              0.0675
            ],
            [
              125000,
              0.0875
            ],
            [
              null,
              0.099
            ]
          ],
          "mfj": [
            [
              9100,
              0.0475
            ],
            [
              22800,
              0.0675
            ],
            [
              250000,
              0.0875
            ],
            [
              null,
              0.099
            ]
          ],
          "hoh": [
            [
              4550,
              0.0475
            ],
            [
              11400,
              0.0675
            ],
            [
              125000,
              0.0875
            ],
            [
              null,
              0.099
            ]
          ]
        }
      },
      "PA": {
        "name": "Pennsylvania",
        "type": "flat",
        "rate": 0.0307
      },
      "RI": {
        "name": "Rhode Island",
        "type": "progressive",
        "stdDed": {
          "single": 11200,
          "mfj": 22400,
          "hoh": 11200
        },
        "exemption": {
          "single": 5250,
          "mfj": 10500,
          "hoh": 5250
        },
        "brackets": {
          "single": [
            [
              82050,
              0.0375
            ],
            [
              186450,
              0.0475
            ],
            [
              null,
              0.0599
            ]
          ],
          "mfj": [
            [
              82050,
              0.0375
            ],
            [
              186450,
              0.0475
            ],
            [
              null,
              0.0599
            ]
          ],
          "hoh": [
            [
              82050,
              0.0375
            ],
            [
              186450,
              0.0475
            ],
            [
              null,
              0.0599
            ]
          ]
        }
      },
      "SC": {
        "name": "South Carolina",
        "type": "progressive",
        "stdDed": {
          "single": 8350,
          "mfj": 16700,
          "hoh": 8350
        },
        "federalStdDedStartingPoint": true,
        "brackets": {
          "single": [
            [
              3640,
              0.0
            ],
            [
              18230,
              0.03
            ],
            [
              null,
              0.06
            ]
          ],
          "mfj": [
            [
              3640,
              0.0
            ],
            [
              18230,
              0.03
            ],
            [
              null,
              0.06
            ]
          ],
          "hoh": [
            [
              3640,
              0.0
            ],
            [
              18230,
              0.03
            ],
            [
              null,
              0.06
            ]
          ]
        }
      },
      "SD": {
        "name": "South Dakota",
        "type": "none"
      },
      "TN": {
        "name": "Tennessee",
        "type": "none"
      },
      "TX": {
        "name": "Texas",
        "type": "none"
      },
      "UT": {
        "name": "Utah",
        "type": "flat",
        "rate": 0.045
      },
      "VT": {
        "name": "Vermont",
        "type": "progressive",
        "stdDed": {
          "single": 7650,
          "mfj": 15300,
          "hoh": 7650
        },
        "exemption": {
          "single": 5300,
          "mfj": 10600,
          "hoh": 5300
        },
        "brackets": {
          "single": [
            [
              49400,
              0.0335
            ],
            [
              119700,
              0.066
            ],
            [
              249700,
              0.076
            ],
            [
              null,
              0.0875
            ]
          ],
          "mfj": [
            [
              82500,
              0.0335
            ],
            [
              199450,
              0.066
            ],
            [
              304000,
              0.076
            ],
            [
              null,
              0.0875
            ]
          ],
          "hoh": [
            [
              49400,
              0.0335
            ],
            [
              119700,
              0.066
            ],
            [
              249700,
              0.076
            ],
            [
              null,
              0.0875
            ]
          ]
        }
      },
      "VA": {
        "name": "Virginia",
        "type": "progressive",
        "stdDed": {
          "single": 8750,
          "mfj": 17500,
          "hoh": 8750
        },
        "exemption": {
          "single": 930,
          "mfj": 1860,
          "hoh": 930
        },
        "brackets": {
          "single": [
            [
              3000,
              0.02
            ],
            [
              5000,
              0.03
            ],
            [
              17000,
              0.05
            ],
            [
              null,
              0.0575
            ]
          ],
          "mfj": [
            [
              3000,
              0.02
            ],
            [
              5000,
              0.03
            ],
            [
              17000,
              0.05
            ],
            [
              null,
              0.0575
            ]
          ],
          "hoh": [
            [
              3000,
              0.02
            ],
            [
              5000,
              0.03
            ],
            [
              17000,
              0.05
            ],
            [
              null,
              0.0575
            ]
          ]
        }
      },
      "WA": {
        "name": "Washington",
        "type": "none",
        "note": "No wage income tax; capital gains tax only (excluded from paycheck estimates)."
      },
      "WV": {
        "name": "West Virginia",
        "type": "progressive",
        "exemption": {
          "single": 2000,
          "mfj": 4000,
          "hoh": 2000
        },
        "brackets": {
          "single": [
            [
              10000,
              0.0222
            ],
            [
              25000,
              0.0296
            ],
            [
              40000,
              0.0333
            ],
            [
              60000,
              0.0444
            ],
            [
              null,
              0.0482
            ]
          ],
          "mfj": [
            [
              10000,
              0.0222
            ],
            [
              25000,
              0.0296
            ],
            [
              40000,
              0.0333
            ],
            [
              60000,
              0.0444
            ],
            [
              null,
              0.0482
            ]
          ],
          "hoh": [
            [
              10000,
              0.0222
            ],
            [
              25000,
              0.0296
            ],
            [
              40000,
              0.0333
            ],
            [
              60000,
              0.0444
            ],
            [
              null,
              0.0482
            ]
          ]
        }
      },
      "WI": {
        "name": "Wisconsin",
        "type": "progressive",
        "stdDed": {
          "single": 13960,
          "mfj": 25840,
          "hoh": 13960
        },
        "exemption": {
          "single": 700,
          "mfj": 1400,
          "hoh": 700
        },
        "brackets": {
          "single": [
            [
              15110,
              0.035
            ],
            [
              51950,
              0.044
            ],
            [
              332720,
              0.053
            ],
            [
              null,
              0.0765
            ]
          ],
          "mfj": [
            [
              20150,
              0.035
            ],
            [
              69260,
              0.044
            ],
            [
              443630,
              0.053
            ],
            [
              null,
              0.0765
            ]
          ],
          "hoh": [
            [
              15110,
              0.035
            ],
            [
              51950,
              0.044
            ],
            [
              332720,
              0.053
            ],
            [
              null,
              0.0765
            ]
          ]
        }
      },
      "WY": {
        "name": "Wyoming",
        "type": "none"
      }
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
