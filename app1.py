
import math
import streamlit as st
import pandas as pd

# ==========================================
# AQUAAI VERSION 7.1
# ROHU + CATLA FARMING CALCULATOR
# ==========================================

def number_to_indian_words(number):
    number = int(round(number))

    if number == 0:
        return "Zero Rupees Only"

    ones = [
        "", "One", "Two", "Three", "Four", "Five",
        "Six", "Seven", "Eight", "Nine", "Ten",
        "Eleven", "Twelve", "Thirteen", "Fourteen",
        "Fifteen", "Sixteen", "Seventeen", "Eighteen",
        "Nineteen"
    ]

    tens = [
        "", "", "Twenty", "Thirty", "Forty",
        "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"
    ]

    def under_thousand(n):
        words = []

        if n >= 100:
            words.extend([ones[n // 100], "Hundred"])
            n %= 100

        if n >= 20:
            words.append(tens[n // 10])
            n %= 10

        if n > 0:
            words.append(ones[n])

        return " ".join(words)

    parts = []

    for value, name in [
        (10000000, "Crore"),
        (100000, "Lakh"),
        (1000, "Thousand"),
        (1, "")
    ]:
        if number >= value:
            quotient = number // value
            number %= value

            if value == 1:
                parts.append(under_thousand(quotient))
            else:
                parts.append(under_thousand(quotient) + " " + name)

    return " ".join(parts) + " Rupees Only"

st.set_page_config(
    page_title="AquaAI Fish Farming",
    page_icon="🐟",
    layout="wide"
)

  st.markdown(""" <style>  /* Main application background */ .stApp {     background: linear-gradient(135deg, #e8f7ff, #effff2); }  /* Make all headings clearly visible */ h1, h2, h3, h4, h5, h6, div[data-testid="stHeading"] h1, div[data-testid="stHeading"] h2, div[data-testid="stHeading"] h3, div[data-testid="stMarkdownContainer"] h1, div[data-testid="stMarkdownContainer"] h2, div[data-testid="stMarkdownContainer"] h3 {     color: #075985 !important;     opacity: 1 !important;     font-weight: 800 !important; }  /* Main title */ h1 {     font-size: 2rem !important; }  /* Section headings */ h2 {     font-size: 1.55rem !important; }  /* Subsection headings */ h3 {     font-size: 1.25rem !important; }  /* Improve normal text visibility */ .stApp, .stApp p, .stApp label, .stApp span {     opacity: 1; }  /* Metric cards */ div[data-testid="stMetric"] {     background-color: rgba(255,255,255,0.95);     padding: 12px;     border-radius: 12px;     border: 1px solid #cce7f5; }  /* Mobile screen improvements */ @media screen and (max-width: 768px) {      .block-container {         padding: 1rem 0.8rem !important;     }      h1 {         font-size: 1.55rem !important;         line-height: 1.3 !important;     }      h2 {         font-size: 1.3rem !important;         line-height: 1.4 !important;     }      h3 {         font-size: 1.1rem !important;     }      div[data-testid="stMetric"] {         padding: 8px;     } }  </style> """, unsafe_allow_html=True)(""" <style>  /* Main application background */ .stApp {     background: linear-gradient(135deg, #e8f7ff, #effff2); }  /* Make all headings clearly visible */ h1, h2, h3, h4, h5, h6, div[data-testid="stHeading"] h1, div[data-testid="stHeading"] h2, div[data-testid="stHeading"] h3, div[data-testid="stMarkdownContainer"] h1, div[data-testid="stMarkdownContainer"] h2, div[data-testid="stMarkdownContainer"] h3 {     color: #075985 !important;     opacity: 1 !important;     font-weight: 800 !important; }  /* Main title */ h1 {     font-size: 2rem !important; }  /* Section headings */ h2 {     font-size: 1.55rem !important; }  /* Subsection headings */ h3 {     font-size: 1.25rem !important; }  /* Improve normal text visibility */ .stApp, .stApp p, .stApp label, .stApp span {     opacity: 1; }  /* Metric cards */ div[data-testid="stMetric"] {     background-color: rgba(255,255,255,0.95);     padding: 12px;     border-radius: 12px;     border: 1px solid #cce7f5; }  /* Mobile screen improvements */ @media screen and (max-width: 768px) {      .block-container {         padding: 1rem 0.8rem !important;     }      h1 {         font-size: 1.55rem !important;         line-height: 1.3 !important;     }      h2 {         font-size: 1.3rem !important;         line-height: 1.4 !important;     }      h3 {         font-size: 1.1rem !important;     }      div[data-testid="stMetric"] {         padding: 8px;     } }  </style> """, unsafe_allow_html=True)("""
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

st.title("🐟 AquaAI – Fish Farming Assistant")
st.subheader(
    "Version 7.1 | Rohu + Catla | Production, Feed, Expenses, Growth & Profit"
)

st.info(
    "Calculate fish production, feed requirements, pond lease, "
    "individual farming expenses, growth performance and expected profit."
)

# ==========================================
# 1. FARM AND POND DETAILS
# ==========================================

st.header("1. Farm and Pond Details")

c1, c2, c3 = st.columns(3)

with c1:
    pond_acres = st.number_input(
        "Pond area used (acres)",
        min_value=0.1,
        value=8.0,
        step=0.5
    )

with c2:
    farming_days = st.number_input(
        "Farming duration (days)",
        min_value=1,
        value=180,
        step=30
    )

with c3:
    farming_months = farming_days / 30.4375
    st.metric(
        "Approximate farming months",
        f"{farming_months:.1f}"
    )

# ==========================================
# 2. ANNUAL LEASE CALCULATION
# ==========================================

st.header("2. Annual Pond Lease Calculation")

c1, c2 = st.columns(2)

with c1:
    annual_lease = st.number_input(
        "Total annual pond lease (₹)",
        min_value=0.0,
        value=500000.0,
        step=10000.0
    )

    total_lease_acres = st.number_input(
        "Total leased pond area (acres)",
        min_value=0.1,
        value=23.0,
        step=1.0
    )

with c2:
    lease_months = st.number_input(
        "Lease months allocated to this crop",
        min_value=1.0,
        max_value=24.0,
        value=6.0,
        step=1.0
    )

    lease_allocation_acres = st.number_input(
        "Acres allocated for this crop",
        min_value=0.1,
        value=8.0,
        step=0.5
    )

if lease_allocation_acres > total_lease_acres:
    st.error("Allocated pond area cannot exceed total leased area.")
    st.stop()

annual_lease_per_acre = annual_lease / total_lease_acres

lease_cost = (
    annual_lease_per_acre
    * lease_allocation_acres
    * lease_months / 12
)

st.success(
    f"Lease allocated to this crop: ₹{lease_cost:,.2f}"
)

st.caption(
    "This is an accounting allocation based on pond area and crop duration. "
    "It is not necessarily the actual cash payment made during this crop."
)

# ==========================================
# 3. SPECIES AND SEED DETAILS
# ==========================================

st.header("3. Fish Species and Seed Details")

st.write(
    "Enter zero seed quantity for a species you are not stocking."
)

st.subheader("🐟 Rohu Details")

r1, r2, r3 = st.columns(3)

with r1:
    rohu_seed_kg = st.number_input(
        "Rohu seed quantity (kg)",
        min_value=0.0,
        value=500.0,
        step=50.0
    )

with r2:
    rohu_pieces_per_kg = st.number_input(
        "Rohu pieces per kg",
        min_value=1,
        value=10,
        step=1
    )

with r3:
    rohu_seed_price = st.number_input(
        "Rohu seed price (₹/kg)",
        min_value=0.0,
        value=90.0,
        step=5.0
    )

r4, r5, r6 = st.columns(3)

with r4:
    rohu_survival = st.slider(
        "Rohu survival (%)",
        1,
        100,
        90,
        key="rohu_survival"
    )

with r5:
    rohu_target = st.number_input(
        "Rohu target weight (grams)",
        min_value=1,
        value=1000,
        step=100
    )

with r6:
    rohu_selling_price = st.number_input(
        "Rohu selling price (₹/kg)",
        min_value=0.0,
        value=120.0,
        step=5.0
    )

st.divider()

st.subheader("🐟 Catla Details")

k1, k2, k3 = st.columns(3)

with k1:
    catla_seed_kg = st.number_input(
        "Catla seed quantity (kg)",
        min_value=0.0,
        value=0.0,
        step=50.0
    )

with k2:
    catla_pieces_per_kg = st.number_input(
        "Catla pieces per kg",
        min_value=1,
        value=10,
        step=1
    )

with k3:
    catla_seed_price = st.number_input(
        "Catla seed price (₹/kg)",
        min_value=0.0,
        value=90.0,
        step=5.0
    )

k4, k5, k6 = st.columns(3)

with k4:
    catla_survival = st.slider(
        "Catla survival (%)",
        1,
        100,
        90,
        key="catla_survival"
    )

with k5:
    catla_target = st.number_input(
        "Catla target weight (grams)",
        min_value=1,
        value=1100,
        step=100
    )

with k6:
    catla_selling_price = st.number_input(
        "Catla selling price (₹/kg)",
        min_value=0.0,
        value=130.0,
        step=5.0
    )

# ==========================================
# 4. SPECIES CALCULATIONS
# ==========================================

rohu_count = rohu_seed_kg * rohu_pieces_per_kg
catla_count = catla_seed_kg * catla_pieces_per_kg

rohu_initial_weight = 1000 / rohu_pieces_per_kg
catla_initial_weight = 1000 / catla_pieces_per_kg

rohu_survivors = rohu_count * rohu_survival / 100
catla_survivors = catla_count * catla_survival / 100

rohu_initial_biomass = (
    rohu_survivors * rohu_initial_weight / 1000
)

catla_initial_biomass = (
    catla_survivors * catla_initial_weight / 1000
)

rohu_harvest = rohu_survivors * rohu_target / 1000
catla_harvest = catla_survivors * catla_target / 1000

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

if total_survivors <= 0:
    st.error("Enter seed quantity for at least one fish species.")
    st.stop()

if rohu_seed_kg > 0 and rohu_target <= rohu_initial_weight:
    st.error("Rohu target weight must exceed its starting weight.")
    st.stop()

if catla_seed_kg > 0 and catla_target <= catla_initial_weight:
    st.error("Catla target weight must exceed its starting weight.")
    st.stop()

# ==========================================
# 5. FEED CALCULATION
# ==========================================

st.header("4. Feed Selection and Feed Cost")

fcr = st.number_input(
    "Expected Feed Conversion Ratio (FCR)",
    min_value=0.1,
    value=1.8,
    step=0.1
)

feed_type = st.selectbox(
    "Select feed type",
    [
        "Both traditional and commercial",
        "Traditional feed only",
        "Commercial feed only"
    ]
)

if feed_type == "Both traditional and commercial":
    commercial_percentage = st.slider(
        "Commercial feed percentage",
        0,
        100,
        50
    )
elif feed_type == "Commercial feed only":
    commercial_percentage = 100
else:
    commercial_percentage = 0

traditional_percentage = 100 - commercial_percentage

rice_bran_percentage = st.slider(
    "Rice bran percentage in traditional feed",
    0,
    100,
    50
)

groundnut_percentage = 100 - rice_bran_percentage

f1, f2, f3 = st.columns(3)

with f1:
    rice_bran_price = st.number_input(
        "Rice bran price (₹/kg)",
        min_value=0.0,
        value=20.0,
        step=1.0
    )

with f2:
    groundnut_price = st.number_input(
        "Groundnut cake price (₹/kg)",
        min_value=0.0,
        value=30.0,
        step=1.0
    )

with f3:
    commercial_price = st.number_input(
        "Commercial pellet price (₹/kg)",
        min_value=0.0,
        value=35.0,
        step=1.0
    )

total_feed = total_weight_gain * fcr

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
    rice_bran_cost
    + groundnut_cost
    + commercial_cost
)

# ==========================================
# 6. TOTAL EXPENSE ENTRIES
# ==========================================

st.header("5. 💰 Total Expense Entries")

st.info(
    "Enter your expected or actual expenses separately. "
    "All entries are automatically included in the investment and profit calculation."
)

st.subheader("Farm operating expenses")

e1, e2, e3 = st.columns(3)

with e1:
    labour_cost = st.number_input(
        "Labour expenses (₹)",
        min_value=0.0,
        value=0.0,
        step=1000.0,
        key="labour_cost"
    )

with e2:
    electricity_cost = st.number_input(
        "Electricity and aeration (₹)",
        min_value=0.0,
        value=0.0,
        step=1000.0,
        key="electricity_cost"
    )

with e3:
    diesel_cost = st.number_input(
        "Diesel and fuel (₹)",
        min_value=0.0,
        value=0.0,
        step=1000.0,
        key="diesel_cost"
    )

e4, e5, e6 = st.columns(3)

with e4:
    medicine_cost = st.number_input(
        "Medicine and water treatment (₹)",
        min_value=0.0,
        value=0.0,
        step=1000.0,
        key="medicine_cost"
    )

with e5:
    pond_preparation_cost = st.number_input(
        "Pond preparation (₹)",
        min_value=0.0,
        value=0.0,
        step=1000.0,
        key="pond_preparation_cost"
    )

with e6:
    fertilizer_cost = st.number_input(
        "Fertilizer and pond manure (₹)",
        min_value=0.0,
        value=0.0,
        step=1000.0,
        key="fertilizer_cost"
    )

e7, e8, e9 = st.columns(3)

with e7:
    equipment_cost = st.number_input(
        "Equipment and maintenance (₹)",
        min_value=0.0,
        value=0.0,
        step=1000.0,
        key="equipment_cost"
    )

with e8:
    harvesting_cost = st.number_input(
        "Harvesting expenses (₹)",
        min_value=0.0,
        value=0.0,
        step=1000.0,
        key="harvesting_cost"
    )

with e9:
    transport_cost = st.number_input(
        "Transportation expenses (₹)",
        min_value=0.0,
        value=0.0,
        step=1000.0,
        key="transport_cost"
    )

other_cost = st.number_input(
    "Miscellaneous expenses (₹)",
    min_value=0.0,
    value=0.0,
    step=1000.0,
    key="other_cost"
)

# Calculate operating expenses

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

# Expense summary

expense_table = pd.DataFrame({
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
    st.metric(
        "Total operating expenses",
        f"₹{operating_expenses:,.2f}"
    )

with x2:
    st.metric(
        "Lease + operating expenses",
        f"₹{total_other_expenses:,.2f}"
    )

# ==========================================
# 7. TOTAL INVESTMENT
# ==========================================

total_investment = (
    seed_cost
    + total_feed_cost
    + total_other_expenses
)

# ==========================================
# 8. PRODUCTION ANALYSIS
# ==========================================

st.header("6. 🐟 Production Analysis")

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
    "Target weight (g)": [rohu_target, catla_target],
    "Expected harvest (kg)": [rohu_harvest, catla_harvest]
})

st.dataframe(
    production_table,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 9. FEED ANALYSIS
# ==========================================

st.header("7. 🌾 Feed Requirements")

average_daily_feed = total_feed / farming_days

f1, f2, f3 = st.columns(3)

f1.metric(
    "Total feed required",
    f"{total_feed:,.1f} kg"
)

f2.metric(
    "Average feed per day",
    f"{average_daily_feed:,.2f} kg"
)

f3.metric(
    "Feed cost per kg harvested",
    f"₹{total_feed_cost / total_harvest:,.2f}"
    if total_harvest > 0 else "₹0"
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
        commercial_cost,
        rice_bran_cost,
        groundnut_cost
    ]
})

st.dataframe(
    feed_table,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 10. INVESTMENT ANALYSIS
# ==========================================

st.header("8. 💵 Complete Investment Analysis")

investment_table = pd.DataFrame({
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

st.metric(
    "Total farming investment",
    f"₹{total_investment:,.2f}"
)

# ==========================================
# 11. PROFIT ANALYSIS
# ==========================================

st.header("9. 📊 Expected Profit Analysis")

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

q1.metric(
    "Total sales revenue",
    f"₹{total_revenue:,.2f}"
)

q2.metric(
    "Total investment",
    f"₹{total_investment:,.2f}"
)

q3.metric(
    "Expected profit / loss",
    f"₹{total_profit:,.2f}",
    delta=f"{profit_margin:.2f}% margin"
)

q1, q2, q3 = st.columns(3)

q1.metric(
    "Profit per harvested fish",
    f"₹{profit_per_fish:,.2f}"
)

q2.metric(
    "Profit per kg harvested",
    f"₹{profit_per_kg:,.2f}"
)

q3.metric(
    "Break-even price (blended)",
    f"₹{break_even_price:,.2f}/kg"
)

revenue_table = pd.DataFrame({
    "Species": ["Rohu", "Catla"],
    "Harvest (kg)": [rohu_harvest, catla_harvest],
    "Selling price (₹/kg)": [
        rohu_selling_price,
        catla_selling_price
    ],
    "Sales revenue (₹)": [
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
# 12. GOVERNMENT GROWTH REFERENCES
# ==========================================

st.header("10. 📈 Government Aquaculture Growth Comparison")

st.write(
    "The following reference values are planning comparison assumptions "
    "for major carp culture. Actual results depend on farming conditions."
)

reference_table = pd.DataFrame({
    "Species": ["Rohu", "Catla"],
    "Reference harvest weight (g)": [1000, 1100],
    "Reference duration (days)": [270, 270],
    "Reference source": [
        "Vikaspedia – Production of Major Carps",
        "Vikaspedia – Production of Major Carps"
    ]
})

st.dataframe(
    reference_table,
    use_container_width=True,
    hide_index=True
)

  st.markdown(""" <style>  /* Main application background */ .stApp {     background: linear-gradient(135deg, #e8f7ff, #effff2); }  /* Make all headings clearly visible */ h1, h2, h3, h4, h5, h6, div[data-testid="stHeading"] h1, div[data-testid="stHeading"] h2, div[data-testid="stHeading"] h3, div[data-testid="stMarkdownContainer"] h1, div[data-testid="stMarkdownContainer"] h2, div[data-testid="stMarkdownContainer"] h3 {     color: #075985 !important;     opacity: 1 !important;     font-weight: 800 !important; }  /* Main title */ h1 {     font-size: 2rem !important; }  /* Section headings */ h2 {     font-size: 1.55rem !important; }  /* Subsection headings */ h3 {     font-size: 1.25rem !important; }  /* Improve normal text visibility */ .stApp, .stApp p, .stApp label, .stApp span {     opacity: 1; }  /* Metric cards */ div[data-testid="stMetric"] {     background-color: rgba(255,255,255,0.95);     padding: 12px;     border-radius: 12px;     border: 1px solid #cce7f5; }  /* Mobile screen improvements */ @media screen and (max-width: 768px) {      .block-container {         padding: 1rem 0.8rem !important;     }      h1 {         font-size: 1.55rem !important;         line-height: 1.3 !important;     }      h2 {         font-size: 1.3rem !important;         line-height: 1.4 !important;     }      h3 {         font-size: 1.1rem !important;     }      div[data-testid="stMetric"] {         padding: 8px;     } }  </style> """, unsafe_allow_html=True)(""" <style>  /* Main application background */ .stApp {     background: linear-gradient(135deg, #e8f7ff, #effff2); }  /* Make all headings clearly visible */ h1, h2, h3, h4, h5, h6, div[data-testid="stHeading"] h1, div[data-testid="stHeading"] h2, div[data-testid="stHeading"] h3, div[data-testid="stMarkdownContainer"] h1, div[data-testid="stMarkdownContainer"] h2, div[data-testid="stMarkdownContainer"] h3 {     color: #075985 !important;     opacity: 1 !important;     font-weight: 800 !important; }  /* Main title */ h1 {     font-size: 2rem !important; }  /* Section headings */ h2 {     font-size: 1.55rem !important; }  /* Subsection headings */ h3 {     font-size: 1.25rem !important; }  /* Improve normal text visibility */ .stApp, .stApp p, .stApp label, .stApp span {     opacity: 1; }  /* Metric cards */ div[data-testid="stMetric"] {     background-color: rgba(255,255,255,0.95);     padding: 12px;     border-radius: 12px;     border: 1px solid #cce7f5; }  /* Mobile screen improvements */ @media screen and (max-width: 768px) {      .block-container {         padding: 1rem 0.8rem !important;     }      h1 {         font-size: 1.55rem !important;         line-height: 1.3 !important;     }      h2 {         font-size: 1.3rem !important;         line-height: 1.4 !important;     }      h3 {         font-size: 1.1rem !important;     }      div[data-testid="stMetric"] {         padding: 8px;     } }  </style> """, unsafe_allow_html=True)(
    "[Open government-supported aquaculture reference]"
    "(https://education.vikaspedia.in/viewcontent/agriculture/fisheries/"
    "package-of-aquaculture-practices-fisheries-1/production-of-major-carps)"
)

  st.markdown(""" <style>  /* Main application background */ .stApp {     background: linear-gradient(135deg, #e8f7ff, #effff2); }  /* Make all headings clearly visible */ h1, h2, h3, h4, h5, h6, div[data-testid="stHeading"] h1, div[data-testid="stHeading"] h2, div[data-testid="stHeading"] h3, div[data-testid="stMarkdownContainer"] h1, div[data-testid="stMarkdownContainer"] h2, div[data-testid="stMarkdownContainer"] h3 {     color: #075985 !important;     opacity: 1 !important;     font-weight: 800 !important; }  /* Main title */ h1 {     font-size: 2rem !important; }  /* Section headings */ h2 {     font-size: 1.55rem !important; }  /* Subsection headings */ h3 {     font-size: 1.25rem !important; }  /* Improve normal text visibility */ .stApp, .stApp p, .stApp label, .stApp span {     opacity: 1; }  /* Metric cards */ div[data-testid="stMetric"] {     background-color: rgba(255,255,255,0.95);     padding: 12px;     border-radius: 12px;     border: 1px solid #cce7f5; }  /* Mobile screen improvements */ @media screen and (max-width: 768px) {      .block-container {         padding: 1rem 0.8rem !important;     }      h1 {         font-size: 1.55rem !important;         line-height: 1.3 !important;     }      h2 {         font-size: 1.3rem !important;         line-height: 1.4 !important;     }      h3 {         font-size: 1.1rem !important;     }      div[data-testid="stMetric"] {         padding: 8px;     } }  </style> """, unsafe_allow_html=True)(""" <style>  /* Main application background */ .stApp {     background: linear-gradient(135deg, #e8f7ff, #effff2); }  /* Make all headings clearly visible */ h1, h2, h3, h4, h5, h6, div[data-testid="stHeading"] h1, div[data-testid="stHeading"] h2, div[data-testid="stHeading"] h3, div[data-testid="stMarkdownContainer"] h1, div[data-testid="stMarkdownContainer"] h2, div[data-testid="stMarkdownContainer"] h3 {     color: #075985 !important;     opacity: 1 !important;     font-weight: 800 !important; }  /* Main title */ h1 {     font-size: 2rem !important; }  /* Section headings */ h2 {     font-size: 1.55rem !important; }  /* Subsection headings */ h3 {     font-size: 1.25rem !important; }  /* Improve normal text visibility */ .stApp, .stApp p, .stApp label, .stApp span {     opacity: 1; }  /* Metric cards */ div[data-testid="stMetric"] {     background-color: rgba(255,255,255,0.95);     padding: 12px;     border-radius: 12px;     border: 1px solid #cce7f5; }  /* Mobile screen improvements */ @media screen and (max-width: 768px) {      .block-container {         padding: 1rem 0.8rem !important;     }      h1 {         font-size: 1.55rem !important;         line-height: 1.3 !important;     }      h2 {         font-size: 1.3rem !important;         line-height: 1.4 !important;     }      h3 {         font-size: 1.1rem !important;     }      div[data-testid="stMetric"] {         padding: 8px;     } }  </style> """, unsafe_allow_html=True)(
    "[Open NFDB Mission Fingerling publication]"
    "(https://nfdb.gov.in/PDF/E%20Publications/9%20Mission%20Fingerling%202017.pdf)"
)

st.caption(
    "The 270-day comparison is an illustrative planning assumption, "
    "not a guaranteed growth period or an exact observed result."
)

# ==========================================
# 13. REQUIRED GROWTH SCHEDULE
# ==========================================

st.header("11. Required Growth Schedule")

def required_growth(start_weight, target_weight, days):

    if start_weight <= 0 or target_weight <= start_weight:
        return None

    sgr = math.log(target_weight / start_weight) / days * 100

    rows = []

    milestones = list(range(0, int(days) + 1, 30))

    if milestones[-1] != int(days):
        milestones.append(int(days))

    for day in milestones:

        weight = (
            start_weight
            * math.exp(sgr / 100 * day)
        )

        rows.append({
            "Day": day,
            "Required weight (g)": round(weight, 1)
        })

    return sgr, pd.DataFrame(rows)


if rohu_seed_kg > 0:

    st.subheader("Rohu target growth curve")

    rohu_growth = required_growth(
        rohu_initial_weight,
        rohu_target,
        farming_days
    )

    if rohu_growth:

        st.metric(
            "Rohu required SGR",
            f"{rohu_growth[0]:.3f}% per day"
        )

        st.dataframe(
            rohu_growth[1],
            use_container_width=True,
            hide_index=True
        )


if catla_seed_kg > 0:

    st.subheader("Catla target growth curve")

    catla_growth = required_growth(
        catla_initial_weight,
        catla_target,
        farming_days
    )

    if catla_growth:

        st.metric(
            "Catla required SGR",
            f"{catla_growth[0]:.3f}% per day"
        )

        st.dataframe(
            catla_growth[1],
            use_container_width=True,
            hide_index=True
        )

# ==========================================
# 14. ACTUAL GROWTH MONITORING
# ==========================================

st.header("12. Actual Fish Growth Monitoring")

actual_days = st.number_input(
    "Days completed since stocking",
    min_value=0,
    max_value=int(farming_days),
    value=0,
    step=15
)


def growth_assessment(
    species,
    seed_quantity,
    start_weight,
    target_weight,
    actual_weight,
    survival,
    days
):

    if seed_quantity <= 0:
        return

    if days == 0:
        st.info(
            f"{species}: Enter a later sampling day to assess growth."
        )
        return

    if actual_weight <= 0:
        st.warning(
            f"{species}: Enter a valid average sample weight."
        )
        return

    required_sgr = (
        math.log(target_weight / start_weight)
        / farming_days * 100
    )

    required_today = (
        start_weight
        * math.exp(required_sgr / 100 * days)
    )

    actual_sgr = (
        math.log(actual_weight / start_weight) / days * 100
        if actual_weight > start_weight else 0
    )

      st.markdown(""" <style>  /* Main application background */ .stApp {     background: linear-gradient(135deg, #e8f7ff, #effff2); }  /* Make all headings clearly visible */ h1, h2, h3, h4, h5, h6, div[data-testid="stHeading"] h1, div[data-testid="stHeading"] h2, div[data-testid="stHeading"] h3, div[data-testid="stMarkdownContainer"] h1, div[data-testid="stMarkdownContainer"] h2, div[data-testid="stMarkdownContainer"] h3 {     color: #075985 !important;     opacity: 1 !important;     font-weight: 800 !important; }  /* Main title */ h1 {     font-size: 2rem !important; }  /* Section headings */ h2 {     font-size: 1.55rem !important; }  /* Subsection headings */ h3 {     font-size: 1.25rem !important; }  /* Improve normal text visibility */ .stApp, .stApp p, .stApp label, .stApp span {     opacity: 1; }  /* Metric cards */ div[data-testid="stMetric"] {     background-color: rgba(255,255,255,0.95);     padding: 12px;     border-radius: 12px;     border: 1px solid #cce7f5; }  /* Mobile screen improvements */ @media screen and (max-width: 768px) {      .block-container {         padding: 1rem 0.8rem !important;     }      h1 {         font-size: 1.55rem !important;         line-height: 1.3 !important;     }      h2 {         font-size: 1.3rem !important;         line-height: 1.4 !important;     }      h3 {         font-size: 1.1rem !important;     }      div[data-testid="stMetric"] {         padding: 8px;     } }  </style> """, unsafe_allow_html=True)(""" <style>  /* Main application background */ .stApp {     background: linear-gradient(135deg, #e8f7ff, #effff2); }  /* Make all headings clearly visible */ h1, h2, h3, h4, h5, h6, div[data-testid="stHeading"] h1, div[data-testid="stHeading"] h2, div[data-testid="stHeading"] h3, div[data-testid="stMarkdownContainer"] h1, div[data-testid="stMarkdownContainer"] h2, div[data-testid="stMarkdownContainer"] h3 {     color: #075985 !important;     opacity: 1 !important;     font-weight: 800 !important; }  /* Main title */ h1 {     font-size: 2rem !important; }  /* Section headings */ h2 {     font-size: 1.55rem !important; }  /* Subsection headings */ h3 {     font-size: 1.25rem !important; }  /* Improve normal text visibility */ .stApp, .stApp p, .stApp label, .stApp span {     opacity: 1; }  /* Metric cards */ div[data-testid="stMetric"] {     background-color: rgba(255,255,255,0.95);     padding: 12px;     border-radius: 12px;     border: 1px solid #cce7f5; }  /* Mobile screen improvements */ @media screen and (max-width: 768px) {      .block-container {         padding: 1rem 0.8rem !important;     }      h1 {         font-size: 1.55rem !important;         line-height: 1.3 !important;     }      h2 {         font-size: 1.3rem !important;         line-height: 1.4 !important;     }      h3 {         font-size: 1.1rem !important;     }      div[data-testid="stMetric"] {         padding: 8px;     } }  </style> """, unsafe_allow_html=True)(f"**{species} growth status**")

    a1, a2, a3 = st.columns(3)

    a1.metric(
        "Actual average weight",
        f"{actual_weight:.1f} g"
    )

    a2.metric(
        "Required weight today",
        f"{required_today:.1f} g"
    )

    a3.metric(
        "Actual SGR",
        f"{actual_sgr:.3f}%"
    )

    if actual_weight >= required_today * 0.95:
        st.success(
            f"{species}: On track or ahead of target."
        )

    elif actual_weight >= required_today * 0.80:
        st.warning(
            f"{species}: Slightly behind target."
        )

    else:
        st.error(
            f"{species}: Significantly behind target."
        )

    if actual_weight >= target_weight:

        st.success(
            f"{species}: Target weight reached."
        )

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

            st.success(
                "Current measured growth rate suggests "
                "the target may be reached on time."
            )

        else:

            st.warning(
                "Current measured growth rate projects "
                "a later harvest date."
            )

    else:

        st.warning(
            "Growth rate is not positive enough "
            "to estimate a target date."
        )


if rohu_seed_kg > 0:

    rohu_actual_weight = st.number_input(
        "Rohu current average sample weight (g)",
        min_value=1.0,
        value=float(rohu_initial_weight),
        step=10.0
    )

    growth_assessment(
        "Rohu",
        rohu_seed_kg,
        rohu_initial_weight,
        rohu_target,
        rohu_actual_weight,
        rohu_survival,
        actual_days
    )


if catla_seed_kg > 0:

    catla_actual_weight = st.number_input(
        "Catla current average sample weight (g)",
        min_value=1.0,
        value=float(catla_initial_weight),
        step=10.0
    )

    growth_assessment(
        "Catla",
        catla_seed_kg,
        catla_initial_weight,
        catla_target,
        catla_actual_weight,
        catla_survival,
        actual_days
    )

# ==========================================
# 15. IMPORTANT NOTES
# ==========================================

st.header("13. Important Farming Notes")

st.warning("""
1. Growth estimates are planning calculations, not guaranteed results.
2. Rohu and Catla have different feeding habits and growth patterns.
3. The same FCR is currently applied to both species.
4. Actual FCR depends on feed quality, fish health and pond conditions.
5. Fish mortality timing and feed wastage can change actual feed use.
6. Lease allocation is an accounting estimate based on area and time.
7. Enter all expenses to get a realistic profit estimate.
8. Sample fish regularly and update actual average weight.
9. Monitor dissolved oxygen, pH, temperature and fish health.
10. Do not use a research benchmark as a guaranteed pond growth prediction.
""")

st.caption(
    "AquaAI Version 7.1 | Rohu + Catla Farming Calculator"
)
