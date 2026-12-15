
import math
import streamlit as st
import pandas as pd

# ==========================================
# AQUAAI VERSION 7.3
# ROHU + CATLA FARMING CALCULATOR
# ZERO DEFAULTS + AUTOMATIC FCR + INDIAN CURRENCY WORDS
# ==========================================

st.set_page_config(
    page_title="AquaAI Fish Farming",
    page_icon="🐟",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e8f7ff, #effff2);
}
h1, h2, h3 {
    color: #075985;
}
div[data-testid="stMetric"] {
    background-color: rgba(255,255,255,0.85);
    padding: 12px;
    border-radius: 12px;
    border: 1px solid #cce7f5;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 1. INDIAN CURRENCY TO WORDS
# ==========================================

ONES = [
    "Zero", "One", "Two", "Three", "Four",
    "Five", "Six", "Seven", "Eight", "Nine",
    "Ten", "Eleven", "Twelve", "Thirteen",
    "Fourteen", "Fifteen", "Sixteen",
    "Seventeen", "Eighteen", "Nineteen"
]

TENS = [
    "", "", "Twenty", "Thirty", "Forty",
    "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"
]


def under_thousand(n):
    if n < 20:
        return ONES[n]

    if n < 100:
        result = TENS[n // 10]
        if n % 10:
            result += " " + ONES[n % 10]
        return result

    result = ONES[n // 100] + " Hundred"

    if n % 100:
        result += " " + under_thousand(n % 100)

    return result


def indian_number_words(n):
    if n == 0:
        return "Zero"

    if n < 0:
        return "Minus " + indian_number_words(abs(n))

    parts = []

    crore = n // 10000000
    n %= 10000000

    lakh = n // 100000
    n %= 100000

    thousand = n // 1000
    n %= 1000

    if crore:
        parts.append(indian_number_words(crore) + " Crore")

    if lakh:
        parts.append(under_thousand(lakh) + " Lakh")

    if thousand:
        parts.append(under_thousand(thousand) + " Thousand")

    if n:
        parts.append(under_thousand(n))

    return " ".join(parts)


def amount_in_words(amount):
    amount = round(float(amount), 2)

    negative = amount < 0
    amount = abs(amount)

    rupees = int(amount)
    paise = round((amount - rupees) * 100)

    if paise == 100:
        rupees += 1
        paise = 0

    words = "Rupees " + indian_number_words(rupees)

    if paise:
        words += " and " + indian_number_words(paise) + " Paise"

    words += " Only"

    if negative:
        words = "Minus " + words

    return words


def money_input(label, key, step=1000.0):
    value = st.number_input(
        label,
        min_value=0.0,
        value=0.0,
        step=step,
        key=key
    )

    st.caption(
        f"Amount entered: ₹{value:,.2f} | "
        f"{amount_in_words(value)}"
    )

    return value


def rate_input(label, key, step=1.0):
    value = st.number_input(
        label,
        min_value=0.0,
        value=0.0,
        step=step,
        key=key
    )

    st.caption(
        f"Rate entered: ₹{value:,.2f}/kg | "
        f"{amount_in_words(value)} per kg"
    )

    return value


def quantity_input(label, key, step=1.0):
    return st.number_input(
        label,
        min_value=0.0,
        value=0.0,
        step=step,
        key=key
    )


def show_money(label, amount):
    st.metric(label, f"₹{amount:,.2f}")
    st.caption(amount_in_words(amount))


def money_table(data):
    df = pd.DataFrame(data)
    if "Amount (₹)" in df.columns:
        df["Amount in words"] = df["Amount (₹)"].apply(
            amount_in_words
        )
        df["Amount (₹)"] = df["Amount (₹)"].apply(
            lambda x: f"₹{x:,.2f}"
        )
    return df


# ==========================================
# 2. TITLE
# ==========================================

st.title("🐟 AquaAI – Fish Farming Assistant")

st.subheader(
    "Version 7.3 | Rohu + Catla | Automatic FCR | "
    "Expenses | Growth | Profit"
)

st.info(
    "All numeric inputs start at zero. Enter your actual farm details. "
    "Financial amounts are displayed in Indian currency words."
)


# ==========================================
# 3. FARM AND POND DETAILS
# ==========================================

st.header("1. Farm and Pond Details")

c1, c2, c3 = st.columns(3)

with c1:
    pond_acres = quantity_input(
        "Pond area used (acres)", "pond_acres", 0.5
    )

with c2:
    farming_days = st.number_input(
        "Farming duration (days)",
        min_value=0,
        value=0,
        step=30,
        key="farming_days"
    )

with c3:
    farming_months = farming_days / 30.4375
    st.metric(
        "Approximate farming months",
        f"{farming_months:.1f}"
    )


# ==========================================
# 4. LEASE CALCULATION
# ==========================================

st.header("2. Annual Pond Lease Calculation")

c1, c2 = st.columns(2)

with c1:
    annual_lease = money_input(
        "Total annual pond lease (₹)",
        "annual_lease",
        10000
    )

    total_lease_acres = quantity_input(
        "Total leased pond area (acres)",
        "total_lease_acres",
        1
    )

with c2:
    lease_months = quantity_input(
        "Lease months allocated to this crop",
        "lease_months",
        1
    )

    lease_allocation_acres = quantity_input(
        "Acres allocated for this crop",
        "lease_allocation_acres",
        0.5
    )

lease_cost = 0.0

if lease_allocation_acres > total_lease_acres:
    if total_lease_acres > 0:
        st.error("Allocated area cannot exceed total leased area.")

elif total_lease_acres > 0:
    lease_cost = (
        annual_lease / total_lease_acres
        * lease_allocation_acres
        * lease_months / 12
    )

show_money("Lease allocated to this crop", lease_cost)


# ==========================================
# 5. FISH SEED DETAILS
# ==========================================

st.header("3. Fish Species and Seed Details")

st.subheader("🐟 Rohu Details")

r1, r2, r3 = st.columns(3)

with r1:
    rohu_seed_kg = quantity_input(
        "Rohu seed quantity (kg)", "rohu_seed_kg", 50
    )

with r2:
    rohu_pieces_per_kg = st.number_input(
        "Rohu pieces per kg",
        min_value=0,
        value=0,
        step=1,
        key="rohu_pieces"
    )

with r3:
    rohu_seed_price = rate_input(
        "Rohu seed price (₹/kg)", "rohu_seed_price", 5
    )

r4, r5, r6 = st.columns(3)

with r4:
    rohu_survival = st.slider(
        "Rohu survival (%)",
        0, 100, 0,
        key="rohu_survival"
    )

with r5:
    rohu_target = st.number_input(
        "Rohu target weight (grams)",
        min_value=0,
        value=0,
        step=100,
        key="rohu_target"
    )

with r6:
    rohu_selling_price = rate_input(
        "Rohu selling price (₹/kg)",
        "rohu_selling_price",
        5
    )

st.divider()

st.subheader("🐟 Catla Details")

k1, k2, k3 = st.columns(3)

with k1:
    catla_seed_kg = quantity_input(
        "Catla seed quantity (kg)", "catla_seed_kg", 50
    )

with k2:
    catla_pieces_per_kg = st.number_input(
        "Catla pieces per kg",
        min_value=0,
        value=0,
        step=1,
        key="catla_pieces"
    )

with k3:
    catla_seed_price = rate_input(
        "Catla seed price (₹/kg)", "catla_seed_price", 5
    )

k4, k5, k6 = st.columns(3)

with k4:
    catla_survival = st.slider(
        "Catla survival (%)",
        0, 100, 0,
        key="catla_survival"
    )

with k5:
    catla_target = st.number_input(
        "Catla target weight (grams)",
        min_value=0,
        value=0,
        step=100,
        key="catla_target"
    )

with k6:
    catla_selling_price = rate_input(
        "Catla selling price (₹/kg)",
        "catla_selling_price",
        5
    )


# ==========================================
# 6. SPECIES CALCULATIONS
# ==========================================

rohu_count = rohu_seed_kg * rohu_pieces_per_kg
catla_count = catla_seed_kg * catla_pieces_per_kg

rohu_initial_weight = (
    1000 / rohu_pieces_per_kg
    if rohu_pieces_per_kg > 0 else 0
)

catla_initial_weight = (
    1000 / catla_pieces_per_kg
    if catla_pieces_per_kg > 0 else 0
)

rohu_survivors = rohu_count * rohu_survival / 100
catla_survivors = catla_count * catla_survival / 100

rohu_initial_biomass = (
    rohu_survivors * rohu_initial_weight / 1000
)

catla_initial_biomass = (
    catla_survivors * catla_initial_weight / 1000
)

rohu_harvest = (
    rohu_survivors * rohu_target / 1000
)

catla_harvest = (
    catla_survivors * catla_target / 1000
)

rohu_gain = max(0, rohu_harvest - rohu_initial_biomass)
catla_gain = max(0, catla_harvest - catla_initial_biomass)

total_harvest = rohu_harvest + catla_harvest
total_survivors = rohu_survivors + catla_survivors

total_initial_biomass = (
    rohu_initial_biomass + catla_initial_biomass
)

total_weight_gain = rohu_gain + catla_gain

seed_cost = (
    rohu_seed_kg * rohu_seed_price
    + catla_seed_kg * catla_seed_price
)

if rohu_seed_kg > 0 and rohu_pieces_per_kg == 0:
    st.warning("Enter Rohu pieces per kg.")

if catla_seed_kg > 0 and catla_pieces_per_kg == 0:
    st.warning("Enter Catla pieces per kg.")

if rohu_seed_kg > 0 and rohu_target <= rohu_initial_weight:
    st.warning("Rohu target weight must exceed starting weight.")

if catla_seed_kg > 0 and catla_target <= catla_initial_weight:
    st.warning("Catla target weight must exceed starting weight.")


# ==========================================
# 7. FEED TYPE AND AUTOMATIC ESTIMATED FCR
# ==========================================

st.header("4. Feed Selection and Automatic Estimated FCR")

feed_type = st.selectbox(
    "Select feed type",
    [
        "Both traditional and commercial",
        "Traditional feed only",
        "Commercial feed only"
    ],
    index=None,
    placeholder="Select your feed type"
)

commercial_percentage = 0
traditional_percentage = 0

if feed_type == "Both traditional and commercial":

    commercial_percentage = st.slider(
        "Commercial feed percentage",
        0, 100, 0
    )

    traditional_percentage = 100 - commercial_percentage

elif feed_type == "Traditional feed only":

    traditional_percentage = 100

elif feed_type == "Commercial feed only":

    commercial_percentage = 100


st.subheader("Automatic FCR planning assumptions")

st.caption(
    "Illustrative planning values. These are not guaranteed FCRs. "
    "Actual FCR depends on feed quality, pond conditions, fish health "
    "and feeding management."
)

# Planning assumptions
ROHU_TRADITIONAL_FCR = 2.5
ROHU_COMMERCIAL_FCR = 1.6

CATLA_TRADITIONAL_FCR = 2.4
CATLA_COMMERCIAL_FCR = 1.7

rohu_estimated_fcr = 0.0
catla_estimated_fcr = 0.0

if feed_type is not None:

    rohu_estimated_fcr = (
        traditional_percentage / 100 * ROHU_TRADITIONAL_FCR
        + commercial_percentage / 100 * ROHU_COMMERCIAL_FCR
    )

    catla_estimated_fcr = (
        traditional_percentage / 100 * CATLA_TRADITIONAL_FCR
        + commercial_percentage / 100 * CATLA_COMMERCIAL_FCR
    )

fcr1, fcr2 = st.columns(2)

with fcr1:
    st.metric(
        "Rohu estimated FCR",
        f"{rohu_estimated_fcr:.2f}"
    )

with fcr2:
    st.metric(
        "Catla estimated FCR",
        f"{catla_estimated_fcr:.2f}"
    )

rohu_planned_feed = rohu_gain * rohu_estimated_fcr
catla_planned_feed = catla_gain * catla_estimated_fcr

total_feed = rohu_planned_feed + catla_planned_feed


# ==========================================
# 8. FEED MIX AND FEED COST
# ==========================================

st.subheader("Feed ingredients and prices")

rice_bran_percentage = st.slider(
    "Rice bran percentage in traditional feed",
    0, 100, 0
)

groundnut_percentage = 100 - rice_bran_percentage

f1, f2, f3 = st.columns(3)

with f1:
    rice_bran_price = rate_input(
        "Rice bran price (₹/kg)", "rice_bran_price"
    )

with f2:
    groundnut_price = rate_input(
        "Groundnut cake price (₹/kg)", "groundnut_price"
    )

with f3:
    commercial_price = rate_input(
        "Commercial pellet price (₹/kg)", "commercial_price"
    )

commercial_feed = (
    total_feed * commercial_percentage / 100
)

traditional_feed = (
    total_feed * traditional_percentage / 100
)

rice_bran = (
    traditional_feed * rice_bran_percentage / 100
)

groundnut_cake = (
    traditional_feed * groundnut_percentage / 100
)

rice_bran_cost = rice_bran * rice_bran_price
groundnut_cost = groundnut_cake * groundnut_price
commercial_cost = commercial_feed * commercial_price

total_feed_cost = (
    rice_bran_cost + groundnut_cost + commercial_cost
)


# ==========================================
# 9. ACTUAL FEED AND ACTUAL FCR
# ==========================================

st.header("5. Actual Feed Consumption and Actual FCR")

st.info(
    "Enter the total feed actually consumed since stocking "
    "and the current sampled average weight of your fish. "
    "AquaAI calculates actual biomass gain and actual FCR."
)

actual_days = st.number_input(
    "Days completed since stocking",
    min_value=0,
    max_value=max(0, int(farming_days)),
    value=0,
    step=15,
    key="actual_days"
)

actual_feed_consumed = quantity_input(
    "Total actual feed consumed (kg)",
    "actual_feed_consumed",
    10
)

actual_rohu_weight = 0.0
actual_catla_weight = 0.0

if rohu_seed_kg > 0:
    actual_rohu_weight = quantity_input(
        "Rohu current average sample weight (grams)",
        "actual_rohu_weight",
        10
    )

if catla_seed_kg > 0:
    actual_catla_weight = quantity_input(
        "Catla current average sample weight (grams)",
        "actual_catla_weight",
        10
    )

actual_rohu_gain = 0.0
actual_catla_gain = 0.0

if actual_rohu_weight > rohu_initial_weight:
    actual_rohu_gain = (
        rohu_survivors
        * (actual_rohu_weight - rohu_initial_weight)
        / 1000
    )

if actual_catla_weight > catla_initial_weight:
    actual_catla_gain = (
        catla_survivors
        * (actual_catla_weight - catla_initial_weight)
        / 1000
    )

actual_biomass_gain = actual_rohu_gain + actual_catla_gain

actual_fcr = (
    actual_feed_consumed / actual_biomass_gain
    if actual_biomass_gain > 0 else None
)

st.subheader("Actual FCR result")

a1, a2, a3 = st.columns(3)

a1.metric(
    "Actual feed consumed",
    f"{actual_feed_consumed:,.1f} kg"
)

a2.metric(
    "Measured biomass gain",
    f"{actual_biomass_gain:,.1f} kg"
)

a3.metric(
    "Actual FCR",
    f"{actual_fcr:.2f}" if actual_fcr is not None else "Not available"
)

if actual_fcr is not None and feed_type is not None:

    planned_gain = total_weight_gain

    estimated_combined_fcr = (
        total_feed / planned_gain
        if planned_gain > 0 else 0
    )

    if estimated_combined_fcr > 0:

        difference = actual_fcr - estimated_combined_fcr

        st.write(
            f"Estimated combined FCR: **{estimated_combined_fcr:.2f}**"
        )

        if difference < -0.05:
            st.success(
                "Actual FCR is lower than estimated FCR. "
                "Your measured feed efficiency is better."
            )

        elif difference > 0.05:
            st.warning(
                "Actual FCR is higher than estimated FCR. "
                "Check feed wastage, water quality, fish health "
                "and feeding management."
            )

        else:
            st.info("Actual FCR is close to the estimated FCR.")

st.caption(
    "Actual FCR is meaningful only when feed consumed and biomass gain "
    "refer to the same period and the same fish population."
)


# ==========================================
# 10. EXPENSE ENTRIES
# ==========================================

st.header("6. 💰 Total Expense Entries")

st.info(
    "Enter your expected or actual expenses. "
    "Each amount is displayed in figures and Indian currency words."
)

e1, e2, e3 = st.columns(3)

with e1:
    labour_cost = money_input(
        "Labour expenses (₹)", "labour_cost"
    )

with e2:
    electricity_cost = money_input(
        "Electricity and aeration (₹)", "electricity_cost"
    )

with e3:
    diesel_cost = money_input(
        "Diesel and fuel (₹)", "diesel_cost"
    )

e4, e5, e6 = st.columns(3)

with e4:
    medicine_cost = money_input(
        "Medicine and water treatment (₹)", "medicine_cost"
    )

with e5:
    pond_preparation_cost = money_input(
        "Pond preparation (₹)", "pond_preparation_cost"
    )

with e6:
    fertilizer_cost = money_input(
        "Fertilizer and pond manure (₹)", "fertilizer_cost"
    )

e7, e8, e9 = st.columns(3)

with e7:
    equipment_cost = money_input(
        "Equipment and maintenance (₹)", "equipment_cost"
    )

with e8:
    harvesting_cost = money_input(
        "Harvesting expenses (₹)", "harvesting_cost"
    )

with e9:
    transport_cost = money_input(
        "Transportation expenses (₹)", "transport_cost"
    )

other_cost = money_input(
    "Miscellaneous expenses (₹)", "other_cost"
)

operating_expenses = (
    labour_cost
    + electricity_cost
    + diesel_cost
    + medicine_cost
    + pond_preparation_cost
    + fertilizer_cost
    + equipment_cost
    + harvesting_cost
    + transport_cost
    + other_cost
)

total_other_expenses = lease_cost + operating_expenses

expense_table = money_table({
    "Expense category": [
        "Pond lease allocation",
        "Labour",
        "Electricity and aeration",
        "Diesel and fuel",
        "Medicine and water treatment",
        "Pond preparation",
        "Fertilizer and pond manure",
        "Equipment and maintenance",
        "Harvesting",
        "Transportation",
        "Miscellaneous"
    ],
    "Amount (₹)": [
        lease_cost,
        labour_cost,
        electricity_cost,
        diesel_cost,
        medicine_cost,
        pond_preparation_cost,
        fertilizer_cost,
        equipment_cost,
        harvesting_cost,
        transport_cost,
        other_cost
    ]
})

st.subheader("Expense summary")

st.dataframe(
    expense_table,
    use_container_width=True,
    hide_index=True
)

x1, x2 = st.columns(2)

with x1:
    show_money("Total operating expenses", operating_expenses)

with x2:
    show_money("Lease + operating expenses", total_other_expenses)


# ==========================================
# 11. TOTAL INVESTMENT
# ==========================================

total_investment = (
    seed_cost + total_feed_cost + total_other_expenses
)


# ==========================================
# 12. PRODUCTION ANALYSIS
# ==========================================

st.header("7. 🐟 Production Analysis")

p1, p2, p3, p4 = st.columns(4)

p1.metric(
    "Total fish stocked",
    f"{rohu_count + catla_count:,.0f}"
)

p2.metric(
    "Expected surviving fish",
    f"{total_survivors:,.0f}"
)

p3.metric(
    "Total expected harvest",
    f"{total_harvest:,.1f} kg"
)

p4.metric(
    "Total biomass gain",
    f"{total_weight_gain:,.1f} kg"
)

production_table = pd.DataFrame({
    "Species": ["Rohu", "Catla"],
    "Seed quantity (kg)": [rohu_seed_kg, catla_seed_kg],
    "Fish stocked": [rohu_count, catla_count],
    "Expected survivors": [rohu_survivors, catla_survivors],
    "Initial weight (g)": [rohu_initial_weight, catla_initial_weight],
    "Target weight (g)": [rohu_target, catla_target],
    "Expected harvest (kg)": [rohu_harvest, catla_harvest]
})

st.dataframe(
    production_table,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 13. FEED REQUIREMENTS
# ==========================================

st.header("8. 🌾 Feed Requirements")

average_daily_feed = (
    total_feed / farming_days
    if farming_days > 0 else 0
)

f1, f2, f3 = st.columns(3)

f1.metric("Planned total feed", f"{total_feed:,.1f} kg")
f2.metric("Average feed per day", f"{average_daily_feed:,.2f} kg")

f3.metric(
    "Feed cost per kg harvested",
    f"₹{total_feed_cost / total_harvest:,.2f}"
    if total_harvest > 0 else "₹0.00"
)

feed_table = pd.DataFrame({
    "Feed type": [
        "Commercial pellets",
        "Rice bran",
        "Groundnut cake"
    ],
    "Quantity (kg)": [
        commercial_feed,
        rice_bran,
        groundnut_cake
    ],
    "Cost (₹)": [
        f"₹{commercial_cost:,.2f}",
        f"₹{rice_bran_cost:,.2f}",
        f"₹{groundnut_cost:,.2f}"
    ],
    "Cost in words": [
        amount_in_words(commercial_cost),
        amount_in_words(rice_bran_cost),
        amount_in_words(groundnut_cost)
    ]
})

st.dataframe(
    feed_table,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 14. INVESTMENT ANALYSIS
# ==========================================

st.header("9. 💵 Complete Investment Analysis")

investment_table = money_table({
    "Expense": [
        "Rohu seed",
        "Catla seed",
        "Rice bran",
        "Groundnut cake",
        "Commercial pellets",
        "Pond lease allocation",
        "Labour",
        "Electricity and aeration",
        "Diesel and fuel",
        "Medicine and water treatment",
        "Pond preparation",
        "Fertilizer and pond manure",
        "Equipment and maintenance",
        "Harvesting",
        "Transportation",
        "Miscellaneous"
    ],
    "Amount (₹)": [
        rohu_seed_kg * rohu_seed_price,
        catla_seed_kg * catla_seed_price,
        rice_bran_cost,
        groundnut_cost,
        commercial_cost,
        lease_cost,
        labour_cost,
        electricity_cost,
        diesel_cost,
        medicine_cost,
        pond_preparation_cost,
        fertilizer_cost,
        equipment_cost,
        harvesting_cost,
        transport_cost,
        other_cost
    ]
})

st.dataframe(
    investment_table,
    use_container_width=True,
    hide_index=True
)

show_money("Total farming investment", total_investment)


# ==========================================
# 15. PROFIT ANALYSIS
# ==========================================

st.header("10. 📊 Expected Profit Analysis")

rohu_revenue = rohu_harvest * rohu_selling_price
catla_revenue = catla_harvest * catla_selling_price

total_revenue = rohu_revenue + catla_revenue
total_profit = total_revenue - total_investment

profit_per_fish = (
    total_profit / total_survivors
    if total_survivors > 0 else 0
)

profit_per_kg = (
    total_profit / total_harvest
    if total_harvest > 0 else 0
)

break_even_price = (
    total_investment / total_harvest
    if total_harvest > 0 else 0
)

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue > 0 else 0
)

q1, q2, q3 = st.columns(3)

with q1:
    show_money("Total sales revenue", total_revenue)

with q2:
    show_money("Total investment", total_investment)

with q3:
    show_money("Expected profit / loss", total_profit)
    st.caption(f"Profit margin: {profit_margin:.2f}%")

q1, q2, q3 = st.columns(3)

with q1:
    show_money("Profit per harvested fish", profit_per_fish)

with q2:
    show_money("Profit per kg harvested", profit_per_kg)

with q3:
    show_money("Break-even price (blended)", break_even_price)
    st.caption("Per kg harvested")

revenue_table = money_table({
    "Species": ["Rohu", "Catla"],
    "Harvest (kg)": [rohu_harvest, catla_harvest],
    "Selling price (₹)": [
        rohu_selling_price,
        catla_selling_price
    ],
    "Amount (₹)": [
        rohu_revenue,
        catla_revenue
    ]
})

st.subheader("Species-wise sales revenue")

st.dataframe(
    revenue_table,
    use_container_width=True,
    hide_index=True
)

if total_profit > 0:
    st.success("The estimated farming cycle is profitable.")
elif total_profit < 0:
    st.error("The estimated farming cycle shows a loss.")
else:
    st.warning("The estimated farming cycle is at break-even.")


# ==========================================
# 16. GOVERNMENT GROWTH REFERENCES
# ==========================================

st.header("11. 📈 Aquaculture Growth Comparison")

reference_table = pd.DataFrame({
    "Species": ["Rohu", "Catla"],
    "Reference harvest weight (g)": [1000, 1100],
    "Reference duration (days)": [270, 270],
    "Reference source": [
        "Vikaspedia – Production of Major Carps",
        "Vikaspedia – Production of Major Carps"
    ]
})

st.write(
    "These are illustrative comparison assumptions, "
    "not guaranteed harvest results."
)

st.dataframe(
    reference_table,
    use_container_width=True,
    hide_index=True
)

st.markdown(
    "[Open government-supported aquaculture reference]"
    "(https://education.vikaspedia.in/viewcontent/agriculture/fisheries/"
    "package-of-aquaculture-practices-fisheries-1/production-of-major-carps)"
)

st.markdown(
    "[Open NFDB Mission Fingerling publication]"
    "(https://nfdb.gov.in/PDF/E%20Publications/9%20Mission%20Fingerling%202017.pdf)"
)


# ==========================================
# 17. REQUIRED GROWTH SCHEDULE
# ==========================================

st.header("12. Required Growth Schedule")


def required_growth(start_weight, target_weight, days):

    if (
        start_weight <= 0
        or target_weight <= start_weight
        or days <= 0
    ):
        return None

    sgr = math.log(target_weight / start_weight) / days * 100

    milestones = list(range(0, int(days) + 1, 30))

    if not milestones or milestones[-1] != int(days):
        milestones.append(int(days))

    rows = []

    for day in milestones:
        weight = start_weight * math.exp(sgr / 100 * day)

        rows.append({
            "Day": day,
            "Required weight (g)": round(weight, 1)
        })

    return sgr, pd.DataFrame(rows)


if rohu_seed_kg > 0:

    st.subheader("Rohu target growth curve")

    result = required_growth(
        rohu_initial_weight,
        rohu_target,
        farming_days
    )

    if result:
        st.metric("Rohu required SGR", f"{result[0]:.3f}% per day")

        st.dataframe(
            result[1],
            use_container_width=True,
            hide_index=True
        )

if catla_seed_kg > 0:

    st.subheader("Catla target growth curve")

    result = required_growth(
        catla_initial_weight,
        catla_target,
        farming_days
    )

    if result:
        st.metric("Catla required SGR", f"{result[0]:.3f}% per day")

        st.dataframe(
            result[1],
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# 18. ACTUAL GROWTH MONITORING
# ==========================================

st.header("13. Actual Fish Growth Monitoring")


def growth_assessment(
    species,
    start_weight,
    target_weight,
    actual_weight,
    days
):

    if days <= 0:
        st.info(f"{species}: Enter a sampling day to assess growth.")
        return

    if actual_weight <= 0:
        st.warning(f"{species}: Enter the actual sample weight.")
        return

    if target_weight <= start_weight or farming_days <= 0:
        st.warning(f"{species}: Enter valid target weight and duration.")
        return

    required_sgr = (
        math.log(target_weight / start_weight)
        / farming_days * 100
    )

    required_today = (
        start_weight * math.exp(required_sgr / 100 * days)
    )

    actual_sgr = (
        math.log(actual_weight / start_weight) / days * 100
        if actual_weight > start_weight else 0
    )

    a1, a2, a3 = st.columns(3)

    a1.metric("Actual average weight", f"{actual_weight:.1f} g")
    a2.metric("Required weight today", f"{required_today:.1f} g")
    a3.metric("Actual SGR", f"{actual_sgr:.3f}%")

    if actual_weight >= required_today * 0.95:
        st.success(f"{species}: On track or ahead of target.")
    elif actual_weight >= required_today * 0.80:
        st.warning(f"{species}: Slightly behind target.")
    else:
        st.error(f"{species}: Significantly behind target.")

    if actual_weight >= target_weight:
        st.success(f"{species}: Target weight reached.")

    elif actual_sgr > 0:
        remaining = (
            math.log(target_weight / actual_weight)
            / math.log(1 + actual_sgr / 100)
        )

        estimated_total = days + remaining

        st.metric(
            f"{species} estimated total days to target",
            f"{estimated_total:.0f} days"
        )

        if estimated_total <= farming_days:
            st.success("Current measured growth suggests target may be reached on time.")
        else:
            st.warning("Current measured growth projects a later harvest.")

    else:
        st.warning("Growth rate is not positive enough to estimate a target date.")


if rohu_seed_kg > 0:
    growth_assessment(
        "Rohu",
        rohu_initial_weight,
        rohu_target,
        actual_rohu_weight,
        actual_days
    )

if catla_seed_kg > 0:
    growth_assessment(
        "Catla",
        catla_initial_weight,
        catla_target,
        actual_catla_weight,
        actual_days
    )


# ==========================================
# 19. IMPORTANT FARMING NOTES
# ==========================================

st.header("14. Important Farming Notes")

st.warning("""
1. All numeric input fields start at zero.
2. Estimated FCR values are planning assumptions.
3. Actual FCR is calculated from actual feed consumed and measured biomass gain.
4. Actual feed and biomass gain must refer to the same period.
5. The same survival percentage is used to estimate surviving fish.
6. Feed wastage and mortality timing can change actual FCR.
7. Growth estimates are not guaranteed results.
8. Monitor dissolved oxygen, pH, temperature and fish health.
9. Enter all expenses to calculate realistic profit.
10. Consult a fisheries expert for disease diagnosis and treatment.
""")

st.caption(
    "AquaAI Version 7.3 | Automatic Estimated FCR | Actual FCR | "
    "Indian Currency Words | Rohu + Catla"
)
