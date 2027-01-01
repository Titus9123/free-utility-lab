#!/usr/bin/env python3
"""Replace unfinished template sections on support pages with page-specific copy."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Page-specific main body replacements keyed by relative path.
# Each value replaces the first matching boilerplate cluster inside <main>.

CONTENT: dict[str, dict] = {
    "budgetreset/50-30-20-budget-calculator/index.html": {
        "method_title": "How the 50/30/20 split works",
        "method_html": """
<p>Take-home pay × 0.50 = needs target · × 0.30 = wants target · × 0.20 = savings or extra debt payoff. Needs cover rent/mortgage, utilities, groceries, insurance and minimum debt payments. Wants cover dining out, streaming, hobbies and upgrades. The 20% bucket is flexible between emergency savings, retirement contributions and extra principal payments.</p>
<ol class="list">
<li>Enter monthly take-home (after tax and payroll deductions).</li>
<li>List every recurring bill and mark each as need or want.</li>
<li>Compare actual needs to the 50% target; if higher, shrink wants first.</li>
<li>Assign the 20% bucket to a concrete goal (emergency fund, snowball payment, or retirement).</li>
</ol>
""".strip(),
        "example_title": "Worked example: $4,000 take-home",
        "example_html": """
<p>On $4,000 monthly take-home: needs $2,000, wants $1,200, savings/debt $800. If rent + utilities + groceries + insurance already total $2,350, needs sit at 59%. A practical fix is cutting wants to about $850 (~21%) while keeping the full $800 savings contribution, then attacking one fixed cost (housing or transport) over the next lease cycle.</p>
<table>
<thead><tr><th>Category</th><th>Target</th><th>Example actual</th></tr></thead>
<tbody>
<tr><td>Needs</td><td>$2,000</td><td>$2,350</td></tr>
<tr><td>Wants</td><td>$1,200</td><td>$850</td></tr>
<tr><td>Savings / debt</td><td>$800</td><td>$800</td></tr>
</tbody>
</table>
""".strip(),
        "faqs": [
            (
                "What counts as a need vs a want?",
                "Needs are costs required to keep housing, food, transport to work, insurance and minimum debt payments running. Wants are discretionary: restaurants, hobbies, upgrades and most subscriptions beyond one essential communication plan.",
            ),
            (
                "What if needs already exceed 50%?",
                "Treat 50/30/20 as a direction, not a hard rule. Shrink wants temporarily and keep the savings share intact when possible, then reduce a fixed cost at the next natural decision point (lease renewal, car payment end).",
            ),
            (
                "Does the 20% go to savings or debt?",
                "Either or a mix. A common sequence is: build a small emergency buffer first, then redirect that share to extra debt payments or long-term savings once the buffer hits your target.",
            ),
        ],
        "related": [
            ("/budgetreset/", "Open BudgetReset"),
            ("/budgetreset/zero-based-budget-template/", "Zero-based budget"),
            ("/budgetreset/paycheck-budget-template/", "Paycheck budget"),
            ("/calculators/paycheck-tax/", "Paycheck tax calculator"),
        ],
    },
    "budgetreset/debt-snowball-calculator/index.html": {
        "method_title": "Debt snowball method",
        "method_html": """
<p>List every consumer debt from smallest balance to largest (ignore interest rate for ordering). Pay minimums on all debts. Put every extra dollar on the smallest balance. When that balance hits zero, roll its entire payment onto the next-smallest debt.</p>
<ol class="list">
<li>Write each balance, minimum payment and due date.</li>
<li>Sort ascending by balance.</li>
<li>Choose a fixed monthly “extra” you can sustain.</li>
<li>Track each payoff date and immediately reassign that payment.</li>
</ol>
""".strip(),
        "example_title": "Worked example: three debts + $50 extra",
        "example_html": """
<p>Debts: $600 (min $25), $2,400 (min $60), $9,000 (min $180). Extra: $50/month. Month 1 payment on the $600 debt is $75. After it clears, months that follow send $75 + $50 = $125 toward the $2,400 debt on top of its $60 minimum ($185 total). When that clears, the $9,000 debt receives its minimum plus the combined freed payments. Order creates momentum; avalanche (highest APR first) usually saves more interest if motivation is not the bottleneck.</p>
""".strip(),
        "faqs": [
            (
                "How exactly does the snowball order work?",
                "Smallest balance first, minimums on everything else, every extra dollar on the target debt, then roll the freed payment forward.",
            ),
            (
                "When is avalanche better?",
                "When one balance has a much higher APR and you will stick with the plan without quick wins. Avalanche minimizes interest; snowball maximizes early closures.",
            ),
            (
                "What belongs on the list?",
                "Credit cards, personal loans, medical balances and buy-now-pay-later plans with minimums. Mortgages are usually tracked separately.",
            ),
        ],
        "related": [
            ("/budgetreset/", "Open BudgetReset"),
            ("/budgetreset/debt-payoff-tracker/", "Debt payoff tracker"),
            ("/calculators/credit-card-payoff/", "Credit card payoff calculator"),
            ("/budgetreset/emergency-fund-tracker/", "Emergency fund tracker"),
        ],
    },
    "budgetreset/emergency-fund-tracker/index.html": {
        "method_title": "Emergency fund target formula",
        "method_html": """
