#!/usr/bin/env python3
"""Generate 20 programmatic Tier-1 US high-RPM long-tail financial guide pages
under /calculators/, update internal links, sitemap.xml, and llms.txt.
"""

from __future__ import annotations

import argparse
import html
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

from us_tax import calc_paycheck, default_year, year_params

ROOT = Path(__file__).resolve().parents[1]
CALC_DIR = ROOT / "calculators"
SITE_URL = "https://freeutilitylab.com"
LASTMOD = "2026-12-31"
TAX_YEAR = default_year()
TAX_PARAMS = year_params(TAX_YEAR)
GA4_ID = "G-54GQ1ZT341"
ADSENSE_PUB = "ca-pub-6512777701792073"

# ---------------------------------------------------------------------------
# Federal/FICA figures come from data/us-tax-params.json.
# State figures below remain simplified planning estimates.
# ---------------------------------------------------------------------------
STD_DED = {k: float(v) for k, v in TAX_PARAMS["standardDeduction"].items()}
SS_CAP = float(TAX_PARAMS["socialSecurityWageBase"])

CA_STD_DED = 5706.0
CA_BRACKETS_SINGLE = [
    (10756.0, 0.01),
    (25499.0, 0.02),
    (40245.0, 0.04),
    (55866.0, 0.06),
    (70606.0, 0.08),
    (360659.0, 0.093),
    (432787.0, 0.103),
    (721314.0, 0.113),
    (math.inf, 0.123),
]

NY_STD_DED = 8000.0
NY_BRACKETS_SINGLE = [
    (8500.0, 0.04),
    (11700.0, 0.045),
    (13900.0, 0.0525),
    (80650.0, 0.055),
    (215400.0, 0.06),
    (1077550.0, 0.0685),
    (math.inf, 0.0965),
]

IL_EXEMPTION_SINGLE = 2850.0
IL_FLAT_RATE = 0.0495


def calc_progressive(taxable: float, brackets: list[tuple[float, float]]) -> tuple[float, int]:
    prev = 0.0
    tax = 0.0
    marg = 0
    for top, rate in brackets:
        if taxable > prev:
            slice_amt = min(taxable, top) - prev
            tax += slice_amt * rate
            marg = int(round(rate * 100))
            prev = top
        else:
            break
    return tax, (marg if taxable > 0 else 0)


def calc_us_taxes(
    gross: float,
    status: str = "single",
    k401_pct: float = 0.0,
    state_code: str = "NONE",
) -> dict[str, Any]:
    federal = calc_paycheck(gross, status, TAX_YEAR, k401_pct=k401_pct)
    k401 = float(federal["k401"])
    std = float(federal["std_ded"])
    fed_taxable = float(federal["fed_taxable"])
    fed_tax = float(federal["fed_tax"])
    marginal = int(federal["marginal"])
    ss = float(federal["ss"])
    medicare = float(federal["medicare"])
    fica = float(federal["fica"])

    state_tax = 0.0
    state_agi = max(0.0, gross - k401)
    if state_code in ("TX", "FL", "WA", "NONE"):
        state_tax = 0.0
    elif state_code == "IL":
        state_tax = max(0.0, state_agi - IL_EXEMPTION_SINGLE) * IL_FLAT_RATE
    elif state_code == "CA":
        ca_taxable = max(0.0, state_agi - CA_STD_DED)
        state_tax, _ = calc_progressive(ca_taxable, CA_BRACKETS_SINGLE)
    elif state_code == "NY":
        ny_taxable = max(0.0, state_agi - NY_STD_DED)
        state_tax, _ = calc_progressive(ny_taxable, NY_BRACKETS_SINGLE)

    total_tax = fed_tax + fica + state_tax
    net_annual = gross - k401 - total_tax
    eff_rate = (total_tax / gross * 100.0) if gross > 0 else 0.0
    return {
        "gross": gross,
        "k401": k401,
        "std_ded": std,
        "fed_taxable": fed_taxable,
        "fed_tax": fed_tax,
        "marginal": marginal,
        "ss": ss,
        "medicare": medicare,
        "fica": fica,
        "state_tax": state_tax,
        "total_tax": total_tax,
        "eff_rate": eff_rate,
        "net_annual": net_annual,
        "net_monthly": net_annual / 12.0,
        "net_biweekly": net_annual / 26.0,
        "net_weekly": net_annual / 52.0,
    }


def mortgage_pmt(principal: float, annual_rate_pct: float, years: int) -> float:
    r = (annual_rate_pct / 100.0) / 12.0
    n = years * 12
    if r == 0:
        return principal / n
    return principal * (r * (1 + r) ** n) / ((1 + r) ** n - 1)


def simulate_mortgage(
    principal: float,
    annual_rate_pct: float,
    years: int,
    extra_monthly: float = 0.0,
) -> dict[str, Any]:
    r = (annual_rate_pct / 100.0) / 12.0
    base_pmt = mortgage_pmt(principal, annual_rate_pct, years)
    bal = principal
    total_interest = 0.0
    months = 0
    max_months = years * 12 + 12
    while bal > 0.01 and months < max_months:
        interest = bal * r
        prin = base_pmt - interest + extra_monthly
        if prin >= bal:
            total_interest += interest
            bal = 0.0
            months += 1
            break
        bal -= prin
        total_interest += interest
        months += 1
    return {
        "base_pmt": base_pmt,
        "total_monthly": base_pmt + extra_monthly,
        "months": months,
        "years_str": f"{months // 12} yr {months % 12} mo" if months % 12 else f"{months // 12} yr",
        "total_interest": total_interest,
        "total_paid": principal + total_interest,
    }


def compound_fv(
    principal: float,
    monthly_contrib: float,
    annual_rate_pct: float,
    years: int,
) -> float:
    r = (annual_rate_pct / 100.0) / 12.0
    n = years * 12
    if r == 0:
        return principal + monthly_contrib * n
    fv_p = principal * ((1 + r) ** n)
    fv_c = monthly_contrib * (((1 + r) ** n - 1) / r)
    return fv_p + fv_c


def monthly_needed_for_target(
    target: float,
    principal: float,
    annual_rate_pct: float,
    years: int,
) -> float:
    r = (annual_rate_pct / 100.0) / 12.0
    n = years * 12
    if r == 0:
        return max(0.0, (target - principal) / n)
    fv_p = principal * ((1 + r) ** n)
    rem = max(0.0, target - fv_p)
    factor = ((1 + r) ** n - 1) / r
    return rem / factor if factor > 0 else 0.0


def inflation_adjust(amount: float, years: int, inflation_pct: float = 3.0) -> float:
    return amount / ((1 + inflation_pct / 100.0) ** years)


def usd(val: float, decimals: int = 0) -> str:
    if decimals == 0:
        return f"${val:,.0f}"
    return f"${val:,.{decimals}f}"


def pct(val: float, decimals: int = 1) -> str:
    return f"{val:.{decimals}f}%"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def render_page(
    *,
    slug: str,
    title: str,
    meta_desc: str,
    eyebrow: str,
    h1: str,
    hero_sub: str,
    parent_name: str,
    parent_url: str,
    secondary_name: str,
    secondary_url: str,
    kpis: list[tuple[str, str, bool]],
    body_sections_html: str,
    faqs: list[tuple[str, str]],
    related_links: list[tuple[str, str]],
) -> str:
    canonical = f"{SITE_URL}/calculators/{slug}/"

    breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": "Calculators", "item": f"{SITE_URL}/calculators/"},
            {"@type": "ListItem", "position": 3, "name": parent_name, "item": f"{SITE_URL}{parent_url}"},
            {"@type": "ListItem", "position": 4, "name": h1, "item": canonical},
        ],
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faqs
        ],
    }

    kpi_cards = "\n".join(
        f'      <div class="kpi{" kpi-accent" if accent else ""}"><div class="kpi-label">{esc(label)}</div><div class="kpi-val">{esc(val)}</div></div>'
        for label, val, accent in kpis
    )

    faq_html = "\n".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>"
        for q, a in faqs
    )

    rel_html = "\n".join(
        f'<a href="{esc(href)}">{esc(label)}</a>' for href, label in related_links
    )

    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<script>(function(){{try{{var t=localStorage.getItem("ful-theme");if(t)document.documentElement.setAttribute("data-theme",t);}}catch(e){{}}}})();</script>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());

  gtag('config', '{GA4_ID}');
</script>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#f3f2f2">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(meta_desc)}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Free Utility Lab">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(meta_desc)}">
  <meta property="og:url" content="{canonical}">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(meta_desc)}">
  <link rel="icon" type="image/png" sizes="64x64" href="/images/favicon-64.png">
  <link rel="stylesheet" href="/style.css">
  <script type="application/ld+json">
  {json.dumps(breadcrumb_ld, ensure_ascii=False)}
  </script>
  <script type="application/ld+json">
  {json.dumps(faq_ld, ensure_ascii=False)}
  </script>
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_PUB}" crossorigin="anonymous"></script>
</head>
<body>
<a href="#main" class="skip-link">Skip to main content</a>

