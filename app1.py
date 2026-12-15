
import streamlit as st
import pandas as pd
import math

# =========================================================
# AQUAAI VERSION 7.3
# ROHU + CATLA FISH FARMING CALCULATOR
# =========================================================

st.set_page_config(
    page_title="AquaAI Version 7.3",
    page_icon="🐟",
    layout="wide"
)

# =========================================================
# PAGE DESIGN
# =========================================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e0f7fa, #e8f5e9, #fffde7);
}
.main-title {
    text-align: center;
    color: #00695c;
    font-size: 42px;
    font-weight: bold;
}
.sub-title {
    text-align: center;
    color: #37474f;
    font-size: 17px;
}
div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.85);
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #b2dfdb;
}
section[data-testid="stSidebar"] {
    background-color: #e0f2f1;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">🐟 AquaAI Version 7.3</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="sub-title">Smart Fish Farming | Feed | FCR | Investment | Profit</div>',
    unsafe_allow_html=True
)

st.divider()

# =========================================================
# INDIAN CURRENCY WORD CONVERSION
# =========================================================

ONES = [
    "", "One", "Two", "Three", "Four", "Five", "Six",
    "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve",
    "Thirteen", "Fourteen", "Fifteen", "Sixteen",
    "Seventeen", "Eighteen", "Nineteen"
]

TENS = [
    "", "", "Twenty", "Thirty", "Forty", "Fifty",
    "Sixty", "Seventy", "Eighty", "Ninety"
]


def two_digit_words(number):
    number = int(number)

    if number == 0:
        return ""

    if number < 20:
        return ONES[number]

    return TENS[number // 10] + (
        " " + ONES[number % 10] if number % 10 else ""
    )