<p>Target = monthly essential expenses × months of coverage. Essentials usually mean housing, utilities, groceries, insurance, minimum debt payments and required transport — not discretionary spending. Common coverage goals are 3 months (dual income, stable job) to 6 months (single income or variable pay).</p>
<ol class="list">
<li>Total last month’s essential bills.</li>
<li>Multiply by your coverage months.</li>
<li>Subtract cash already in a separate savings account.</li>
<li>Divide the gap by months until your deadline for a monthly contribution.</li>
</ol>
""".strip(),
        "example_title": "Worked example: 3-month fund",
        "example_html": """
<p>Essentials total $2,800/month. A 3-month target is $8,400. With $2,100 already saved, the gap is $6,300. Over 9 months that is $700/month. Park contributions in a separate account so the balance is not mixed with everyday checking.</p>
""".strip(),
        "faqs": [
            (
                "What expenses count toward the target?",
                "Only costs you would still pay if income paused: housing, utilities, food basics, insurance, minimum debts and required commuting.",
            ),
            (
                "Should I build the fund before paying debt?",
                "A small starter buffer (often one month of essentials) reduces the chance that a surprise expense becomes new high-interest debt. After that, split new dollars between the fund and extra debt payments based on APR and job stability.",
            ),
            (
                "Where should the money sit?",
                "In a separate savings account you can access within a few days. The point is availability without day-to-day spending friction.",
            ),
        ],
        "related": [
            ("/budgetreset/", "Open BudgetReset"),
            ("/budgetreset/emergency-fund-calculator/", "Emergency fund calculator"),
            ("/calculators/compound-interest/", "Compound interest calculator"),
            ("/budgetreset/50-30-20-budget-calculator/", "50/30/20 guide"),
        ],
    },
    "budgetreset/grocery-budget-calculator/index.html": {
        "method_title": "Set a grocery budget from household size",
        "method_html": """
<p>Start from a per-person weekly allowance, multiply by household size, then adjust for dietary needs and how many meals you eat out. Track actual receipts for two weeks and reset the allowance to the median week rather than the highest week.</p>
<ol class="list">
<li>Choose a weekly per-person baseline you can sustain.</li>
<li>Multiply by people in the household.</li>
<li>Add a fixed buffer for household staples (soap, paper goods) if those share the same cart.</li>
<li>Reconcile against two weeks of receipts and lock the next month’s cap.</li>
</ol>
""".strip(),
        "example_title": "Worked example: family of four",
        "example_html": """
<p>Baseline $55/person/week × 4 = $220/week (~$953/month). After two weeks of receipts averaging $248/week, reset the plan to $240/week and cut restaurant meals that were quietly replacing planned dinners. Pair the dollar cap with a weekly meal plan so the cart has a list before you shop.</p>
""".strip(),
        "faqs": [
            (
                "Should household supplies count as groceries?",
                "Either include them in the grocery cap or give them a separate line — mixing them inconsistently is what makes the “grocery” number look random month to month.",
            ),
            (
                "How do I handle price spikes?",
                "Keep the meal plan flexible around 2–3 proteins and a bulk starch. Swap produce for frozen equivalents when fresh prices jump rather than abandoning the weekly cap.",
            ),
            (
                "What if one person eats out often?",
                "Track dining out under wants, not groceries. Otherwise the food budget absorbs a lifestyle cost and never looks solvable.",
            ),
        ],
        "related": [
            ("/budgetreset/", "Open BudgetReset"),
            ("/mealplansheet/", "MealPlanSheet"),
            ("/mealplansheet/family-grocery-budget-planner/", "Family grocery planner"),
            ("/mealplansheet/printable-grocery-list-by-category/", "Grocery list by category"),
        ],
    },
    "budgetreset/monthly-bill-calendar/index.html": {
        "method_title": "Build a monthly bill calendar",
        "method_html": """
<p>List every recurring bill with its due day, amount and payment method. Place each bill on a calendar day, then total by week so paycheck timing matches outflow. Mark autopay vs manual so nothing silent fails.</p>
<ol class="list">
<li>Export or write every recurring charge from bank and card statements.</li>
<li>Assign each a due day (1–28; treat end-of-month bills as day 28).</li>
<li>Sum amounts in weekly buckets that match your pay cycle.</li>
<li>Move flexible due dates (where providers allow) away from the leanest week.</li>
</ol>
""".strip(),
        "example_title": "Worked example: semi-monthly pay",
        "example_html": """