<nav class="site-nav" aria-label="Primary">
  <div class="wrap">
    <a href="/" class="brand">Free Utility Lab</a>
    <ul class="nav-links">
      <li><a href="/">Home</a></li>
      <li><a href="/calculators/">Calculators</a></li>
      <li><a href="/finance-tools/">Finance</a></li>
      <li><a href="/aistackcost/">AIStackCost</a></li>
      <li><a href="/tools/">All tools</a></li>
    </ul>
    <div class="nav-right">
      <button type="button" class="theme-toggle" data-theme-toggle aria-label="Toggle color theme"></button>
    </div>
  </div>
</nav>

<main id="main">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/calculators/">Calculators</a> / <a href="{esc(parent_url)}">{esc(parent_name)}</a> / <span aria-current="page">{esc(h1)}</span></nav>
    <section class="hero" style="padding:20px 0 24px;" aria-labelledby="hero-title">
      <span class="section-label">{esc(eyebrow)}</span>
      <h1 id="hero-title">{esc(h1)}</h1>
      <p class="hero-sub">{esc(hero_sub)}</p>
      <div class="calc-actions" style="margin-top:18px;">
        <a href="{esc(parent_url)}" class="btn btn-primary">Open Interactive {esc(parent_name)}</a>
        <a href="{esc(secondary_url)}" class="btn btn-ghost">Try {esc(secondary_name)}</a>
      </div>
    </section>

    <section aria-label="Key numbers summary">
      <div class="kpi-grid">
{kpi_cards}
      </div>
    </section>

    <div class="ful-ad-slot" aria-label="Advertisement"></div>

{body_sections_html}

    <div class="ful-ad-slot" aria-label="Advertisement"></div>

    <section class="prose-section" aria-labelledby="faq-title">
      <h2 id="faq-title">Frequently Asked Questions</h2>
      <div class="faq-list">
{faq_html}
      </div>
    </section>

    <section class="prose-section" aria-labelledby="cta-bottom-title">
      <h2 id="cta-bottom-title">Run Your Exact Scenario</h2>
      <p>Every household has different deductions, state taxes, interest rates, or time horizons. Use our free browser-only calculators to customize every number with zero signup and instant CSV export.</p>
      <div class="calc-actions">
        <a href="{esc(parent_url)}" class="btn btn-primary">Open {esc(parent_name)}</a>
        <a href="{esc(secondary_url)}" class="btn btn-ghost">Open {esc(secondary_name)}</a>
      </div>
    </section>

    <section class="prose-section" aria-labelledby="related-title">
      <h2 id="related-title">Related Guides &amp; Free Calculators</h2>
      <div class="guides-list" style="margin-top:12px;">
{rel_html}
      </div>
    </section>
  </div>
</main>

<footer class="site-footer" style="margin-top:48px;">
  <div class="wrap">
    <div>
      <p class="footer-brand">Free Utility Lab</p>
      <p class="footer-copy">© 2026 Free Utility Lab. Browser-only calculators with no signup. Educational estimates only; not licensed financial, tax, or legal advice.</p>
    </div>
    <div class="footer-links">
      <a href="/">Home</a>
      <a href="/calculators/">Calculators</a>
      <a href="/about/">About</a>
      <a href="/contact/">Contact</a>
      <a href="/privacy-policy.html">Privacy</a>
      <a href="/terms/">Terms</a>
    </div>
  </div>
</footer>