def three_digit_words(number):
    number = int(number)
    parts = []

    if number >= 100:
        parts.append(ONES[number // 100] + " Hundred")
        number %= 100

    if number:
        parts.append(two_digit_words(number))

    return " ".join(parts)


def indian_number_words(number):
    number = int(number)

    if number == 0:
        return "Zero"

    parts = []

    crore = number // 10000000
    number %= 10000000

    lakh = number // 100000
    number %= 100000

    thousand = number // 1000
    number %= 1000

    if crore:
        parts.append(indian_number_words(crore) + " Crore")

    if lakh:
        parts.append(two_digit_words(lakh) + " Lakh")

    if thousand:
        parts.append(two_digit_words(thousand) + " Thousand")

    if number:
        parts.append(three_digit_words(number))

    return " ".join(parts)


def amount_in_words(amount):
    amount = round(float(amount), 2)

    if amount < 0:
        return "Minus " + amount_in_words(abs(amount))

    rupees = int(amount)
    paise = int(round((amount - rupees) * 100))

    result = "Rupees " + indian_number_words(rupees)

    if paise:
        result += " and " + two_digit_words(paise) + " Paise"

    return result + " Only"


def show_money(label, amount):
    amount = float(amount)

    st.markdown(f"**{label}: ₹{amount:,.2f}**")
    st.caption("In words: " + amount_in_words(amount))


# =========================================================
# INPUT HELPERS
# All numeric input fields start at zero.
# Integer and float arguments are kept consistent.
# =========================================================

def money_input(label, key):
    value = st.number_input(
        label,
        min_value=0,
        value=0,
        step=1000,
        format="%d",
        key=key
    )

    st.caption("In words: " + amount_in_words(value))

    return float(value)


def quantity_input(label, key, unit="kg"):
    return st.number_input(
        f"{label} ({unit})",
        min_value=0.0,
        value=0.0,
        step=1.0,
        format="%.2f",
        key=key
    )


def rate_input(label, key):
    return st.number_input(
        label,
        min_value=0.0,
        value=0.0,
        step=0.1,
        format="%.2f",
        key=key
    )


def percentage_input(label, key):
    return st.slider(
        label,
        min_value=0.0,
        max_value=100.0,
        value=0.0,
        step=1.0,
        key=key
    )


# =========================================================
# FARM AND POND DETAILS
# =========================================================

st.header("1. Farm and Pond Details")

col1, col2, col3 = st.columns(3)

with col1:
    total_pond_acres = quantity_input(
        "Total leased pond area",
        "total_pond_acres",
        "acres"
    )

with col2:
    crop_acres = quantity_input(
        "Area used for this crop",
        "crop_acres",
        "acres"
    )

with col3:
    duration_months = st.number_input(
        "Growing duration (months)",
        min_value=0,
        value=0,
        step=1,
        key="duration_months"
    )

annual_lease = money_input(
    "Total annual pond lease (₹)",
    "annual_lease"
)

if total_pond_acres > 0 and crop_acres > total_pond_acres:
    st.warning("Crop area cannot exceed total leased pond area.")

lease_cost = 0.0

if total_pond_acres > 0:
    lease_cost = (
        annual_lease
        * crop_acres
        / total_pond_acres
        * duration_months
        / 12
    )

show_money("Allocated lease cost for this crop", lease_cost)

st.divider()

# =========================================================
# SPECIES INPUTS
# =========================================================

st.header("2. Fish Seed and Production Details")


def species_input(species, prefix):
    st.subheader(f"🐟 {species}")

    c1, c2, c3 = st.columns(3)

    with c1:
        seed_kg = quantity_input(
            "Seed purchased",
            prefix + "_seed",
            "kg"
        )

        pieces_per_kg = quantity_input(
            "Number of fingerlings per kg",
            prefix + "_pieces",
            "pieces/kg"
        )

    with c2:
        seed_price = money_input(
            "Seed purchase price per kg (₹)",
            prefix + "_seed_price"
        )

        survival = percentage_input(
            "Expected survival rate (%)",
            prefix + "_survival"
        )

    with c3:
        target_weight = quantity_input(
            "Target harvest weight per fish",
            prefix + "_target",
            "kg"
        )

        selling_price = money_input(
            "Expected selling price per kg (₹)",
            prefix + "_selling"
        )

    fish_count = seed_kg * pieces_per_kg

    initial_biomass = seed_kg

    survivors = fish_count * survival / 100

    harvest_biomass = survivors * target_weight

    biomass_gain = max(
        0.0,
        harvest_biomass - initial_biomass * survival / 100
    )

    seed_cost = seed_kg * seed_price

    revenue = harvest_biomass * selling_price

    st.markdown("**Production calculation**")

    a, b, c = st.columns(3)

    a.metric("Estimated fish stocked", f"{fish_count:,.0f}")
    b.metric("Estimated surviving fish", f"{survivors:,.0f}")
    c.metric("Expected harvest", f"{harvest_biomass:,.2f} kg")

    return {
        "species": species,
        "seed_kg": seed_kg,
        "pieces_per_kg": pieces_per_kg,
        "fish_count": fish_count,
        "survivors": survivors,
        "initial_biomass": initial_biomass,
        "harvest_biomass": harvest_biomass,
        "biomass_gain": biomass_gain,
        "seed_price": seed_price,
        "seed_cost": seed_cost,
        "survival": survival,
        "target_weight": target_weight,
        "selling_price": selling_price,
        "revenue": revenue
    }


rohu = species_input("Rohu", "rohu")

st.divider()

catla = species_input("Catla", "catla")

species_data = [rohu, catla]

total_seed_cost = sum(x["seed_cost"] for x in species_data)
total_seed_kg = sum(x["seed_kg"] for x in species_data)
total_fish = sum(x["fish_count"] for x in species_data)
total_survivors = sum(x["survivors"] for x in species_data)
total_initial_biomass = sum(x["initial_biomass"] for x in species_data)
total_harvest = sum(x["harvest_biomass"] for x in species_data)
total_biomass_gain = sum(x["biomass_gain"] for x in species_data)
total_revenue = sum(x["revenue"] for x in species_data)

st.divider()

# =========================================================
# FEED TYPE AND AUTOMATIC ESTIMATED FCR
# =========================================================

st.header("3. Feed Type and Automatic Estimated FCR")

feed_type = st.selectbox(
    "Select feed type",
    [
        "Select feed type",
        "Traditional feed",
        "Commercial feed",
        "Both traditional and commercial"
    ],
    key="feed_type"
)

traditional_fcr_assumption = 2.5
commercial_fcr_assumption = 1.5

commercial_share = 0.0
traditional_share = 0.0

if feed_type == "Traditional feed":
    traditional_share = 100.0
    estimated_fcr = traditional_fcr_assumption

elif feed_type == "Commercial feed":
    commercial_share = 100.0
    estimated_fcr = commercial_fcr_assumption

elif feed_type == "Both traditional and commercial":
    commercial_share = percentage_input(
        "Commercial feed percentage (%)",
        "commercial_share"
    )

    traditional_share = 100.0 - commercial_share

    estimated_fcr = (
        traditional_fcr_assumption * traditional_share / 100
        + commercial_fcr_assumption * commercial_share / 100
    )

else:
    estimated_fcr = 0.0

if feed_type != "Select feed type":
    st.success(
        f"Automatically estimated planning FCR: {estimated_fcr:.2f}"
    )

    st.caption(
        "Traditional feed planning assumption: 2.5 | "
        "Commercial feed planning assumption: 1.5. "
        "These are illustrative values, not guaranteed farm results."
    )

    st.caption(
        f"Traditional feed share: {traditional_share:.1f}% | "
        f"Commercial feed share: {commercial_share:.1f}%"
    )

st.divider()

# =========================================================
# FEED QUANTITY AND FEED COST
# =========================================================

st.header("4. Feed Requirement and Cost")

estimated_total_feed = 0.0
traditional_feed_kg = 0.0
commercial_feed_kg = 0.0
traditional_feed_cost = 0.0
commercial_feed_cost = 0.0
total_feed_cost = 0.0

if estimated_fcr > 0:
    estimated_total_feed = total_biomass_gain * estimated_fcr

    traditional_feed_kg = (
        estimated_total_feed * traditional_share / 100
    )

    commercial_feed_kg = (
        estimated_total_feed * commercial_share / 100
    )

col1, col2 = st.columns(2)

with col1:
    st.subheader("Traditional Feed")

    rice_bran_price = money_input(
        "Rice bran cost per kg (₹)",
        "rice_bran_price"
    )

    groundnut_cake_price = money_input(
        "Groundnut cake cost per kg (₹)",
        "groundnut_cake_price"
    )

    traditional_feed_split = percentage_input(
        "Rice bran share in traditional feed (%)",
        "rice_bran_split"
    )

    rice_bran_kg = (
        traditional_feed_kg * traditional_feed_split / 100
    )

    groundnut_cake_kg = (
        traditional_feed_kg - rice_bran_kg
    )

    traditional_feed_cost = (
        rice_bran_kg * rice_bran_price
        + groundnut_cake_kg * groundnut_cake_price
    )

    st.write(f"Rice bran required: {rice_bran_kg:,.2f} kg")
    st.write(f"Groundnut cake required: {groundnut_cake_kg:,.2f} kg")

    show_money("Traditional feed cost", traditional_feed_cost)

with col2:
    st.subheader("Commercial Feed")

    commercial_feed_price = money_input(
        "Commercial feed cost per kg (₹)",
        "commercial_feed_price"
    )

    commercial_feed_cost = (
        commercial_feed_kg * commercial_feed_price
    )

    st.write(
        f"Commercial feed required: {commercial_feed_kg:,.2f} kg"
    )

    show_money("Commercial feed cost", commercial_feed_cost)

total_feed_cost = traditional_feed_cost + commercial_feed_cost

st.divider()

st.subheader("Estimated Feed Summary")

feed_col1, feed_col2, feed_col3 = st.columns(3)

feed_col1.metric(
    "Estimated total feed",
    f"{estimated_total_feed:,.2f} kg"
)

feed_col2.metric(
    "Traditional feed",
    f"{traditional_feed_kg:,.2f} kg"
)

feed_col3.metric(
    "Commercial feed",
    f"{commercial_feed_kg:,.2f} kg"
)

show_money("Total estimated feed cost", total_feed_cost)

# =========================================================
# ACTUAL FCR MONITORING
# =========================================================

st.divider()

st.header("5. Actual FCR Monitoring")

st.info(
    "Enter actual feed consumed and measured fish biomass gain "
    "to calculate your real farm FCR."
)

actual_col1, actual_col2 = st.columns(2)

with actual_col1:
    actual_feed_consumed = quantity_input(
        "Actual feed consumed",
        "actual_feed_consumed",
        "kg"
    )

with actual_col2:
    actual_biomass_gain = quantity_input(
        "Actual fish biomass gain",
        "actual_biomass_gain",
        "kg"
    )

actual_fcr = None

if actual_feed_consumed > 0 and actual_biomass_gain > 0:
    actual_fcr = actual_feed_consumed / actual_biomass_gain

    st.success(f"Your actual FCR is: {actual_fcr:.2f}")

    if estimated_fcr > 0:
        difference = actual_fcr - estimated_fcr

        st.write(
            f"Difference from estimated FCR: {difference:+.2f}"
        )

elif actual_feed_consumed > 0 or actual_biomass_gain > 0:
    st.warning(
        "Enter both actual feed consumed and actual biomass gain "
        "as positive values to calculate actual FCR."
    )

else:
    st.caption("Actual FCR will appear after entering both measurements.")

st.divider()

# =========================================================
# OTHER FARM EXPENSES
# =========================================================

st.header("6. Other Operating Expenses")

expense_col1, expense_col2 = st.columns(2)

with expense_col1:
    labour_cost = money_input("Labour cost (₹)", "labour_cost")
    electricity_cost = money_input("Electricity / aeration (₹)", "electricity_cost")
    diesel_cost = money_input("Diesel / fuel (₹)", "diesel_cost")
    medicine_cost = money_input("Medicine / water treatment (₹)", "medicine_cost")

with expense_col2:
    pond_preparation = money_input("Pond preparation (₹)", "pond_preparation")
    fertilizer_cost = money_input("Fertilizer / manure (₹)", "fertilizer_cost")
    equipment_cost = money_input("Equipment / maintenance (₹)", "equipment_cost")
    harvest_transport = money_input("Harvesting / transport (₹)", "harvest_transport")
    miscellaneous = money_input("Miscellaneous expenses (₹)", "miscellaneous")

operating_expenses = (
    labour_cost
    + electricity_cost
    + diesel_cost
    + medicine_cost
    + pond_preparation
    + fertilizer_cost
    + equipment_cost
    + harvest_transport
    + miscellaneous
)

total_other_expenses = lease_cost + operating_expenses

show_money("Total operating expenses", operating_expenses)

# =========================================================
# TOTAL INVESTMENT
# =========================================================

st.divider()

st.header("7. Total Investment Analysis")

total_investment = (
    total_seed_cost
    + total_feed_cost
    + total_other_expenses
)

investment_data = pd.DataFrame({
    "Expense": [
        "Fish seed",
        "Fish feed",
        "Pond lease allocation",
        "Other operating expenses"
    ],
    "Amount (₹)": [
        total_seed_cost,
        total_feed_cost,
        lease_cost,
        operating_expenses
    ]
})

st.dataframe(
    investment_data.style.format({"Amount (₹)": "₹{:,.2f}"}),
    use_container_width=True
)

show_money("TOTAL INVESTMENT", total_investment)

# =========================================================
# PRODUCTION AND SALES ANALYSIS
# =========================================================

st.divider()

st.header("8. Production and Sales Analysis")

production_col1, production_col2, production_col3 = st.columns(3)

production_col1.metric(
    "Total fish stocked",
    f"{total_fish:,.0f}"
)

production_col2.metric(
    "Expected surviving fish",
    f"{total_survivors:,.0f}"
)

production_col3.metric(
    "Expected harvest",
    f"{total_harvest:,.2f} kg"
)

show_money("Expected total sales revenue", total_revenue)

species_summary = pd.DataFrame({
    "Species": ["Rohu", "Catla"],
    "Fish stocked": [rohu["fish_count"], catla["fish_count"]],
    "Surviving fish": [rohu["survivors"], catla["survivors"]],
    "Harvest (kg)": [rohu["harvest_biomass"], catla["harvest_biomass"]],
    "Revenue (₹)": [rohu["revenue"], catla["revenue"]]
})

st.dataframe(
    species_summary.style.format({
        "Fish stocked": "{:,.0f}",
        "Surviving fish": "{:,.0f}",
        "Harvest (kg)": "{:,.2f}",
        "Revenue (₹)": "₹{:,.2f}"
    }),
    use_container_width=True
)

# =========================================================
# PROFIT AND BREAK-EVEN
# =========================================================

st.divider()

st.header("9. Profit and Loss Analysis")

net_profit = total_revenue - total_investment

if total_harvest > 0:
    cost_per_kg = total_investment / total_harvest
else:
    cost_per_kg = 0.0

if total_harvest > 0:
    average_selling_price = total_revenue / total_harvest
else:
    average_selling_price = 0.0

if total_fish > 0:
    profit_per_fish = net_profit / total_fish
else:
    profit_per_fish = 0.0

if total_harvest > 0:
    profit_per_kg = net_profit / total_harvest
else:
    profit_per_kg = 0.0

result_col1, result_col2, result_col3 = st.columns(3)

result_col1.metric(
    "Total investment",
    f"₹{total_investment:,.2f}"
)

result_col2.metric(
    "Sales revenue",
    f"₹{total_revenue:,.2f}"
)

result_col3.metric(
    "Net profit / loss",
    f"₹{net_profit:,.2f}",
    delta=f"₹{net_profit:,.2f}"
)

show_money("Net profit / loss", net_profit)
show_money("Cost per kg of harvested fish", cost_per_kg)
show_money("Average selling price per kg", average_selling_price)
show_money("Profit / loss per kg", profit_per_kg)
show_money("Profit / loss per stocked fish", profit_per_fish)

st.subheader("Break-even Selling Price")

if total_harvest > 0:
    break_even_price = total_investment / total_harvest

    show_money("Break-even price per kg", break_even_price)

    st.caption(
        "This is the average selling price per kg needed "
        "to recover the calculated investment."
    )
else:
    st.warning(
        "Enter valid seed, survival and target weight details "
        "to calculate the break-even price."
    )

if net_profit > 0:
    st.success("Your estimated farming result is PROFIT.")
elif net_profit < 0:
    st.error("Your estimated farming result is LOSS.")
else:
    st.info("Your estimated farming result is BREAK-EVEN.")

# =========================================================
# GROWTH AND FEED MONITORING
# =========================================================

st.divider()

st.header("10. Growth Monitoring")

st.write(
    "Record the average fish weight measured during sampling. "
    "Compare it with your target harvest weight."
)

growth_species = st.selectbox(
    "Select species for growth monitoring",
    ["Select species", "Rohu", "Catla"],
    key="growth_species"
)

if growth_species == "Rohu":
    selected_species = rohu
elif growth_species == "Catla":
    selected_species = catla
else:
    selected_species = None

if selected_species is not None:
    actual_average_weight = quantity_input(
        "Current average fish weight",
        "current_average_weight",
        "kg"
    )

    if selected_species["target_weight"] > 0:
        if actual_average_weight > 0:
            progress = (
                actual_average_weight
                / selected_species["target_weight"]
                * 100
            )

            st.metric(
                "Growth progress towards target",
                f"{progress:.1f}%"
            )

            st.progress(min(progress / 100, 1.0))

            if actual_average_weight >= selected_species["target_weight"]:
                st.success("Target fish weight achieved.")
            else:
                remaining = (
                    selected_species["target_weight"]
                    - actual_average_weight
                )

                st.info(
                    f"Remaining weight gain required: {remaining:.2f} kg"
                )
        else:
            st.caption("Enter a current average weight to view progress.")

# =========================================================
# FINAL VALIDATION AND FARM SUMMARY
# =========================================================

st.divider()

st.header("11. AquaAI Farm Summary")

if feed_type == "Select feed type":
    st.warning("Select a feed type to calculate estimated feed requirements.")

if total_seed_kg <= 0:
    st.warning("Enter the fish seed quantity for at least one species.")

if crop_acres <= 0:
    st.warning("Enter the pond area used for this crop.")

if duration_months <= 0:
    st.warning("Enter the growing duration.")

if total_harvest > 0 and total_investment > 0:
    st.subheader("Final Results")

    show_money("Total investment", total_investment)
    show_money("Total expected revenue", total_revenue)
    show_money("Expected net profit / loss", net_profit)

    st.write(f"Total harvest: {total_harvest:,.2f} kg")
    st.write(f"Estimated feed required: {estimated_total_feed:,.2f} kg")

    if estimated_fcr > 0:
        st.write(f"Estimated FCR: {estimated_fcr:.2f}")

    if actual_fcr is not None:
        st.write(f"Actual FCR: {actual_fcr:.2f}")

else:
    st.info(
        "Complete the farm inputs to see your final production "
        "and profit analysis."
    )

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown("""
<div style="text-align:center;color:#00695c;">
    <b>AquaAI Version 7.3</b><br>
    Smart decisions for better fish farming 🐟<br>
    <small>Calculations are estimates. Actual results depend on
    fish health, water quality, feed quality, survival and farm management.</small>
</div>
""", unsafe_allow_html=True)