<p>Paid on the 1st and 15th. Week-of-1st bills: rent $1,450, internet $70, phone $45 = $1,565. Week-of-15th bills: car $310, insurance $180, utilities average $140 = $630. Because the first paycheck absorbs almost all housing, shift the insurance draft to the 18th if the insurer allows, or hold a dedicated rent buffer in checking before the 1st.</p>
""".strip(),
        "faqs": [
            (
                "What belongs on the bill calendar?",
                "Anything recurring with a due date: rent, utilities, subscriptions, insurance, loan minimums, childcare and memberships.",
            ),
            (
                "How do I handle bills that vary?",
                "Use a trailing 3-month average for utilities and leave a small buffer line so a high usage month does not bounce other payments.",
            ),
            (
                "Autopay or manual?",
                "Autopay fixed amounts you always cover; keep manual control on variable or high-stakes bills until cash timing is stable.",
            ),
        ],
        "related": [
            ("/budgetreset/", "Open BudgetReset"),
            ("/budgetreset/paycheck-budget-template/", "Paycheck budget"),
            ("/budgetreset/biweekly-budget-planner/", "Biweekly planner"),
            ("/calculators/paycheck-tax/", "Paycheck tax calculator"),
        ],
    },
    "budgetreset/rent-budget-calculator/index.html": {
        "method_title": "Rent affordability rule of thumb",
        "method_html": """
<p>A common ceiling is rent ≤ 30% of monthly take-home pay. Gross-pay rules (like 30% of gross) are looser and can overstate what is safe after tax. Also subtract required commuting and renter’s insurance before judging “affordable.”</p>
<ol class="list">
<li>Start from monthly take-home, not offer-letter gross.</li>
<li>Compute 30% as a soft ceiling.</li>
<li>Subtract other housing-adjacent costs (utilities if not included, transit, parking).</li>
<li>Stress-test a 10% income drop before signing a lease.</li>
</ol>
""".strip(),
        "example_title": "Worked example: $4,200 take-home",
        "example_html": """
<p>30% of $4,200 is $1,260. A $1,450 unit leaves only ~$2,750 for everything else and already exceeds the soft ceiling by $190. Either negotiate a cheaper unit, add a roommate, or confirm that utilities-included pricing and short commute savings offset the gap — and still keep an emergency buffer.</p>
""".strip(),
        "faqs": [
            (
                "Is 30% of gross or net?",
                "Prefer take-home (net). Gross-based rules ignore tax withholding and can approve rents that squeeze cash flow.",
            ),
            (
                "What if high-cost cities make 30% impossible?",
                "Treat it as a warning light, not a moral rule. Offset with longer savings timelines, roommate income, or lower transport costs — and avoid stacking car debt on top of maxed rent.",
            ),
            (
                "Should utilities be inside the rent number?",
                "Compare apples to apples. If one listing includes heat and another does not, add expected utilities before choosing.",
            ),
        ],
        "related": [
            ("/budgetreset/", "Open BudgetReset"),
            ("/calculators/rent-vs-buy/", "Rent vs buy calculator"),
            ("/calculators/home-affordability/", "Home affordability"),
            ("/movebudget/", "Moving budget calculator"),
        ],
    },
    "budgetreset/zero-based-budget-template/index.html": {
        "method_title": "Zero-based budgeting steps",
        "method_html": """
<p>Give every dollar of monthly take-home a job until Income − Assigned categories = 0. Categories include bills, sinking funds, debt payments and planned spending — leftover “unassigned” cash is the failure mode.</p>
<ol class="list">
<li>List take-home income for the month.</li>
<li>Assign dollars to fixed bills first.</li>
<li>Fund debt minimums and planned savings next.</li>
<li>Split remaining dollars into spending categories until the remainder is $0.</li>
</ol>
""".strip(),
        "example_title": "Worked example: $3,600 month",
        "example_html": """
<p>Income $3,600. Assign: rent $1,200, utilities $160, groceries $420, transport $180, insurance $140, debt minimums $250, savings $300, household $80, personal $150, dining $120, buffer $100. Check: totals $3,300 assigned so far — $300 still needs a job (extra debt, sinking fund for annual bills, or next-month rent cushion) before the plan is truly zero-based.</p>
""".strip(),
        "faqs": [
            (
                "Does zero-based mean spending everything?",
                "No. Savings and debt payments are assignments. Zero means nothing is unplanned, not that nothing is saved.",
            ),
            (
                "What about irregular income?",
                "Budget from a baseline month you can count on. Park surplus months into a buffer category before raising lifestyle categories.",
            ),
            (
                "How is this different from 50/30/20?",
                "50/30/20 sets ratio targets. Zero-based forces a line-by-line assignment. Many households use 50/30/20 as a check after building a zero-based plan.",
            ),
        ],
        "related": [
            ("/budgetreset/", "Open BudgetReset"),
            ("/budgetreset/50-30-20-budget-calculator/", "50/30/20 guide"),
            ("/budgetreset/paycheck-budget-template/", "Paycheck budget"),
            ("/budgetreset/monthly-bill-calendar/", "Monthly bill calendar"),
        ],
    },
    "mealplansheet/cheap-weekly-meal-plan/index.html": {
        "method_title": "Plan a low-cost week of dinners",
        "method_html": """
<p>Pick 2–3 inexpensive proteins and one bulk starch, plan seven dinners that reuse those cores, then build the grocery list from the plan — never the other way around.</p>
<ol class="list">
<li>Choose proteins (for example eggs, beans, chicken).</li>
<li>Choose a starch base (rice, pasta, potatoes, oats).</li>
<li>Map seven dinners that rotate those ingredients.</li>
<li>Write the shopping list by store aisle from the map.</li>
</ol>
""".strip(),
        "example_title": "Worked example: one cheap week",
        "example_html": """