<script src="/accessibility-widget.js?v=8ec7e2e" defer></script>
<script src="/free-utility-lab-tracking.js" defer></script>
<script src="/free-utility-lab-measurement-bridge.js" defer></script>
<script src="/theme-toggle.js" defer></script>
</body>
</html>
"""


HOURLY_RATES = [25, 30, 35, 40, 50, 60]


def build_hourly_page(rate: int) -> tuple[str, str, str]:
    slug = f"{rate}-an-hour-is-how-much-a-year"
    annual_40 = rate * 40 * 52
    monthly_40 = annual_40 / 12.0
    biweekly_40 = annual_40 / 26.0
    weekly_40 = rate * 40
    daily_40 = rate * 8

    tax_s = calc_us_taxes(annual_40, "single")
    tax_m = calc_us_taxes(annual_40, "mfj")

    sched_rows = []
    for label, hrs, ot_hrs in [
        ("Full-Time (40 hrs/wk)", 40, 0),
        ("35 Hours/Week", 35, 0),
        ("Part-Time (30 hrs/wk)", 30, 0),
        ("40 hrs + 5 hrs Overtime (1.5×)", 40, 5),
    ]:
        wk = hrs * rate + ot_hrs * rate * 1.5
        ann = wk * 52
        sched_rows.append(
            f"<tr><td>{esc(label)}</td><td>{usd(ann)}</td><td>{usd(ann / 12)}</td>"
            f"<td>{usd(ann / 26)}</td><td>{usd(wk)}</td><td>{usd(wk / 5)}</td></tr>"
        )

    pto_rows = []
    for paid_wks, note in [
        (52, "Full year (paid PTO included)"),
        (50, "2 weeks unpaid time off"),
        (48, "4 weeks unpaid / contractor baseline"),
        (46, "6 weeks unpaid time off"),
    ]:
        ann = rate * 40 * paid_wks
        eff_hr = annual_40 / (paid_wks * 40) if paid_wks < 52 else float(rate)
        pto_rows.append(
            f"<tr><td>{paid_wks} weeks ({esc(note)})</td><td>{paid_wks * 40:,} hrs</td>"
            f"<td>{usd(ann)}</td><td>{usd(ann / 12)}</td><td>{usd(eff_hr, 2)}/hr*</td></tr>"
        )

    needs = tax_s["net_monthly"] * 0.50
    wants = tax_s["net_monthly"] * 0.30
    saves = tax_s["net_monthly"] * 0.20

    body = f"""    <section class="prose-section" style="margin-top:16px;padding-top:20px;" aria-labelledby="sched-title">
      <h2 id="sched-title">${rate} an Hour Gross Pay by Weekly Schedule</h2>
      <p>At <strong>${rate} per hour</strong> working a standard 40-hour week for 52 paid weeks (2,080 hours), your gross annual income is <strong>{usd(annual_40)}</strong> before taxes. That equals <strong>{usd(monthly_40)}/month</strong>, <strong>{usd(biweekly_40)} biweekly</strong>, <strong>{usd(weekly_40)}/week</strong>, and <strong>{usd(daily_40)}/day</strong>.</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Work Schedule (52 Weeks)</th><th>Annual Gross</th><th>Monthly</th><th>Biweekly</th><th>Weekly</th><th>Daily (5d)</th></tr>
          </thead>
          <tbody>
            {"".join(sched_rows)}
          </tbody>
        </table>
      </div>
    </section>

    <section class="prose-section" aria-labelledby="tax-title">
      <h2 id="tax-title">Estimated {TAX_YEAR} US Take-Home Pay on ${rate}/Hour ({usd(annual_40)}/Year)</h2>
      <p>Using {TAX_YEAR} US federal tax brackets, standard deductions ({usd(STD_DED['single'])} Single; {usd(STD_DED['mfj'])} Married Filing Jointly), Social Security (6.2% up to the {usd(SS_CAP)} wage base), and Medicare (1.45%) with 0% state income tax, here is what a full-time worker earning ${rate}/hour takes home:</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Filing Status ({TAX_YEAR} Federal + FICA)</th><th>Federal Tax</th><th>Social Security</th><th>Medicare</th><th>Total Tax</th><th>Eff. Rate</th><th>Net Annual</th><th>Net Monthly</th><th>Net Biweekly</th></tr>
          </thead>
          <tbody>
            <tr><td>Single (Std. Deduction {usd(STD_DED['single'])})</td><td>{usd(tax_s['fed_tax'])}</td><td>{usd(tax_s['ss'])}</td><td>{usd(tax_s['medicare'])}</td><td>{usd(tax_s['total_tax'])}</td><td>{pct(tax_s['eff_rate'])}</td><td><strong>{usd(tax_s['net_annual'])}</strong></td><td>{usd(tax_s['net_monthly'])}</td><td>{usd(tax_s['net_biweekly'])}</td></tr>
            <tr><td>Married Filing Jointly ({usd(STD_DED['mfj'])})</td><td>{usd(tax_m['fed_tax'])}</td><td>{usd(tax_m['ss'])}</td><td>{usd(tax_m['medicare'])}</td><td>{usd(tax_m['total_tax'])}</td><td>{pct(tax_m['eff_rate'])}</td><td><strong>{usd(tax_m['net_annual'])}</strong></td><td>{usd(tax_m['net_monthly'])}</td><td>{usd(tax_m['net_biweekly'])}</td></tr>
          </tbody>
        </table>
      </div>
      <p style="margin-top:12px;">Live in a state with income tax (like CA, NY, or IL) or contribute to a 401(k)/HSA? Plug {usd(annual_40)} into our <a href="/calculators/paycheck-tax/">{TAX_YEAR} US Take-Home Paycheck Calculator</a> for your exact state and per-paycheck deductions.</p>
    </section>

    <section class="prose-section" aria-labelledby="pto-title">
      <h2 id="pto-title">How Unpaid Time Off &amp; Paid Holidays Affect ${rate}/Hour</h2>
      <p>Hourly employees and 1099 contractors who do not receive paid vacation or holidays earn less than the textbook 2,080-hour formula. Conversely, salaried employees who receive paid days off earn a higher effective rate per actual hour worked.</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Paid Weeks Worked / Year</th><th>Paid Hours</th><th>Annual Gross</th><th>Monthly Avg</th><th>Effective Paid-PTO Rate*</th></tr>
          </thead>
          <tbody>
            {"".join(pto_rows)}
          </tbody>
        </table>
      </div>
      <p style="margin-top:10px;font-size:0.88rem;color:var(--color-text-soft);">*Effective Paid-PTO Rate shows what a salaried worker earning {usd(annual_40)}/year effectively makes per working hour if those weeks off are paid.</p>
    </section>

    <section class="prose-section" aria-labelledby="budget-title">
      <h2 id="budget-title">Sample Monthly Budget on ${rate}/Hour (50/30/20 Rule)</h2>
      <p>Based on an estimated single-filer take-home pay of <strong>{usd(tax_s['net_monthly'])}/month</strong> (before state income tax), a 50/30/20 budget allocates:</p>
      <ul>
        <li><strong>Needs (50%): {usd(needs)}/month</strong> — rent or mortgage (ideally under {usd(annual_40 * 0.28 / 12)}/mo at 28% gross), groceries, utilities, health insurance, and minimum debt payments.</li>
        <li><strong>Wants (30%): {usd(wants)}/month</strong> — dining out, travel, streaming, hobbies, and discretionary spending.</li>
        <li><strong>Savings &amp; Debt Payoff (20%): {usd(saves)}/month</strong> — emergency fund, 401(k)/IRA investing, or extra debt principal.</li>
      </ul>
    </section>"""

    faqs = [
        (
            f"How much is ${rate} an hour per year?",
            f"At 40 hours per week for 52 paid weeks (2,080 hours), ${rate} an hour equals {usd(annual_40)} per year before taxes. Working 35 hours per week equals {usd(rate * 35 * 52)} per year, and 30 hours per week equals {usd(rate * 30 * 52)} per year.",
        ),
        (
            f"How much is ${rate} an hour after taxes in {TAX_YEAR}?",
            f"For a single filer working full-time ({usd(annual_40)}/year) in a 0% state-tax state, estimated {TAX_YEAR} federal income tax ({usd(tax_s['fed_tax'])}) plus FICA ({usd(tax_s['fica'])}) leaves about {usd(tax_s['net_annual'])}/year, or {usd(tax_s['net_monthly'])}/month ({usd(tax_s['net_biweekly'])} biweekly). State taxes will reduce net pay further.",
        ),
        (
            f"How much is ${rate} an hour biweekly before and after taxes?",
            f"Gross biweekly pay (80 hours) at ${rate}/hour is {usd(biweekly_40)}. After estimated {TAX_YEAR} federal income tax and FICA (single filer, no state tax), net biweekly take-home pay is roughly {usd(tax_s['net_biweekly'])}.",
        ),
        (
            f"What is the overtime rate for ${rate} an hour?",
            f"Under standard 1.5× US overtime rules, overtime on ${rate}/hour is {usd(rate * 1.5, 2)}/hour. Working 5 overtime hours every week adds {usd(5 * rate * 1.5 * 52)}/year in extra gross pay, bringing total annual pay to {usd(annual_40 + 5 * rate * 1.5 * 52)}.",
        ),
    ]

    siblings = [
        (f"/calculators/{r}-an-hour-is-how-much-a-year/", f"${r} an Hour Is How Much a Year?")
        for r in HOURLY_RATES
        if r != rate
    ]
    related = [
        ("/calculators/salary-to-hourly/", "Salary to Hourly & Overtime Converter"),
        ("/calculators/paycheck-tax/", f"{TAX_YEAR} US Take-Home Paycheck Calculator"),
        *siblings,
        ("/calculators/", "All 15 Financial & Business Calculators"),
    ]

    html_out = render_page(
        slug=slug,
        title=f"${rate} an Hour Is How Much a Year? ({TAX_YEAR} Gross & After-Tax Breakdown)",
        meta_desc=f"${rate} an hour equals {usd(annual_40)}/year full-time ({usd(monthly_40)}/mo, {usd(biweekly_40)} biweekly). See exact {TAX_YEAR} US federal & FICA take-home pay, 35h/30h tables, and PTO impact.",
        eyebrow=f"Hourly wage guide · {TAX_YEAR} US tax math · ${rate}/hr",
        h1=f"${rate} an Hour Is How Much a Year?",
        hero_sub=f"At 40 hours per week for 52 weeks, ${rate} an hour is {usd(annual_40)} per year gross — or roughly {usd(tax_s['net_annual'])}/year ({usd(tax_s['net_monthly'])}/month) after estimated {TAX_YEAR} federal income tax and FICA for a single filer.",
        parent_name="Salary to Hourly Converter",
        parent_url="/calculators/salary-to-hourly/",
        secondary_name=f"{TAX_YEAR} US Paycheck Calculator",
        secondary_url="/calculators/paycheck-tax/",
        kpis=[
            ("Annual Gross (40h/wk)", usd(annual_40), True),
            ("Monthly Gross", usd(monthly_40), False),
            ("Biweekly Gross (80h)", usd(biweekly_40), False),
            (f"Est. {TAX_YEAR} Net / Year (Single)", usd(tax_s["net_annual"]), True),
        ],
        body_sections_html=body,
        faqs=faqs,
        related_links=related,
    )
    return slug, f"${rate} an Hour Is How Much a Year? ({usd(annual_40)}/yr)", html_out


SALARIES_K = [50, 75, 100, 120, 150, 200]


def build_salary_tax_page(sal_k: int) -> tuple[str, str, str]:
    gross = sal_k * 1000.0
    slug = f"{sal_k}k-a-year-after-taxes"
    t_s = calc_us_taxes(gross, "single")
    t_m = calc_us_taxes(gross, "mfj")

    states = [
        ("TX", "Texas / Florida (0% State Tax)"),
        ("WA", "Washington (0% Wage Income Tax)"),
        ("IL", "Illinois (4.95% Flat Tax)"),
        ("NY", "New York State (Progressive, excl. NYC)"),
        ("CA", "California (Progressive State Tax)"),
    ]
    state_rows = []
    state_results = {}
    for code, label in states:
        res = calc_us_taxes(gross, "single", state_code=code)
        state_results[code] = res
        state_rows.append(
            f"<tr><td>{esc(label)}</td><td>{usd(res['state_tax'])}</td><td>{usd(res['total_tax'])}</td>"
            f"<td>{pct(res['eff_rate'])}</td><td><strong>{usd(res['net_annual'])}</strong></td>"
            f"<td>{usd(res['net_monthly'])}</td><td>{usd(res['net_biweekly'])}</td></tr>"
        )

    k401_rows = []
    for k_pct in [0.0, 0.06, 0.10, 0.15]:
        res = calc_us_taxes(gross, "single", k401_pct=k_pct)
        fed_saved = t_s["fed_tax"] - res["fed_tax"]
        k401_rows.append(
            f"<tr><td>{int(k_pct * 100)}% Traditional 401(k)</td><td>{usd(res['k401'])}</td>"
            f"<td>{usd(fed_saved)}</td><td>{usd(res['net_annual'])}</td><td>{usd(res['net_monthly'])}</td>"
            f"<td>{usd(res['net_biweekly'])}</td></tr>"
        )

    max_housing_28 = gross * 0.28 / 12.0
    hourly_equiv = gross / 2080.0

    body = f"""    <section class="prose-section" style="margin-top:16px;padding-top:20px;" aria-labelledby="fed-title">
      <h2 id="fed-title">{TAX_YEAR} Federal Income Tax &amp; FICA Breakdown on ${sal_k:,},000</h2>
      <p>On a <strong>${sal_k:,},000</strong> annual W-2 salary (equivalent to <strong>{usd(hourly_equiv, 2)}/hour</strong> at 40 hours/week), your {TAX_YEAR} federal tax bill depends on your filing status and standard deduction ({usd(STD_DED['single'])} Single; {usd(STD_DED['mfj'])} Married Filing Jointly). Social Security (6.2% up to the {usd(SS_CAP)} wage base) and Medicare (1.45% on all wages) apply on top of federal income tax.</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Line Item (0% State Tax Baseline)</th><th>Single Filer</th><th>Married Filing Jointly</th></tr>
          </thead>
          <tbody>
            <tr><td>Gross Annual Salary</td><td>{usd(gross)}</td><td>{usd(gross)}</td></tr>
            <tr><td>{TAX_YEAR} Standard Deduction</td><td>-{usd(t_s['std_ded'])}</td><td>-{usd(t_m['std_ded'])}</td></tr>
            <tr><td>Federal Taxable Income</td><td>{usd(t_s['fed_taxable'])}</td><td>{usd(t_m['fed_taxable'])}</td></tr>
            <tr><td>Federal Income Tax (Marginal Bracket)</td><td>{usd(t_s['fed_tax'])} ({t_s['marginal']}%)</td><td>{usd(t_m['fed_tax'])} ({t_m['marginal']}%)</td></tr>
            <tr><td>Social Security (6.2% up to {usd(SS_CAP)})</td><td>{usd(t_s['ss'])}</td><td>{usd(t_m['ss'])}</td></tr>
            <tr><td>Medicare (1.45%)</td><td>{usd(t_s['medicare'])}</td><td>{usd(t_m['medicare'])}</td></tr>
            <tr><td><strong>Total Federal + FICA Taxes</strong></td><td><strong>{usd(t_s['total_tax'])} ({pct(t_s['eff_rate'])})</strong></td><td><strong>{usd(t_m['total_tax'])} ({pct(t_m['eff_rate'])})</strong></td></tr>
            <tr><td><strong>Estimated Net Annual Take-Home</strong></td><td><strong>{usd(t_s['net_annual'])}</strong></td><td><strong>{usd(t_m['net_annual'])}</strong></td></tr>
            <tr><td>Net Monthly Take-Home</td><td>{usd(t_s['net_monthly'])}</td><td>{usd(t_m['net_monthly'])}</td></tr>
            <tr><td>Net Biweekly Paycheck (26/yr)</td><td>{usd(t_s['net_biweekly'])}</td><td>{usd(t_m['net_biweekly'])}</td></tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="prose-section" aria-labelledby="state-title">
      <h2 id="state-title">${sal_k:,},000 After Taxes Across 5 Major US States (Single Filer)</h2>
      <p>State income taxes can swing your annual take-home pay by <strong>{usd(state_results['TX']['net_annual'] - state_results['CA']['net_annual'])}/year</strong> on a ${sal_k:,},000 salary. Below is how your net paycheck compares across Texas/Florida, Washington, Illinois, New York State, and California in {TAX_YEAR}. State figures are simplified planning estimates:</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>State ({TAX_YEAR} Single Filer)</th><th>Est. State Tax</th><th>Total Tax</th><th>Eff. Total Rate</th><th>Net Annual</th><th>Net Monthly</th><th>Net Biweekly</th></tr>
          </thead>
          <tbody>
            {"".join(state_rows)}
          </tbody>
        </table>
      </div>
      <p style="margin-top:10px;font-size:0.88rem;color:var(--color-text-soft);">Note: New York City residents pay an additional ~3.08%–3.88% local city income tax; California W-2 workers also pay 1.1% CA SDI payroll withholding.</p>
    </section>

    <section class="prose-section" aria-labelledby="k401-title">
      <h2 id="k401-title">How Pre-Tax 401(k) Contributions Lower Taxes on ${sal_k:,},000</h2>
      <p>Contributing to a traditional 401(k) reduces your federal taxable income at your top marginal bracket ({t_s['marginal']}% Single), though FICA taxes still apply to gross wages. Here is the net paycheck impact for a single filer (0% state tax):</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>401(k) Deferral Rate</th><th>Annual 401(k) Saved</th><th>Federal Tax Saved</th><th>Net Annual Pay</th><th>Net Monthly</th><th>Net Biweekly</th></tr>
          </thead>
          <tbody>
            {"".join(k401_rows)}
          </tbody>
        </table>
      </div>
      <p style="margin-top:12px;">Want to see how fast investing 15% of ${sal_k:,},000 ({usd(gross * 0.15)}/year) grows toward financial independence? Model it in our <a href="/calculators/fire-retirement/">FIRE &amp; Early Retirement Calculator</a> or check housing affordability (~{usd(max_housing_28)}/month at the 28% gross rule) in our <a href="/calculators/debt-to-income/">Debt-to-Income Calculator</a>.</p>
    </section>"""

    faqs = [
        (
            f"How much is ${sal_k:,},000 a year after taxes in {TAX_YEAR}?",
            f"For a single filer with no state income tax (e.g., TX, FL, WA), ${sal_k:,},000 leaves about {usd(t_s['net_annual'])}/year ({usd(t_s['net_monthly'])}/month) after {usd(t_s['fed_tax'])} in federal income tax and {usd(t_s['fica'])} in FICA. In California, estimated net pay is around {usd(state_results['CA']['net_annual'])}/year.",
        ),
        (
            f"What tax bracket is ${sal_k:,},000 in for {TAX_YEAR}?",
            f"After the {usd(STD_DED['single'])} standard deduction, a single filer earning ${sal_k:,},000 has {usd(t_s['fed_taxable'])} in federal taxable income, placing them in the {t_s['marginal']}% marginal federal bracket. However, their effective federal + FICA tax rate is only {pct(t_s['eff_rate'])}.",
        ),
        (
            f"How much is a ${sal_k:,},000 salary biweekly after taxes?",
            f"Across 26 biweekly paychecks, a single filer earning ${sal_k:,},000 takes home approximately {usd(t_s['net_biweekly'])} per paycheck in a 0% state-tax state, {usd(state_results['IL']['net_biweekly'])} in Illinois, {usd(state_results['NY']['net_biweekly'])} in New York State, and {usd(state_results['CA']['net_biweekly'])} in California.",
        ),
        (
            f"How much rent or mortgage can I afford on ${sal_k:,},000 a year?",
            f"Under the standard 28% front-end housing guideline, a ${sal_k:,},000 gross salary supports up to {usd(max_housing_28)}/month in total housing costs (rent, or mortgage principal, interest, taxes, and insurance).",
        ),
    ]

    siblings = [
        (f"/calculators/{s}k-a-year-after-taxes/", f"${s}k a Year After Taxes ({TAX_YEAR})")
        for s in SALARIES_K
        if s != sal_k
    ]
    related = [
        ("/calculators/paycheck-tax/", f"{TAX_YEAR} US Take-Home Paycheck Calculator"),
        ("/calculators/fire-retirement/", "FIRE & Early Retirement Calculator"),
        ("/calculators/salary-to-hourly/", "Salary to Hourly Converter"),
        *siblings,
        ("/calculators/", "All 15 Financial & Business Calculators"),
    ]

    html_out = render_page(
        slug=slug,
        title=f"${sal_k}k a Year After Taxes ({TAX_YEAR}) — Federal, FICA & 5-State Breakdown",
        meta_desc=f"On ${sal_k:,},000 a year in {TAX_YEAR}, a single filer takes home ~{usd(t_s['net_annual'])}/yr ({usd(t_s['net_monthly'])}/mo) before state tax. Compare TX/FL, WA, IL, NY, and CA net paychecks.",
        eyebrow=f"{TAX_YEAR} US take-home salary · ${sal_k}k breakdown",
        h1=f"${sal_k}k a Year After Taxes ({TAX_YEAR} Breakdown)",
        hero_sub=f"A ${sal_k:,},000 salary leaves about {usd(t_s['net_annual'])}/year ({usd(t_s['net_monthly'])}/month, {usd(t_s['net_biweekly'])} biweekly) for a single filer in a 0% state-tax state — an effective federal + FICA tax rate of {pct(t_s['eff_rate'])} ({t_s['marginal']}% marginal bracket).",
        parent_name="US Take-Home Paycheck Calculator",
        parent_url="/calculators/paycheck-tax/",
        secondary_name="FIRE & Early Retirement Calculator",
        secondary_url="/calculators/fire-retirement/",
        kpis=[
            ("Net Annual (Single, 0% State)", usd(t_s["net_annual"]), True),
            ("Net Monthly Take-Home", usd(t_s["net_monthly"]), False),
            ("Net Biweekly Paycheck", usd(t_s["net_biweekly"]), False),
            ("Effective Fed + FICA Rate", pct(t_s["eff_rate"]), True),
        ],
        body_sections_html=body,
        faqs=faqs,
        related_links=related,
    )
    return slug, f"${sal_k}k a Year After Taxes ({usd(t_s['net_annual'])}/yr net)", html_out


MORTGAGES_K = [300, 400, 500, 600]


def build_mortgage_page(loan_k: int) -> tuple[str, str, str]:
    principal = loan_k * 1000.0
    slug = f"{loan_k}k-mortgage-monthly-payment"

    base30 = simulate_mortgage(principal, 6.5, 30, 0.0)
    base15 = simulate_mortgage(principal, 6.5, 15, 0.0)

    rate_rows = []
    for r in [5.5, 6.0, 6.5, 7.0, 7.5]:
        m30 = simulate_mortgage(principal, r, 30)
        m15 = simulate_mortgage(principal, r, 15)
        rate_rows.append(
            f"<tr><td>{r:.1f}%</td><td><strong>{usd(m30['base_pmt'])}/mo</strong></td><td>{usd(m30['total_interest'])}</td>"
            f"<td><strong>{usd(m15['base_pmt'])}/mo</strong></td><td>{usd(m15['total_interest'])}</td>"
            f"<td>{usd(m30['total_interest'] - m15['total_interest'])}</td></tr>"
        )

    extra_rows = []
    extra_map = {}
    for ex in [0, 100, 200, 300, 500]:
        sim = simulate_mortgage(principal, 6.5, 30, float(ex))
        extra_map[ex] = sim
        saved_int = base30["total_interest"] - sim["total_interest"]
        saved_mo = base30["months"] - sim["months"]
        saved_str = f"{saved_mo // 12} yr {saved_mo % 12} mo" if saved_mo else "Baseline"
        extra_rows.append(
            f"<tr><td>+{usd(ex)}/mo</td><td>{usd(sim['total_monthly'])}/mo</td><td>{sim['years_str']}</td>"
            f"<td>{saved_str}</td><td>{usd(sim['total_interest'])}</td><td><strong>{usd(saved_int)}</strong></td></tr>"
        )

    est_home_price = principal / 0.80
    est_prop_tax_mo = (est_home_price * 0.011) / 12.0
    est_ins_mo = (est_home_price * 0.0045) / 12.0
    est_piti = base30["base_pmt"] + est_prop_tax_mo + est_ins_mo
    income_needed_28 = (est_piti / 0.28) * 12.0

    body = f"""    <section class="prose-section" style="margin-top:16px;padding-top:20px;" aria-labelledby="rate-title">
      <h2 id="rate-title">${loan_k:,},000 Mortgage Monthly Payment: 30-Year vs 15-Year by Interest Rate</h2>
      <p>The monthly principal and interest (P&amp;I) payment on a <strong>${loan_k:,},000 mortgage</strong> depends heavily on your interest rate and loan term. At <strong>6.5% APR</strong>, a 30-year fixed mortgage costs <strong>{usd(base30['base_pmt'])}/month</strong> in P&amp;I, while a 15-year loan costs <strong>{usd(base15['base_pmt'])}/month</strong> — saving <strong>{usd(base30['total_interest'] - base15['total_interest'])}</strong> in lifetime interest.</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Interest Rate</th><th>30-Yr Monthly P&amp;I</th><th>30-Yr Total Interest</th><th>15-Yr Monthly P&amp;I</th><th>15-Yr Total Interest</th><th>15-Yr Interest Saved</th></tr>
          </thead>
          <tbody>
            {"".join(rate_rows)}
          </tbody>
        </table>
      </div>
    </section>

    <section class="prose-section" aria-labelledby="extra-title">
      <h2 id="extra-title">Extra Monthly Principal Savings on a ${loan_k:,},000 Mortgage (30-Yr @ 6.5%)</h2>
      <p>Even small extra principal payments dramatically cut lifetime interest because they reduce the balance compounding every month. Adding <strong>+$200/month</strong> saves <strong>{usd(base30['total_interest'] - extra_map[200]['total_interest'])}</strong>, and adding <strong>+$500/month</strong> saves <strong>{usd(base30['total_interest'] - extra_map[500]['total_interest'])}</strong> on a ${loan_k:,},000 loan at 6.5%:</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Extra Principal / Mo</th><th>Total Monthly P&amp;I</th><th>Payoff Time</th><th>Time Saved</th><th>Total Interest Paid</th><th>Interest Saved</th></tr>
          </thead>
          <tbody>
            {"".join(extra_rows)}
          </tbody>
        </table>
      </div>
    </section>

    <section class="prose-section" aria-labelledby="piti-title">
      <h2 id="piti-title">Full Monthly Payment (PITI) &amp; Income Needed for a ${loan_k:,},000 Loan</h2>
      <p>Principal and interest are only part of your monthly housing bill. Assuming 20% down on an estimated {usd(est_home_price)} home (avoiding PMI), here is a realistic PITI estimate at 6.5% APR:</p>
      <ul>
        <li><strong>Principal &amp; Interest (30-yr @ 6.5%):</strong> {usd(base30['base_pmt'])}/month</li>
        <li><strong>Estimated Property Tax (~1.1%/yr):</strong> ~{usd(est_prop_tax_mo)}/month (varies widely by county)</li>
        <li><strong>Estimated Homeowners Insurance (~0.45%/yr):</strong> ~{usd(est_ins_mo)}/month</li>
        <li><strong>Estimated Total PITI:</strong> <strong>~{usd(est_piti)}/month</strong> (add $150–$350/mo for PMI if putting less than 20% down)</li>
        <li><strong>Recommended Gross Household Income (28% Rule):</strong> <strong>~{usd(income_needed_28)}/year</strong></li>
      </ul>
      <p>Check whether your total monthly debts qualify under lender front-end (28%) and back-end (36%–43%) underwriting limits in our <a href="/calculators/debt-to-income/">Debt-to-Income (DTI) Calculator</a>.</p>
    </section>"""

    faqs = [
        (
            f"What is the monthly payment on a ${loan_k:,},000 mortgage?",
            f"At 6.5% interest, a 30-year fixed ${loan_k:,},000 mortgage costs {usd(base30['base_pmt'])}/month for principal and interest (P&I). At 6.0% it is {usd(mortgage_pmt(principal, 6.0, 30))}/month, and at 7.0% it is {usd(mortgage_pmt(principal, 7.0, 30))}/month. Property taxes and insurance add roughly {usd(est_prop_tax_mo + est_ins_mo)}/month.",
        ),
        (
            f"How much income do I need for a ${loan_k:,},000 mortgage?",
            f"Using the standard 28% housing-to-income guideline and an estimated {usd(est_piti)}/month PITI payment at 6.5%, most lenders look for a gross household income of roughly {usd(income_needed_28)}/year, assuming low other monthly debts.",
        ),
        (
            f"How much does paying an extra $500 a month save on a ${loan_k:,},000 mortgage?",
            f"On a 30-year ${loan_k:,},000 loan at 6.5%, paying an extra $500/month toward principal cuts total interest by {usd(base30['total_interest'] - extra_map[500]['total_interest'])} and pays off the mortgage in {extra_map[500]['years_str']} instead of 30 years.",
        ),
        (
            f"How much total interest do you pay on a ${loan_k:,},000 30-year mortgage?",
            f"At 6.5% APR over 30 full years with no extra payments, total interest on a ${loan_k:,},000 mortgage is {usd(base30['total_interest'])}, for a combined total repayment of {usd(base30['total_paid'])}. Choosing a 15-year term at 6.5% cuts total interest to {usd(base15['total_interest'])}.",
        ),
    ]

    siblings = [
        (f"/calculators/{m}k-mortgage-monthly-payment/", f"${m}k Mortgage Monthly Payment")
        for m in MORTGAGES_K
        if m != loan_k
    ]
    related = [
        ("/calculators/mortgage-payoff/", "Mortgage Payoff & Extra Payment Calculator"),
        ("/calculators/debt-to-income/", "Debt-to-Income (DTI) Ratio Calculator"),
        *siblings,
        ("/calculators/", "All 15 Financial & Business Calculators"),
    ]

    html_out = render_page(
        slug=slug,
        title=f"${loan_k}k Mortgage Monthly Payment (15-Yr vs 30-Yr & Extra Payment Savings)",
        meta_desc=f"A ${loan_k:,},000 30-year mortgage at 6.5% costs {usd(base30['base_pmt'])}/mo P&I. Compare 5.5%–7.5% rates, 15-yr vs 30-yr interest, and exact +$200/+$500 extra payment savings.",
        eyebrow=f"Mortgage payment guide · ${loan_k}k loan math",
        h1=f"${loan_k}k Mortgage Monthly Payment & Payoff Breakdown",
        hero_sub=f"At 6.5% APR, a ${loan_k:,},000 30-year mortgage costs {usd(base30['base_pmt'])}/month in principal and interest ({usd(base15['base_pmt'])}/month on a 15-year term). See exact rate tables, PITI estimates, and extra-principal payoff savings.",
        parent_name="Mortgage Payoff Calculator",
        parent_url="/calculators/mortgage-payoff/",
        secondary_name="Debt-to-Income (DTI) Calculator",
        secondary_url="/calculators/debt-to-income/",
        kpis=[
            ("30-Yr Monthly P&I @ 6.5%", f"{usd(base30['base_pmt'])}/mo", True),
            ("15-Yr Monthly P&I @ 6.5%", f"{usd(base15['base_pmt'])}/mo", False),
            ("30-Yr Total Interest @ 6.5%", usd(base30["total_interest"]), False),
            ("+$500/mo Extra Saves", usd(base30["total_interest"] - extra_map[500]["total_interest"]), True),
        ],
        body_sections_html=body,
        faqs=faqs,
        related_links=related,
    )
    return slug, f"${loan_k}k Mortgage Monthly Payment ({usd(base30['base_pmt'])}/mo @ 6.5%)", html_out


def build_invest_page(
    *,
    slug: str,
    short_label: str,
    title: str,
    h1: str,
    principal: float,
    monthly: float,
    years_focus: int = 20,
) -> tuple[str, str, str]:
    total_contrib_20 = principal + monthly * 12 * years_focus
    fv_8 = compound_fv(principal, monthly, 8.0, years_focus)
    real_8 = inflation_adjust(fv_8, years_focus, 3.0)
    growth_8 = fv_8 - total_contrib_20
    inc_4pct_8 = (fv_8 * 0.04) / 12.0

    rate_rows = []
    for r in [5.0, 7.0, 8.0, 10.0]:
        vals = [compound_fv(principal, monthly, r, y) for y in (10, 15, 20, 30)]
        rate_rows.append(
            f"<tr><td>{r:.0f}% Annual Return</td><td>{usd(vals[0])}</td><td>{usd(vals[1])}</td>"
            f"<td><strong>{usd(vals[2])}</strong></td><td>{usd(vals[3])}</td></tr>"
        )

    real_rows = []
    for r in [5.0, 7.0, 8.0, 10.0]:
        nom = compound_fv(principal, monthly, r, 20)
        real_v = inflation_adjust(nom, 20, 3.0)
        gain = nom - total_contrib_20
        m4 = (nom * 0.04) / 12.0
        m4_real = (real_v * 0.04) / 12.0
        real_rows.append(
            f"<tr><td>{r:.0f}%</td><td>{usd(nom)}</td><td>{usd(gain)}</td>"
            f"<td>{usd(real_v)}</td><td>{usd(m4)}/mo</td><td>{usd(m4_real)}/mo</td></tr>"
        )

    mile_rows = []
    for y in [5, 10, 15, 20, 25, 30]:
        contrib = principal + monthly * 12 * y
        val = compound_fv(principal, monthly, 8.0, y)
        gain = val - contrib
        gain_share = (gain / val * 100.0) if val > 0 else 0.0
        mile_rows.append(
            f"<tr><td>Year {y}</td><td>{usd(contrib)}</td><td>{usd(gain)}</td>"
            f"<td><strong>{usd(val)}</strong></td><td>{pct(gain_share)}</td></tr>"
        )

    desc_phrase = (
        f"a {usd(principal)} lump sum"
        if monthly == 0
        else f"{usd(monthly)}/month ({usd(monthly * 12)}/year)"
    )

    body = f"""    <section class="prose-section" style="margin-top:16px;padding-top:20px;" aria-labelledby="growth-title">
      <h2 id="growth-title">{esc(short_label)}: Compound Growth by Return Rate &amp; Time Horizon</h2>
      <p>Investing <strong>{desc_phrase}</strong> with monthly compounding grows to <strong>{usd(fv_8)}</strong> after 20 years at an 8% average annual return — including <strong>{usd(growth_8)}</strong> in compound investment gains on top of your {usd(total_contrib_20)} total contributions.</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Annual Return (Monthly Comp.)</th><th>10 Years</th><th>15 Years</th><th>20 Years</th><th>30 Years</th></tr>
          </thead>
          <tbody>
            {"".join(rate_rows)}
          </tbody>
        </table>
      </div>
    </section>

    <section class="prose-section" aria-labelledby="real-title">
      <h2 id="real-title">Inflation-Adjusted Value (3% CPI) &amp; 4% Rule Retirement Income at Year 20</h2>
      <p>Nominal balances overstate future purchasing power because inflation erodes each dollar over 20 years. The table below shows both nominal balances and real purchasing power in today's dollars (assuming 3% annual inflation), plus sustainable monthly withdrawals under the 4% rule:</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Return</th><th>20-Yr Nominal</th><th>Compound Gains</th><th>Today's Dollars (3% CPI)</th><th>4% Rule / Mo (Nominal)</th><th>4% Rule / Mo (Real)</th></tr>
          </thead>
          <tbody>
            {"".join(real_rows)}
          </tbody>
        </table>
      </div>
    </section>

    <section class="prose-section" aria-labelledby="mile-title">
      <h2 id="mile-title">Year-by-Year Compounding Milestones at 8% Annual Return</h2>
      <p>Notice how compounding accelerates in later years: by Year 20, investment earnings account for <strong>{pct(growth_8 / fv_8 * 100)}</strong> of your entire portfolio balance, and extending to Year 30 multiplies the balance to <strong>{usd(compound_fv(principal, monthly, 8.0, 30))}</strong>.</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Milestone</th><th>Total Contributed</th><th>Compound Gains</th><th>Portfolio Balance (8%)</th><th>Gains Share</th></tr>
          </thead>
          <tbody>
            {"".join(mile_rows)}
          </tbody>
        </table>
      </div>
    </section>"""

    fv_7 = compound_fv(principal, monthly, 7.0, 20)
    fv_10 = compound_fv(principal, monthly, 10.0, 20)
    faqs = [
        (
            f"How much is {short_label.lower()} worth at 7%, 8%, and 10%?",
            f"With monthly compounding over 20 years, {desc_phrase} grows to {usd(fv_7)} at 7%, {usd(fv_8)} at 8%, and {usd(fv_10)} at 10% average annual return.",
        ),
        (
            f"What is the inflation-adjusted value of {short_label.lower()}?",
            f"At an 8% nominal return and 3% average annual inflation, the {usd(fv_8)} nominal balance after 20 years equals roughly {usd(real_8)} in today's purchasing power.",
        ),
        (
            f"How much monthly retirement income can {short_label.lower()} generate?",
            f"Using the 4% safe withdrawal rule, a {usd(fv_8)} balance at Year 20 (8% return) supports roughly {usd(inc_4pct_8)}/month in nominal withdrawals, or {usd((real_8 * 0.04) / 12)}/month in today's dollars.",
        ),
        (
            "What happens if I stay invested for 30 years instead of 20?",
            f"Extending the horizon from 20 to 30 years at 8% increases the balance from {usd(fv_8)} to {usd(compound_fv(principal, monthly, 8.0, 30))} — demonstrating why starting early has a larger impact than chasing slightly higher returns.",
        ),
    ]

    all_c4 = [
        ("/calculators/100k-invested-for-20-years/", "$100k Invested for 20 Years"),
        ("/calculators/500-a-month-invested-for-20-years/", "$500 a Month Invested for 20 Years"),
        ("/calculators/1000-a-month-invested-for-20-years/", "$1,000 a Month Invested for 20 Years"),
        ("/calculators/how-much-to-retire-with-5000-a-month/", "How Much to Retire with $5,000 a Month?"),
    ]
    related = [
        ("/calculators/compound-interest/", "Compound Interest & Growth Calculator"),
        ("/calculators/fire-retirement/", "FIRE & Early Retirement Calculator"),
        *[x for x in all_c4 if x[0] != f"/calculators/{slug}/"],
        ("/calculators/", "All 15 Financial & Business Calculators"),
    ]

    html_out = render_page(
        slug=slug,
        title=title,
        meta_desc=f"{short_label} grows to {usd(fv_7)} at 7%, {usd(fv_8)} at 8%, and {usd(fv_10)} at 10% (monthly compounding). See 10–30 year tables, 3% inflation-adjusted value, and 4% rule income.",
        eyebrow="Compound interest guide · 20-year growth math",
        h1=h1,
        hero_sub=f"With monthly compounding over 20 years, {desc_phrase} grows to {usd(fv_8)} at an 8% annual return ({usd(real_8)} in today's dollars after 3% inflation). Compare 5%–10% returns, 30-year milestones, and 4% rule income below.",
        parent_name="Compound Interest Calculator",
        parent_url="/calculators/compound-interest/",
        secondary_name="FIRE & Early Retirement Calculator",
        secondary_url="/calculators/fire-retirement/",
        kpis=[
            ("20-Yr Value @ 8% Return", usd(fv_8), True),
            ("Total Contributed", usd(total_contrib_20), False),
            ("Compound Gains Earned", usd(growth_8), False),
            ("Real Value (3% Inflation)", usd(real_8), True),
        ],
        body_sections_html=body,
        faqs=faqs,
        related_links=related,
    )
    return slug, f"{short_label} ({usd(fv_8)} @ 8%)", html_out


def build_retire_5k_page() -> tuple[str, str, str]:
    slug = "how-much-to-retire-with-5000-a-month"
    annual_need = 60000.0
    target_4 = annual_need / 0.04
    target_35 = annual_need / 0.035
    m_save_20_8 = monthly_needed_for_target(target_4, 0.0, 8.0, 20)

    swr_rows = []
    for swr, note in [
        (3.0, "Ultra-conservative (40+ yr early retirement)"),
        (3.5, "Conservative (35–40 yr FIRE horizon)"),
        (4.0, "Classic 4% Rule (30-yr retirement baseline)"),
        (4.5, "Moderate (shorter horizon or flexible spending)"),
        (5.0, "Higher withdrawal (with pension/Social Security buffer)"),
    ]:
        pre_tax_port = annual_need / (swr / 100.0)
        after_tax_port = (annual_need / 0.85) / (swr / 100.0)
        swr_rows.append(
            f"<tr><td>{swr:.1f}% ({esc(note)})</td><td><strong>{usd(pre_tax_port)}</strong></td>"
            f"<td>{usd(after_tax_port)}</td></tr>"
        )

    save_rows = []
    for r in [5.0, 7.0, 8.0, 10.0]:
        m10 = monthly_needed_for_target(target_4, 0.0, r, 10)
        m15 = monthly_needed_for_target(target_4, 0.0, r, 15)
        m20 = monthly_needed_for_target(target_4, 0.0, r, 20)
        m30 = monthly_needed_for_target(target_4, 0.0, r, 30)
        save_rows.append(
            f"<tr><td>{r:.0f}% Annual Return</td><td>{usd(m10)}/mo</td><td>{usd(m15)}/mo</td>"
            f"<td><strong>{usd(m20)}/mo</strong></td><td>{usd(m30)}/mo</td></tr>"
        )

    ss_rows = []
    for ss_mo in [0, 1500, 2000, 2500]:
        gap_mo = max(0.0, 5000.0 - ss_mo)
        gap_yr = gap_mo * 12.0
        port_4 = gap_yr / 0.04
        port_35 = gap_yr / 0.035
        ss_rows.append(
            f"<tr><td>{usd(ss_mo)}/mo</td><td>{usd(gap_mo)}/mo ({usd(gap_yr)}/yr)</td>"
            f"<td><strong>{usd(port_4)}</strong></td><td>{usd(port_35)}</td></tr>"
        )

    body = f"""    <section class="prose-section" style="margin-top:16px;padding-top:20px;" aria-labelledby="swr-title">
      <h2 id="swr-title">Portfolio Size Needed to Generate $5,000/Month ($60,000/Year)</h2>
      <p>To withdraw <strong>$5,000 per month ($60,000/year)</strong> indefinitely using the classic <strong>4% safe withdrawal rule</strong>, you need a target nest egg of <strong>$1,500,000</strong>. If you plan to retire early (35–40+ year horizon), using a more conservative <strong>3.5% withdrawal rate</strong> raises the target to <strong>{usd(target_35)}</strong>.</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Safe Withdrawal Rate (SWR)</th><th>Portfolio Needed ($60k Gross)</th><th>With 15% Tax Buffer ($70.6k Gross)</th></tr>
          </thead>
          <tbody>
            {"".join(swr_rows)}
          </tbody>
        </table>
      </div>
    </section>

    <section class="prose-section" aria-labelledby="save-title">
      <h2 id="save-title">Monthly Investment Required to Reach $1,500,000 (Starting from $0)</h2>
      <p>How much you need to invest each month depends on your time horizon and average annual return (monthly compounding). Starting from $0 at an 8% annual return requires <strong>{usd(m_save_20_8)}/month</strong> over 20 years — or only <strong>{usd(monthly_needed_for_target(target_4, 0.0, 8.0, 30))}/month</strong> over 30 years:</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Expected Annual Return</th><th>10 Years</th><th>15 Years</th><th>20 Years</th><th>30 Years</th></tr>
          </thead>
          <tbody>
            {"".join(save_rows)}
          </tbody>
        </table>
      </div>
      <p style="margin-top:12px;">Already have $100,000 invested? At 8% over 20 years, that $100k grows to <strong>{usd(compound_fv(100000, 0, 8.0, 20))}</strong> on its own, dropping your required monthly savings from {usd(m_save_20_8)}/mo to <strong>{usd(monthly_needed_for_target(target_4, 100000.0, 8.0, 20))}/month</strong>.</p>
    </section>

    <section class="prose-section" aria-labelledby="ss-title">
      <h2 id="ss-title">How Social Security Reduces Your Required Nest Egg</h2>
      <p>Every $1,000/month in guaranteed Social Security or pension income reduces your required portfolio by <strong>$300,000</strong> under the 4% rule. Here is what you need saved if Social Security covers part of your $5,000/month goal:</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Monthly Social Security</th><th>Portfolio Income Needed</th><th>Nest Egg @ 4% Rule</th><th>Nest Egg @ 3.5% Rule</th></tr>
          </thead>
          <tbody>
            {"".join(ss_rows)}
          </tbody>
        </table>
      </div>
    </section>"""

    faqs = [
        (
            "How much money do I need to retire with $5,000 a month?",
            f"Under the 4% safe withdrawal rule, $5,000/month ($60,000/year) requires $1,500,000 invested. If you want $5,000/month after a ~15% effective tax rate, target roughly {usd((annual_need / 0.85) / 0.04)}, or {usd(target_35)} at a conservative 3.5% rate.",
        ),
        (
            "How much do I need to save per month to reach $1.5 million in 20 years?",
            f"Starting from $0 with an 8% average annual return, you need to invest {usd(m_save_20_8)}/month for 20 years. At 7% it is {usd(monthly_needed_for_target(target_4, 0.0, 7.0, 20))}/month, and over 30 years at 8% it drops to {usd(monthly_needed_for_target(target_4, 0.0, 8.0, 30))}/month.",
        ),
        (
            "Can I retire on $1,000,000 and spend $5,000 a month?",
            "Without other income, $5,000/month ($60,000/year) is a 6% withdrawal rate on $1,000,000, which carries a high risk of running out over a 30-year retirement. However, if Social Security pays $2,000/month, your portfolio only needs to cover $3,000/month ($36,000/year), which requires just $900,000 at 4%.",
        ),
        (
            "Does the $1.5 million target account for inflation?",
            "The 4% rule adjusts your $5,000/month withdrawal upward for inflation every year after you retire. If you are still 15–20 years away from retiring, use real (inflation-adjusted) return rates like 5%–7% in our FIRE Calculator so your target is expressed in today's dollars.",
        ),
    ]

    related = [
        ("/calculators/fire-retirement/", "FIRE & Early Retirement Calculator"),
        ("/calculators/compound-interest/", "Compound Interest & Growth Calculator"),
        ("/calculators/100k-invested-for-20-years/", "$100k Invested for 20 Years"),
        ("/calculators/500-a-month-invested-for-20-years/", "$500 a Month Invested for 20 Years"),
        ("/calculators/1000-a-month-invested-for-20-years/", "$1,000 a Month Invested for 20 Years"),
        ("/calculators/", "All 15 Financial & Business Calculators"),
    ]

    html_out = render_page(
        slug=slug,
        title="How Much Do You Need to Retire with $5,000 a Month? (4% Rule & Savings Math)",
        meta_desc=f"Retiring on $5,000/month ($60,000/yr) requires $1,500,000 under the 4% rule ({usd(target_35)} at 3.5%). See exact monthly savings tables, tax buffers, and Social Security offsets.",
        eyebrow="Retirement planning guide · $5,000/month FIRE math",
        h1="How Much Do You Need to Retire with $5,000 a Month?",
        hero_sub=f"Under the 4% safe withdrawal rule, generating $5,000/month ($60,000/year) requires a $1,500,000 portfolio — or less if Social Security covers part of your spending. Explore withdrawal rates, tax buffers, and monthly savings targets below.",
        parent_name="FIRE & Early Retirement Calculator",
        parent_url="/calculators/fire-retirement/",
        secondary_name="Compound Interest Calculator",
        secondary_url="/calculators/compound-interest/",
        kpis=[
            ("Target @ 4% Rule", "$1,500,000", True),
            ("Conservative @ 3.5% Rule", usd(target_35), False),
            ("Annual Spending Goal", "$60,000/yr", False),
            ("Monthly Savings (20 Yr @ 8%)", f"{usd(m_save_20_8)}/mo", True),
        ],
        body_sections_html=body,
        faqs=faqs,
        related_links=related,
    )
    return slug, "How Much to Retire with $5,000 a Month? ($1.5M @ 4% Rule)", html_out


def upsert_marked_block(filepath: Path, marker_name: str, block_html: str, anchor_pattern: str) -> None:
    text = filepath.read_text(encoding="utf-8")
    start_tag = f"<!-- {marker_name}_START -->"
    end_tag = f"<!-- {marker_name}_END -->"
    wrapped = f"{start_tag}\n{block_html}\n{end_tag}"
    if start_tag in text and end_tag in text:
        new_text = re.sub(
            re.escape(start_tag) + r".*?" + re.escape(end_tag),
            lambda _m: wrapped,
            text,
            flags=re.DOTALL,
        )
    else:
        match = re.search(anchor_pattern, text)
        if not match:
            raise RuntimeError(f"Could not find anchor {anchor_pattern!r} in {filepath}")
        idx = match.start()
        new_text = text[:idx] + wrapped + "\n    " + text[idx:]
    filepath.write_text(new_text, encoding="utf-8")


def update_sitemap(new_slugs: list[str], touch_urls: list[str] | None = None) -> int:
    smap_path = ROOT / "sitemap.xml"
    text = smap_path.read_text(encoding="utf-8")

    entries: dict[str, tuple[str, str]] = {}
    for m in re.finditer(
        r"<url><loc>([^<]+)</loc><lastmod>([^<]+)</lastmod><priority>([^<]+)</priority></url>",
        text,
    ):
        entries[m.group(1)] = (m.group(2), m.group(3))

    touched = set(touch_urls or [])
    for slug in new_slugs:
        url = f"{SITE_URL}/calculators/{slug}/"
        prev = entries.get(url, (LASTMOD, "0.8"))
        entries[url] = (LASTMOD if (not touch_urls or url in touched or url not in entries) else prev[0], prev[1] if url in entries else "0.8")
        if touch_urls is None:
            entries[url] = (LASTMOD, entries[url][1])

    for url in touched:
        if url in entries:
            entries[url] = (LASTMOD, entries[url][1])

    sorted_urls = sorted(entries.keys(), key=lambda u: ("" if u == f"{SITE_URL}/" else u))
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for u in sorted_urls:
        lastmod, priority = entries[u]
        lines.append(f"  <url><loc>{u}</loc><lastmod>{lastmod}</lastmod><priority>{priority}</priority></url>")
    lines.append("</urlset>\n")
    smap_path.write_text("\n".join(lines), encoding="utf-8")
    return len(sorted_urls)


def update_llms_txt(clusters: dict[str, list[tuple[str, str]]]) -> None:
    llms_path = ROOT / "llms.txt"
    text = llms_path.read_text(encoding="utf-8")
    marker_start = "## High-Intent Financial Breakdown Guides"
    marker_next = "## Core Utility Suites"

    lines = [
        marker_start,
        f"Pre-computed {TAX_YEAR} US tax, hourly wage, mortgage payoff, and compound growth breakdowns linked to our interactive calculators:",
    ]
    for cluster_name, items in clusters.items():
        sample_links = ", ".join(f"[{lbl}]({SITE_URL}/calculators/{slug}/)" for slug, lbl in items)
        lines.append(f"- **{cluster_name}:** {sample_links}")
    section = "\n".join(lines) + "\n\n"

    if marker_start in text and marker_next in text:
        new_text = re.sub(
            re.escape(marker_start) + r".*?" + re.escape(marker_next),
            lambda _m: section + marker_next,
            text,
            flags=re.DOTALL,
        )
    elif marker_next in text:
        new_text = text.replace(marker_next, section + marker_next, 1)
    else:
        new_text = text.rstrip() + "\n\n" + section
    llms_path.write_text(new_text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tax-only", action="store_true", help="Regenerate only hourly and salary tax guides.")
    args = parser.parse_args()

    clusters: dict[str, list[tuple[str, str]]] = {
        "Hourly-to-Salary Guides": [],
        f"US Salary After Taxes ({TAX_YEAR})": [],
        "Mortgage Payment & Extra Principal": [],
        "Compound Interest & Retirement": [],
    }
    all_slugs: list[str] = []

    def write_guide(cluster: str, slug: str, label: str, html_content: str) -> None:
        out_dir = CALC_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(html_content, encoding="utf-8")
        clusters[cluster].append((slug, label))
        all_slugs.append(slug)

    for r in HOURLY_RATES:
        slug, label, page_html = build_hourly_page(r)
        write_guide("Hourly-to-Salary Guides", slug, label, page_html)

    for s in SALARIES_K:
        slug, label, page_html = build_salary_tax_page(s)
        write_guide(f"US Salary After Taxes ({TAX_YEAR})", slug, label, page_html)

    if args.tax_only:
        # Keep existing non-tax guide labels so hub/llms updates stay complete.
        for m in MORTGAGES_K:
            slug = f"{m}k-mortgage-monthly-payment"
            clusters["Mortgage Payment & Extra Principal"].append(
                (slug, f"${m}k Mortgage Monthly Payment")
            )
        for slug, label in [
            ("100k-invested-for-20-years", "$100k Invested for 20 Years ($492,680 @ 8%)"),
            ("500-a-month-invested-for-20-years", "$500 a Month Invested for 20 Years ($294,510 @ 8%)"),
            ("1000-a-month-invested-for-20-years", "$1,000 a Month Invested for 20 Years ($589,020 @ 8%)"),
            ("how-much-to-retire-with-5000-a-month", "How Much to Retire with $5,000 a Month? ($1.5M @ 4% Rule)"),
        ]:
            clusters["Compound Interest & Retirement"].append((slug, label))
        # Preserve the current mortgage link labels from the live pages.
        mortgage_labels = {
            300: "$300k Mortgage Monthly Payment ($1,896/mo @ 6.5%)",
            400: "$400k Mortgage Monthly Payment ($2,528/mo @ 6.5%)",
            500: "$500k Mortgage Monthly Payment ($3,160/mo @ 6.5%)",
            600: "$600k Mortgage Monthly Payment ($3,792/mo @ 6.5%)",
        }
        clusters["Mortgage Payment & Extra Principal"] = [
            (f"{m}k-mortgage-monthly-payment", mortgage_labels[m]) for m in MORTGAGES_K
        ]
    else:
        for m in MORTGAGES_K:
            slug, label, page_html = build_mortgage_page(m)
            write_guide("Mortgage Payment & Extra Principal", slug, label, page_html)

    if not args.tax_only:
        for cfg in [
            dict(
                slug="100k-invested-for-20-years",
                short_label="$100k Invested for 20 Years",
                title="$100k Invested for 20 Years — Exact Compound Growth & Real Value",
                h1="$100k Invested for 20 Years: How Much Will It Grow?",
                principal=100000.0,
                monthly=0.0,
            ),
            dict(
                slug="500-a-month-invested-for-20-years",
                short_label="$500 a Month Invested for 20 Years",
                title="$500 a Month Invested for 20 Years — Compound Growth & 4% Rule Math",
                h1="$500 a Month Invested for 20 Years: Exact Growth Breakdown",
                principal=0.0,
                monthly=500.0,
            ),
            dict(
                slug="1000-a-month-invested-for-20-years",
                short_label="$1,000 a Month Invested for 20 Years",
                title="$1,000 a Month Invested for 20 Years — Exact Compound Growth & Real Value",
                h1="$1,000 a Month Invested for 20 Years: Exact Growth Breakdown",
                principal=0.0,
                monthly=1000.0,
            ),
        ]:
            slug, label, page_html = build_invest_page(**cfg)
            write_guide("Compound Interest & Retirement", slug, label, page_html)

        slug, label, page_html = build_retire_5k_page()
        write_guide("Compound Interest & Retirement", slug, label, page_html)

    hub_groups = []
    for cname, items in clusters.items():
        links_html = "\n".join(
            f'          <a href="/calculators/{slug}/">{esc(lbl)}</a>' for slug, lbl in items
        )
        hub_groups.append(
            f'      <h3 style="margin-top:20px;">{esc(cname)}</h3>\n'
            f'      <div class="guides-list" style="margin-top:8px;">\n{links_html}\n      </div>'
        )
    hub_section = (
        '<section class="prose-section" aria-labelledby="popular-guides-title">\n'
        '      <h2 id="popular-guides-title">Popular Guides &amp; Salary/Mortgage Breakdowns</h2>\n'
        f'      <p>Jump straight to pre-computed {TAX_YEAR} US tax tables, hourly-to-salary conversions, mortgage amortization comparisons, and 20-year compound growth breakdowns:</p>\n'
        + "\n".join(hub_groups)
        + "\n    </section>"
    )
    upsert_marked_block(
        CALC_DIR / "index.html",
        "LONGTAIL_GUIDES",
        hub_section,
        r'<section class="prose-section" aria-labelledby="faq-title">',
    )

    parent_map: dict[str, tuple[str, list[tuple[str, str]]]] = {
        "salary-to-hourly": ("Popular Hourly-to-Salary Guides", clusters["Hourly-to-Salary Guides"]),
        "paycheck-tax": (f"Popular {TAX_YEAR} Salary After-Tax Guides", clusters[f"US Salary After Taxes ({TAX_YEAR})"]),
        "mortgage-payoff": ("Popular Mortgage Payment Breakdowns", clusters["Mortgage Payment & Extra Principal"]),
        "debt-to-income": ("Popular Mortgage Payment Breakdowns", clusters["Mortgage Payment & Extra Principal"]),
        "compound-interest": ("Popular Compound Interest & Retirement Guides", clusters["Compound Interest & Retirement"]),
        "fire-retirement": ("Popular Retirement & Compound Growth Guides", clusters["Compound Interest & Retirement"]),
    }
    for parent_slug, (heading, items) in parent_map.items():
        links_html = "\n".join(
            f'        <a href="/calculators/{s}/">{esc(lbl)}</a>' for s, lbl in items
        )
        sec = (
            f'<section class="prose-section" aria-labelledby="guides-cluster-title">\n'
            f'      <h2 id="guides-cluster-title">{esc(heading)}</h2>\n'
            f'      <div class="guides-list" style="margin-top:12px;">\n{links_html}\n      </div>\n'
            f'    </section>'
        )
        upsert_marked_block(
            CALC_DIR / parent_slug / "index.html",
            "LONGTAIL_GUIDES",
            sec,
            r'<section class="prose-section" aria-labelledby="related-title">',
        )

    touch = [f"{SITE_URL}/calculators/{slug}/" for slug in all_slugs]
    if args.tax_only:
        touch.extend(
            [
                f"{SITE_URL}/calculators/",
                f"{SITE_URL}/calculators/paycheck-tax/",
                f"{SITE_URL}/calculators/salary-to-hourly/",
            ]
        )
        total_urls = update_sitemap(all_slugs, touch_urls=touch)
    else:
        total_urls = update_sitemap(all_slugs)
    update_llms_txt(clusters)

    print(f"Generated {len(all_slugs)} long-tail guide pages.")
    print(f"Updated /calculators/index.html, {len(parent_map)} parent calculators, sitemap.xml ({total_urls} URLs), and llms.txt.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