<p>Proteins: eggs, dry lentils, whole chicken. Starch: rice and potatoes. Dinners: lentil stew; egg fried rice; roast chicken; chicken-and-rice bowls; potato hash with eggs; pasta with lentil-tomato sauce; soup from chicken carcass + frozen vegetables. The same chicken covers two dinners plus stock, which is the cost lever — not coupon stacking.</p>
""".strip(),
        "faqs": [
            (
                "How do I keep cost down without tracking every price?",
                "Lock proteins and starch first, buy produce that stores well or frozen, and cook once for two dinners whenever possible.",
            ),
            (
                "What if prices differ by city?",
                "Use the structure, not a fixed dollar claim. Reprice only the 2–3 proteins locally and keep the rotation logic.",
            ),
            (
                "Can leftovers count as a planned meal?",
                "Yes — schedule leftover nights explicitly so they are not treated as failure.",
            ),
        ],
        "related": [
            ("/mealplansheet/", "Open MealPlanSheet"),
            ("/mealplansheet/printable-grocery-list-by-category/", "Grocery list template"),
            ("/budgetreset/grocery-budget-calculator/", "Grocery budget"),
            ("/meal-planning-tools/", "Meal planning tools"),
        ],
    },
    "mealplansheet/family-grocery-budget-planner/index.html": {
        "method_title": "Family grocery planning loop",
        "method_html": """
<p>Set a weekly dollar cap, assign dinners before shopping, and split the list into pantry restock vs fresh weekly items so bulk buys do not blow a single week’s budget.</p>
<ol class="list">
<li>Set the weekly grocery cap.</li>
<li>Plan dinners for the week with household preferences noted.</li>
<li>Separate pantry restock (monthly) from fresh items (weekly).</li>
<li>Shop once with the categorized list; avoid add-ons not on it.</li>
</ol>
""".strip(),
        "example_title": "Worked example: $240 weekly cap",
        "example_html": """
<p>Family of four, $240/week. $40 reserved for monthly pantry restock (rice, oil, cleaning) averaged into the week. $200 left for fresh protein and produce. Dinner plan uses chicken twice, beans once, eggs twice, pasta once, leftovers once — list built only from that plan. Mid-week “just in case” snacks are the usual overrun; put a $15 snack line in the cap instead of improvising at the store.</p>
""".strip(),
        "faqs": [
            (
                "How do kids’ preferences fit?",
                "Keep one flexible slot (like taco night or pasta) rather than planning seven specialized meals that explode the cart.",
            ),
            (
                "Weekly or monthly budget?",
                "Track weekly for groceries because perishables spoil; reconcile to a monthly total for the overall household budget.",
            ),
            (
                "What about warehouse-club bulk buys?",
                "Charge bulk staples to a monthly pantry category so one huge receipt does not fake a “failed” grocery week.",
            ),
        ],
        "related": [
            ("/mealplansheet/", "Open MealPlanSheet"),
            ("/budgetreset/grocery-budget-calculator/", "Grocery budget calculator"),
            ("/mealplansheet/cheap-weekly-meal-plan/", "Cheap weekly meal plan"),
            ("/mealplansheet/meal-plan-calendar-template/", "Meal plan calendar"),
        ],
    },
    "mealplansheet/healthy-meal-prep-planner/index.html": {
        "method_title": "Meal-prep without wasting produce",
        "method_html": """
<p>Prep components, not seven unique finished plates: cook a protein batch, a grain batch and chopped vegetables, then assemble differently each day. Schedule prep on the day after shopping so produce does not sit unused.</p>
<ol class="list">
<li>Shop with a component list (protein, grain, vegetables, sauce).</li>
<li>Cook proteins and grains in one session.</li>
<li>Portion into containers for 3–4 days (not always 7 — freshness drops).</li>
<li>Leave one flexible dinner slot for leftovers or eating out.</li>
</ol>
""".strip(),
        "example_title": "Worked example: Sunday prep for four lunches",
        "example_html": """
<p>Bake 1.5 lb chicken thighs, cook 3 cups dry rice (yields ~9 cups cooked), roast a sheet pan of broccoli and peppers. Portion four lunch boxes with chicken + rice + vegetables and keep sauce separate. Midweek cook a second vegetable batch so days 5–7 do not rely on soggy produce from Sunday.</p>
""".strip(),
        "faqs": [
            (
                "How many days should I prep?",
                "Three to four days is realistic for most cooked proteins and cut vegetables. Longer stretches need freezer portions or a second midweek cook.",
            ),
            (
                "Do sauces go in the same container?",
                "Keep wet sauces separate when possible so grains and vegetables do not turn mushy.",
            ),
            (
                "Is meal prep only for weight goals?",
                "No. The main win is fewer emergency takeout meals and a predictable grocery list.",
            ),
        ],
        "related": [
            ("/mealplansheet/", "Open MealPlanSheet"),
            ("/mealplansheet/lunch-meal-prep-planner/", "Lunch meal prep"),
            ("/mealplansheet/healthy-grocery-list-template/", "Healthy grocery list"),
            ("/meal-planning-tools/", "Meal planning tools"),
        ],
    },
    "mealplansheet/lunch-meal-prep-planner/index.html": {
        "method_title": "Pack five work lunches from two cook sessions",
        "method_html": """
<p>Use a repeating lunch formula: base + protein + vegetable + optional sauce. Cook twice per week instead of every night. Match container size to appetite so leftovers are intentional.</p>
<ol class="list">
<li>Pick a base (rice, pasta, salad greens, tortillas).</li>
<li>Pick one or two proteins for the week.</li>
<li>Batch-cook Sunday and Wednesday.</li>
<li>Pack the night before; freeze one spare for chaotic mornings.</li>
</ol>
""".strip(),
        "example_title": "Worked example: office week",
        "example_html": """
<p>Sunday: chili with beans + portion into three containers over rice. Wednesday: egg muffins + chopped salad kits for two days. Friday uses the freezer spare chili. Grocery add-ons stay limited to greens, eggs, beans, tomatoes and rice — not five unrelated lunch kits.</p>
""".strip(),
        "faqs": [
            (
                "What if I lack a fridge at work?",
                "Use a quality lunch bag with an ice pack and favor foods safe for a few hours cooled — or switch to shelf-stable components for that day.",
            ),
            (
                "How do I avoid lunch boredom?",
                "Change the sauce and vegetable, not the entire protein each day. Variety without a new shopping trip.",
            ),
            (
                "Can leftover dinner be lunch?",
                "Yes — portion dinner into a lunch container while cooking so it is packed before anyone finishes the pan.",
            ),
        ],
        "related": [
            ("/mealplansheet/", "Open MealPlanSheet"),
            ("/mealplansheet/healthy-meal-prep-planner/", "Healthy meal prep"),
            ("/mealplansheet/no-cook-meal-plan/", "No-cook meal plan"),
            ("/mealplansheet/student-meal-planner/", "Student meal planner"),
        ],
    },
    "mealplansheet/meal-plan-calendar-template/index.html": {
        "method_title": "Fill a weekly meal calendar",
        "method_html": """
<p>Block breakfasts as repeats, rotate dinners with theme nights, and leave one flexible slot. Write grocery needs under each day, then consolidate into one list.</p>
<ol class="list">
<li>Print or open a 7-day grid.</li>
<li>Set repeating breakfasts and lunches first.</li>
<li>Assign dinner themes (for example bean night, pasta night, sheet-pan night).</li>
<li>Pull ingredients into a single categorized grocery list.</li>
</ol>
""".strip(),
        "example_title": "Worked example: theme-night week",
        "example_html": """
<p>Breakfasts: oatmeal weekdays, eggs weekend. Lunches: leftovers or packed grain bowls. Dinners: Mon beans+rice, Tue sheet-pan chicken, Wed pasta, Thu soup+bread, Fri frozen pizza (planned), Sat takeout budget line, Sun batch-cook for Monday. The calendar’s job is to make Saturday’s takeout deliberate instead of a surprise overrun.</p>
""".strip(),
        "faqs": [
            (
                "Should every meal be unique?",
                "No. Repeating breakfasts and two dinner templates reduces planning time and food waste.",
            ),
            (
                "Paper or digital?",
                "Whichever the household will actually see. Fridge-visible beats a perfect spreadsheet nobody opens.",
            ),
            (
                "How far ahead should I plan?",
                "One week is enough for groceries. Sketch themes a month out only if you buy bulk staples.",
            ),
        ],
        "related": [
            ("/mealplansheet/", "Open MealPlanSheet"),
            ("/mealplansheet/cheap-weekly-meal-plan/", "Cheap weekly plan"),
            ("/printable-templates/", "Printable templates"),
            ("/meal-planning-tools/", "Meal planning tools"),
        ],
    },
    "mealplansheet/no-cook-meal-plan/index.html": {
        "method_title": "Build meals that need no stove",
        "method_html": """
<p>Combine a ready protein, a fresh or canned produce item, and a carb that needs no cooking (bread, tortillas, crackers, ready rice when available). Use this for travel weeks, broken appliances or extreme heat.</p>
<ol class="list">
<li>List no-cook proteins you accept (tuna pouch, rotisserie, hummus, yogurt, cheese, peanut butter).</li>
<li>List produce that keeps (carrots, cucumbers, bananas, bagged salad).</li>
<li>Map 5–7 assemblies before shopping.</li>
<li>Add disposable or easy dishes only if cleanup is the real blocker.</li>
</ol>
""".strip(),
        "example_title": "Worked example: five no-cook dinners",
        "example_html": """
<p>Menus: hummus + pita + cucumber; tuna pouch + crackers + bagged salad; peanut butter banana wraps; Greek yogurt bowls with fruit and granola; grocery-store rotisserie chicken with deli coleslaw and bread. No recipe steps beyond assembly — the plan succeeds by deciding these before hunger hits.</p>
""".strip(),
        "faqs": [
            (
                "Is rotisserie chicken “no-cook”?",
                "For home cooking purposes yes — you are not using your stove. It still counts as a planned protein purchase.",
            ),
            (
                "How do I keep sodium reasonable?",
                "Balance packaged proteins with fresh produce and drink water; rinse canned beans if you add them cold to salads.",
            ),
            (
                "Can this cover breakfast too?",
                "Yes — yogurt, fruit, cereal with milk, or peanut butter toast are standard no-cook breakfasts.",
            ),
        ],
        "related": [
            ("/mealplansheet/", "Open MealPlanSheet"),
            ("/mealplansheet/student-meal-planner/", "Student meal planner"),
            ("/mealplansheet/lunch-meal-prep-planner/", "Lunch prep"),
            ("/mealplansheet/cheap-weekly-meal-plan/", "Cheap weekly plan"),
        ],
    },
    "mealplansheet/printable-grocery-list-by-category/index.html": {
        "method_title": "Shop by aisle categories",
        "method_html": """
<p>Group list items into produce, protein, dairy, bakery, frozen, pantry and household. Copy only what the meal plan needs, then walk the store in that order to reduce impulse adds.</p>
<ol class="list">
<li>Start from the week’s meal plan.</li>
<li>Slot each ingredient into a category.</li>
<li>Check pantry stock before adding staples.</li>
<li>Print or copy the categorized list to your phone.</li>
</ol>
""".strip(),
        "example_title": "Worked example: list from three dinners",
        "example_html": """
<p>Dinners: taco bowls, egg fried rice, lentil soup. Produce: onion, peppers, cilantro, carrots. Protein: ground turkey, eggs, dry lentils. Dairy: cheese, milk. Pantry: rice, tortillas, broth, canned tomatoes. Household: none this week. Crossing off empty categories prevents wandering aisles “just to look.”</p>
""".strip(),
        "faqs": [
            (
                "Should I organize by store layout?",
                "Yes when you know the store. Category order is a portable default when layouts change.",
            ),
            (
                "Paper list or app?",
                "Use whichever you will check at the shelf. Printable sheets help shared households divide aisles.",
            ),
            (
                "How do I stop duplicate buys?",
                "Inventory pantry and fridge before writing the list — especially oils, spices, rice and frozen vegetables.",
            ),
        ],
        "related": [
            ("/mealplansheet/", "Open MealPlanSheet"),
            ("/mealplansheet/family-grocery-budget-planner/", "Family grocery planner"),
            ("/printable-templates/", "Printable templates"),
            ("/budgetreset/grocery-budget-calculator/", "Grocery budget"),
        ],
    },
    "mealplansheet/student-meal-planner/index.html": {
        "method_title": "Student meals with shared kitchens",
        "method_html": """
<p>Plan around a mini toolkit: one pot/pan meals, leftovers that reheat, and groceries that survive a busy week. Budget per week, not per fancy recipe.</p>
<ol class="list">
<li>Set a weekly food cap after tuition and rent.</li>
<li>Pick 5 dinners that share ingredients.</li>
<li>Schedule one batch-cook block between classes.</li>
<li>Keep a no-cook backup for exam weeks.</li>
</ol>
""".strip(),
        "example_title": "Worked example: $60 grocery week",
        "example_html": """
<p>Buys: eggs, oats, bananas, rice, frozen vegetables, pasta, jarred sauce, canned beans, tortillas, peanut butter. Meals: oatmeal breakfasts; bean burritos; egg fried rice; pasta; peanut butter wraps as backup. Dining hall swipes, if any, replace two dinners so the grocery cap stays intact.</p>
""".strip(),
        "faqs": [
            (
                "What if I only have a microwave?",
                "Rely on oatmeal, stews in microwave-safe containers, eggs if a shared stove exists occasionally, and no-cook assemblies.",
            ),
            (
                "How do roommates split costs?",
                "Share staples (oil, rice, spices) and buy personal proteins separately — or rotate who buys the shared staples each week.",
            ),
            (
                "Is eating out inevitable during finals?",
                "Plan it: put one inexpensive takeout night in the calendar and protect the grocery list the rest of the week.",
            ),
        ],
        "related": [
            ("/mealplansheet/", "Open MealPlanSheet"),
            ("/mealplansheet/no-cook-meal-plan/", "No-cook meal plan"),
            ("/budgetreset/student-budget-template/", "Student budget template"),
            ("/mealplansheet/cheap-weekly-meal-plan/", "Cheap weekly plan"),
        ],
    },
    "mealplansheet/vegetarian-meal-planner/index.html": {
        "method_title": "Vegetarian week with complete-feeling meals",
        "method_html": """
<p>Anchor dinners on beans, lentils, eggs/dairy if used, tofu or tempeh, plus a grain and a vegetable. Plan protein first so side salads do not become the whole dinner by accident.</p>
<ol class="list">
<li>Choose 3 vegetarian proteins for the week.</li>
<li>Pair each with a grain and vegetable.</li>
<li>Batch a pot of beans or lentils once.</li>
<li>Use eggs/dairy only if they fit your version of vegetarian.</li>
</ol>
""".strip(),
        "example_title": "Worked example: lacto-ovo week",
        "example_html": """
<p>Proteins: eggs, black beans, lentils. Meals: shakshuka; black bean tacos; lentil soup; egg fried rice; bean-and-cheese quesadillas; pasta with lentil-tomato sauce; leftover soup night. Grocery focus stays on those proteins, tortillas, rice, pasta, onions, canned tomatoes and cheese — not a long specialty list.</p>
""".strip(),
        "faqs": [
            (
                "Do I need specialty meat substitutes?",
                "No. Beans, lentils, eggs and dairy (if used) cover most home weeks without mock meats.",
            ),
            (
                "How do I keep meals filling?",
                "Include a clear protein and a starch in every dinner, not only vegetables.",
            ),
            (
                "What about vegan households?",
                "Swap eggs/dairy for tofu, tempeh or extra legumes and use oil or tahini instead of cheese sauces.",
            ),
        ],
        "related": [
            ("/mealplansheet/", "Open MealPlanSheet"),
            ("/mealplansheet/healthy-meal-prep-planner/", "Healthy meal prep"),
            ("/mealplansheet/cheap-weekly-meal-plan/", "Cheap weekly plan"),
            ("/meal-planning-tools/", "Meal planning tools"),
        ],
    },
    "movebudget/moving-supplies-checklist/index.html": {
        "method_title": "Moving supplies checklist",
        "method_html": """
<p>Buy boxes by room count, not by guess: roughly 10 small, 8 medium and 5 large per studio/1-bed as a starting kit, then add specialty supplies (mattress bag, stretch wrap, packing paper) based on furniture. Prefer free local box sources for half the volume when time allows.</p>
<ol class="list">
<li>Count rooms and large furniture pieces.</li>
<li>List consumables: tape, markers, paper/bubble wrap, stretch wrap.</li>
<li>List protection: mattress bag, furniture blankets/pads, floor runners if needed.</li>
<li>Pack a labeled essentials tote before boxing the kitchen.</li>
</ol>
""".strip(),
        "example_title": "Worked example: 1-bedroom move",
        "example_html": """
<p>Kit: 12 small boxes (books/heavy), 10 medium (kitchen/closet), 4 large (linens/pillows), 2 wardrobe boxes or suitcase alternative for hanging clothes, 3 rolls packing tape, marker set, one mattress bag, stretch wrap for drawers. First-night tote: sheets, chargers, medications, basic toiletries, mug, snacks, multi-tool. Buying large boxes for books is the usual expensive mistake — keep heavy items in small boxes.</p>
""".strip(),
        "faqs": [
            (
                "Should I buy all new boxes?",
                "Not required. Mix free sturdy boxes with new ones for fragile kitchen items. Avoid produce boxes that attract pests or collapse.",
            ),
            (
                "How much tape is enough?",
                "Plan more than one roll for a 1-bed move; seals fail when you ration tape on heavy bottoms.",
            ),
            (
                "What belongs in the essentials tote?",
                "Anything you would need before boxes are opened: documents, meds, chargers, a change of clothes, basic toiletries and bedding for one night.",
            ),
        ],
        "related": [
            ("/movebudget/", "Moving budget calculator"),
            ("/movebudget/room-by-room-packing-checklist/", "Room-by-room packing"),
            ("/movebudget/local-moving-cost-calculator/", "Local moving cost"),
            ("/tools/", "All tools"),
        ],
    },
    "movebudget/room-by-room-packing-checklist/index.html": {
        "method_title": "Pack room by room without losing essentials",
        "method_html": """
<p>Finish one room before starting another. Label boxes with room + contents + priority (open first / storage). Pack current-season clothes and daily kitchen items last.</p>
<ol class="list">
<li>Declutter each room before boxing.</li>
<li>Pack storage areas and guest spaces first.</li>
<li>Pack bedrooms and living areas next.</li>
<li>Pack kitchen and bathrooms last, after the essentials kit is set aside.</li>
</ol>
""".strip(),
        "example_title": "Worked example: weekend packing order",
        "example_html": """
<p>Saturday morning: closets and decorative shelves. Saturday afternoon: books/media and office. Sunday morning: bedrooms except two days of clothes. Sunday afternoon: kitchen non-dailies (appliances, pantry overflow). Moving-eve: bathrooms and daily dishes after the essentials tote is sealed. Each box labeled “Kitchen – plates – open week 1” beats a generic “Kitchen” label when you are hunting a spatula.</p>
""".strip(),
        "faqs": [
            (
                "What should I pack last?",
                "Daily dishes, toiletries, charging cables, bedding for the first night and a basic tool kit.",
            ),
            (
                "How detailed should labels be?",
                "Room + short contents + whether it is needed in week one. Color stickers per room help loaders.",
            ),
            (
                "Should I empty drawers?",
                "For light clothing drawers, stretch-wrap the drawer closed if the dresser is sturdy. Remove heavy or fragile drawer contents into small boxes.",
            ),
        ],
        "related": [
            ("/movebudget/", "Moving budget calculator"),
            ("/movebudget/moving-supplies-checklist/", "Moving supplies checklist"),
            ("/movebudget/local-moving-cost-calculator/", "Local moving cost"),
            ("/printable-templates/", "Printable templates"),
        ],
    },
}


BOILERPLATE_PATTERNS = [
    re.compile(
        r'<section class="card"><h2>Quick planning steps</h2>.*?</section>',
        re.I | re.S,
    ),
    re.compile(
        r'<section class="grid"><article class="card"><h2>What to include</h2>.*?</section>',
        re.I | re.S,
    ),
    re.compile(
        r'<section class="card"><h2>[^<]*(?:checklist|Checklist)[^<]*</h2><div class="grid">.*?</div></section>',
        re.I | re.S,
    ),
    re.compile(
        r'<section class="card"><h2>Quick planning steps</h2><ul>.*?</ul></section>',
        re.I | re.S,
    ),
]


def faq_html(faqs: list[tuple[str, str]]) -> str:
    parts = ['<section class="card"><h2>FAQ</h2>']
    for q, a in faqs:
        parts.append(f"<h3>{q}</h3><p>{a}</p>")
    parts.append("</section>")
    return "\n".join(parts)


def faq_jsonld(faqs: list[tuple[str, str]]) -> str:
    entities = [
        {
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        }
        for q, a in faqs
    ]
    payload = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": entities,
    }
    return (
        '<script type="application/ld+json">'
        + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        + "</script>"
    )


def related_html(links: list[tuple[str, str]]) -> str:
    chips = "".join(
        f'<a class="chip" href="{href}" data-event="support_page_click">{label}</a>'
        for href, label in links
    )
    return f'<section class="card"><h2>Related tools and guides</h2><p>{chips}</p></section>'


def replacement_block(spec: dict) -> str:
    return "\n".join(
        [
            f'<section class="card"><h2>{spec["method_title"]}</h2>{spec["method_html"]}</section>',
            f'<section class="card"><h2>{spec["example_title"]}</h2>{spec["example_html"]}</section>',
            faq_html(spec["faqs"]),
            related_html(spec["related"]),
        ]
    )


def strip_old_faq_sections(html: str) -> str:
    # Remove generic or prior FAQ blocks that will be replaced.
    html = re.sub(
        r'<section class="card"><h2>FAQ</h2>.*?</section>',
        "",
        html,
        count=1,
        flags=re.I | re.S,
    )
    html = re.sub(
        r'<section class="card"><h2>Practical FAQ</h2>.*?(?=<section|</main>)',
        "",
        html,
        count=1,
        flags=re.I | re.S,
    )
    return html


def upsert_faq_jsonld(html: str, faqs: list[tuple[str, str]]) -> str:
    block = faq_jsonld(faqs)
    if '"@type":"FAQPage"' in html or '"@type": "FAQPage"' in html:
        html = re.sub(
            r'<script type="application/ld\+json">\{"@context":"https://schema\.org","@type":"FAQPage".*?</script>',
            block,
            html,
            count=1,
            flags=re.S,
        )
    else:
        html = html.replace("</head>", block + "\n</head>", 1)
    return html


def rewrite(path: Path, spec: dict) -> bool:
    original = path.read_text(encoding="utf-8")
    html = original
    m_main = re.search(r"(<main>)(.*)</main>", html, flags=re.I | re.S)
    if not m_main:
        raise SystemExit(f"No <main> in {path}")
    main_inner = m_main.group(2)
    hero = re.search(r'(<section class="hero">.*?</section>)', main_inner, flags=re.I | re.S)
    if not hero:
        raise SystemExit(f"No hero section in {path}")
    tmpl = re.search(r'(<section[^>]*ful-template-card[\s\S]*$)', main_inner, flags=re.I)
    if tmpl:
        tail = tmpl.group(1)
    else:
        tail = "".join(
            s
            for s in re.findall(r"<script>[\s\S]*?</script>", main_inner)
            if "FreeUtilityLabActions" in s or "ful-copy-template" in s
        )
    block = replacement_block(spec)
    new_main = hero.group(1) + "\n" + block + (("\n" + tail) if tail else "") + "\n"
    html = html[: m_main.start()] + "<main>" + new_main + "</main>" + html[m_main.end() :]
    html = upsert_faq_jsonld(html, spec["faqs"])
    if html == original:
        return False
    path.write_text(html, encoding="utf-8")
    return True


def main() -> None:
    changed = []
    missing = []
    for rel, spec in CONTENT.items():
        path = ROOT / rel
        if not path.exists():
            missing.append(rel)
            continue
        if rewrite(path, spec):
            changed.append(rel)
    print(f"changed={len(changed)} missing={len(missing)}")
    for rel in changed:
        print(" ", rel)
    if missing:
        raise SystemExit("missing pages: " + ", ".join(missing))
    # Verify boilerplate phrase is gone.
    leftovers = []
    for rel in CONTENT:
        text = (ROOT / rel).read_text(encoding="utf-8")
        if "Write the main goal for this page in one sentence" in text:
            leftovers.append(rel)
        if "What to include" in text and "Common mistake" in text:
            leftovers.append(rel + " (what-to-include)")
    if leftovers:
        raise SystemExit("boilerplate remains in: " + ", ".join(leftovers))
    print("ok: boilerplate phrases cleared")


if __name__ == "__main__":
    main()
