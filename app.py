
import streamlit as st
import pandas as pd
import altair as alt
import os

from matplotlib.colors import LinearSegmentedColormap, to_hex


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="PromoCentral | Customer Dashboard",
    page_icon="📊",
    layout="wide"
)


# ==================================================
# PROMOCENTRAL VISUAL THEME
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(180deg, #F7F9FC 0%, #F1F4F8 100%);
    color: #252B33;
}

.block-container {
    padding-top: 3rem !important;
    padding-bottom: 1rem;
    padding-left: 1.5rem;
    padding-right: 1.5rem;
    max-width: 100%;
}

h1 {
    font-size: 28px !important;
    font-weight: 800 !important;
    color: #252B33 !important;
    line-height: 1.35 !important;
    margin-top: 0 !important;
    margin-bottom: 5px !important;
}

h2 {
    font-size: 19px !important;
    font-weight: 700 !important;
    color: #252B33 !important;
}

h3 {
    font-size: 15px !important;
    font-weight: 600 !important;
    color: #252B33 !important;
}

.section-heading {
    font-size: 20px;
    font-weight: 700;
    color: #252B33;
    line-height: 1.4;
    margin-top: 12px;
    margin-bottom: 9px;
}

p, label, .stCaption {
    font-size: 12px !important;
    color: #6B7280;
}

.stCaption {
    margin-bottom: 6px !important;
}

.header-subtitle {
    color: #737B86;
    font-size: 13px;
    margin-top: 5px;
}

.header-date {
    color: #737B86;
    font-size: 11px;
    text-align: right;
    line-height: 1.7;
}

.section-blue {
    border-left: 4px solid #2878B5;
    background: linear-gradient(90deg, #E8F2FB 0%, rgba(232,242,251,0.25) 100%);
    border-radius: 0 8px 8px 0;
    padding: 6px 10px;
}

.section-red {
    border-left: 4px solid #E85D4A;
    background: linear-gradient(90deg, #FCEDEA 0%, rgba(252,237,234,0.25) 100%);
    border-radius: 0 8px 8px 0;
    padding: 6px 10px;
}

.section-green {
    border-left: 4px solid #2E8B57;
    background: linear-gradient(90deg, #EAF5EE 0%, rgba(234,245,238,0.25) 100%);
    border-radius: 0 8px 8px 0;
    padding: 6px 10px;
}

.section-neutral {
    border-left: 4px solid #7B8794;
    background: linear-gradient(90deg, #EDF0F4 0%, rgba(237,240,244,0.25) 100%);
    border-radius: 0 8px 8px 0;
    padding: 6px 10px;
}

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E6E9ED;
    border-radius: 9px;
    padding: 8px 11px !important;
    min-height: 68px;
    box-shadow: 0 2px 7px rgba(20, 30, 40, 0.055);
    transition: transform 160ms ease, box-shadow 160ms ease;
}
div[data-testid="stMetric"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 14px rgba(20, 30, 40, 0.09);
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] * {
    font-size: 11px !important;
    font-weight: 500 !important;
    color: #737B86 !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] *,
div[data-testid="stMetricValue"] p {
    font-size: 18px !important;
    font-weight: 700 !important;
    color: #252B33 !important;
    line-height: 1.2 !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E6E9ED !important;
    border-radius: 10px !important;
    box-shadow: 0 1px 3px rgba(20, 30, 40, 0.025);
}

div[data-testid="stHorizontalBlock"] {
    gap: 0.5rem !important;
}

div[data-testid="stVerticalBlock"] {
    gap: 0.4rem !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #FFFFFF !important;
    border-color: #DDE1E6 !important;
    border-radius: 7px !important;
}

div[data-baseweb="select"] span,
.stTextInput input {
    font-size: 12px !important;
}

.stMultiSelect [data-baseweb="tag"] {
    background-color: #E8F1F8 !important;
    color: #205E8C !important;
}

.stButton button,
.stDownloadButton button {
    background-color: #2878B5 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 7px;
    font-weight: 600;
    font-size: 12px;
    padding: 7px 14px;
}

.stButton button *,
.stDownloadButton button * {
    color: #FFFFFF !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #205E8C !important;
    color: #FFFFFF !important;
    border: none !important;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E6E9ED;
}

[data-testid="stSidebar"] h2 {
    font-size: 16px !important;
    font-weight: 700 !important;
    color: #252B33 !important;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] input {
    font-size: 11px !important;
}


.dod-kpi {
    box-sizing: border-box;
    width: 100%;
    min-height: 78px;
    background: #FFFFFF;
    border: 1px solid #E6E9ED;
    border-radius: 9px;
    padding: 9px 11px;
    display: flex;
    flex-direction: column;
    gap: 5px;
    box-shadow: 0 2px 7px rgba(20, 30, 40, 0.055);
    transition: transform 160ms ease, box-shadow 160ms ease, border-color 160ms ease;
}
.dod-kpi:hover {
    transform: translateY(-2px);
    border-color: #C9D5E2;
    box-shadow: 0 5px 14px rgba(20, 30, 40, 0.09);
}
.dod-kpi-label {
    font-size: 11px;
    font-weight: 500;
    color: #737B86;
    line-height: 1.35;
}
.dod-kpi-value {
    font-size: 18px;
    font-weight: 700;
    color: #252B33;
    line-height: 1.2;
}
.dod-kpi-change {
    display: inline-flex;
    align-items: center;
    align-self: flex-start;
    gap: 4px;
    width: fit-content;
    max-width: 100%;
    padding: 4px 9px;
    border-radius: 999px;
    font-size: 11px;
    line-height: 1.25;
    font-style: italic;
    font-weight: 700;
    letter-spacing: 0.05px;
    border: 1px solid rgba(0,0,0,0.035);
}
.dod-kpi-change em {
    font-style: italic;
    font-weight: 700;
    opacity: 0.9;
}
.dod-kpi-change .dod-arrow {
    font-size: 13px;
    font-style: normal;
    font-weight: 800;
    line-height: 1;
}

.overdue-kpi {
    box-sizing: border-box;
    width: 100%;
    min-height: 68px;
    background: #FFFFFF;
    border: 1px solid #E6E9ED;
    border-radius: 10px;
    padding: 9px 12px;
    display: flex;
    flex-direction: column;
    box-shadow: 0 2px 7px rgba(20, 30, 40, 0.055);
}

.overdue-kpi-label {
    font-size: 11px;
    font-weight: 500;
    color: #737B86;
    margin-bottom: 7px;
}

.overdue-kpi-value {
    display: flex;
    align-items: baseline;
    flex-wrap: nowrap;
    white-space: nowrap;
    gap: 5px;
    font-size: 18px;
    font-weight: 700;
    color: #252B33;
}

.overdue-kpi-amount,
.overdue-kpi-percentage {
    font-size: 18px;
    font-weight: 700;
    color: #252B33;
}

.overdue-kpi-help {
    font-size: 10px;
    color: #737B86;
    margin-top: 3px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #E6E9ED;
    border-radius: 9px;
    overflow: visible !important;
}

hr {
    border-color: #E1E5EA !important;
    margin-top: 12px !important;
    margin-bottom: 12px !important;
}

.developer-watermark {
    position: fixed;
    bottom: 10px;
    right: 18px;
    z-index: 999999;
    font-size: 10px;
    color: #A0A7B0;
    pointer-events: none;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# LOAD CUSTOMER DATA
# ==================================================

data_file = "merged_summary_df_db.csv"
logo_file = "promo_central_logo.webp"

df = pd.read_csv(data_file)

df["snapshot_date"] = pd.to_datetime(
    df["snapshot_date"],
    errors="coerce"
).dt.normalize()

# Preserve historical snapshots in memory for DoD comparisons only.
# No DoD values are written back to the CSV.
all_snapshots_df = df.copy()

snapshot_dates = sorted(
    df["snapshot_date"].dropna().unique(),
    reverse=True
)

if not snapshot_dates:
    st.error("No valid snapshot dates found.")
    st.stop()

if "recommended_action" in df.columns:
    nurture_mask = (
        df["recommended_action"]
        .astype(str)
        .str.contains("Nurture", case=False, na=False)
    )
    df.loc[nurture_mask, "recommended_action"] = ""


# ==================================================
# GLOBAL FILTERS
# ==================================================

st.sidebar.header("🌐 Global Filters")

selected_snapshot_date = st.sidebar.selectbox(
    "Snapshot Date",
    options=snapshot_dates,
    index=0,
    format_func=lambda date: pd.Timestamp(date).strftime(
        "%B %d, %Y"
    ),
    key="snapshot_date_filter"
)

df = df[
    df["snapshot_date"] == selected_snapshot_date
].copy()

base_df = df.copy()


# CUSTOMER NAME SEARCH

search = st.sidebar.text_input(
    "Customer Name Search",
    placeholder="Type customer name..."
)

if search.strip():
    df = df[
        df["master_company_name"].astype(str).str.contains(
            search.strip(),
            case=False,
            na=False,
            regex=False
        )
    ]


# AE NAME - MULTISELECT

if "employee_name" in base_df.columns:

    ae_options = sorted(
        base_df["employee_name"].dropna().unique()
    )

    selected_ae_global = st.sidebar.multiselect(
        "AE Name",
        options=ae_options,
        default=[],
        key="global_ae_filter"
    )

    if selected_ae_global:
        df = df[
            df["employee_name"].isin(selected_ae_global)
        ]


# PAYMENT TERMS - MULTISELECT

if "payment_terms" in base_df.columns:

    payment_options = sorted(
        base_df["payment_terms"].dropna().unique()
    )

    selected_payment_global = st.sidebar.multiselect(
        "Payment Terms",
        options=payment_options,
        default=[],
        key="global_payment_filter"
    )

    if selected_payment_global:
        df = df[
            df["payment_terms"].isin(selected_payment_global)
        ]


# LONGEVITY GRADE - MULTISELECT

if "longevity_grade" in base_df.columns:

    grade_options = sorted(
        base_df["longevity_grade"].dropna().unique()
    )

    selected_grade_global = st.sidebar.multiselect(
        "Longevity Grade",
        options=grade_options,
        default=[],
        key="global_grade_filter"
    )

    if selected_grade_global:
        df = df[
            df["longevity_grade"].isin(selected_grade_global)
        ]


# REVENUE SEGMENT - MULTISELECT

if "revenue_segment" in base_df.columns:

    revenue_options = sorted(
        base_df["revenue_segment"].dropna().unique()
    )

    selected_revenue_global = st.sidebar.multiselect(
        "Revenue Segment",
        options=revenue_options,
        default=[],
        key="global_revenue_filter"
    )

    if selected_revenue_global:
        df = df[
            df["revenue_segment"].isin(selected_revenue_global)
        ]


# BEHAVIOUR SEGMENT - MULTISELECT

if "behaviour_segment" in base_df.columns:

    behaviour_options = sorted(
        base_df["behaviour_segment"].dropna().unique()
    )

    selected_behaviour_global = st.sidebar.multiselect(
        "Behaviour Segment",
        options=behaviour_options,
        default=[],
        key="global_behaviour_filter"
    )

    if selected_behaviour_global:
        df = df[
            df["behaviour_segment"].isin(selected_behaviour_global)
        ]


# CASH FLOW RISK SEGMENT - MULTISELECT

if "cashflow_risk_segment" in base_df.columns:

    cashflow_options = sorted(
        base_df["cashflow_risk_segment"].dropna().unique()
    )

    selected_cashflow_global = st.sidebar.multiselect(
        "Cash Flow Risk Segment",
        options=cashflow_options,
        default=[],
        key="global_cashflow_filter"
    )

    if selected_cashflow_global:
        df = df[
            df["cashflow_risk_segment"].isin(selected_cashflow_global)
        ]


# ==================================================
# DAY-OVER-DAY COMPARISON
# Compare against the previous available snapshot.
# Apply the same global filters to both snapshots.
# ==================================================

previous_dates = [
    date for date in snapshot_dates
    if date < selected_snapshot_date
]

previous_snapshot_date = max(previous_dates) if previous_dates else None

if previous_snapshot_date is not None:
    previous_df = all_snapshots_df[
        all_snapshots_df["snapshot_date"] == previous_snapshot_date
    ].copy()

    if search.strip():
        previous_df = previous_df[
            previous_df["master_company_name"].astype(str).str.contains(
                search.strip(), case=False, na=False, regex=False
            )
        ]

    if "employee_name" in previous_df.columns and selected_ae_global:
        previous_df = previous_df[
            previous_df["employee_name"].isin(selected_ae_global)
        ]

    if "payment_terms" in previous_df.columns and selected_payment_global:
        previous_df = previous_df[
            previous_df["payment_terms"].isin(selected_payment_global)
        ]

    if "longevity_grade" in previous_df.columns and selected_grade_global:
        previous_df = previous_df[
            previous_df["longevity_grade"].isin(selected_grade_global)
        ]

    if "revenue_segment" in previous_df.columns and selected_revenue_global:
        previous_df = previous_df[
            previous_df["revenue_segment"].isin(selected_revenue_global)
        ]

    if "behaviour_segment" in previous_df.columns and selected_behaviour_global:
        previous_df = previous_df[
            previous_df["behaviour_segment"].isin(selected_behaviour_global)
        ]

    if "cashflow_risk_segment" in previous_df.columns and selected_cashflow_global:
        previous_df = previous_df[
            previous_df["cashflow_risk_segment"].isin(selected_cashflow_global)
        ]
else:
    previous_df = pd.DataFrame()


def dod_value(current_value, previous_value, prefix="", suffix="", decimals=0):
    """Return an absolute DoD delta string; None when no prior snapshot exists."""
    if previous_snapshot_date is None:
        return None
    try:
        if pd.isna(current_value) or pd.isna(previous_value):
            return None
        difference = float(current_value) - float(previous_value)
    except (TypeError, ValueError):
        return None

    sign = "+" if difference > 0 else ""
    return f"{sign}{prefix}{difference:,.{decimals}f}{suffix}"



def render_dod_metric(
    container,
    label,
    value,
    current_value,
    previous_value,
    prefix="",
    suffix="",
    decimals=0,
    color_mode="normal",
    always_grey=False,
    help_text=None,
):
    """Render a KPI card with an italicized DoD line and explicit direction."""
    delta_text = "N/A"
    arrow = ""
    color = "#66717D"
    background = "#EEF1F4"

    try:
        if previous_value is not None and pd.notna(current_value) and pd.notna(previous_value):
            difference = float(current_value) - float(previous_value)
            if abs(difference) < 1e-9:
                delta_text = f"{prefix}{0:,.{decimals}f}{suffix}"
                arrow = "→"
            else:
                sign = "+" if difference > 0 else ""
                delta_text = f"{sign}{prefix}{difference:,.{decimals}f}{suffix}"
                arrow = "↑" if difference > 0 else "↓"

                if not always_grey:
                    favorable = difference > 0 if color_mode == "normal" else difference < 0
                    color = "#187A43" if favorable else "#C83232"
                    background = "#E5F6EC" if favorable else "#FDE9E9"
    except (TypeError, ValueError):
        pass

    if always_grey:
        color = "#66717D"
        background = "#EEF1F4"

    help_attr = f' title="{help_text}"' if help_text else ""
    container.markdown(
        f"""
        <div class="dod-kpi"{help_attr}>
            <div class="dod-kpi-label">{label}</div>
            <div class="dod-kpi-value">{value}</div>
            <div class="dod-kpi-change" style="color:{color}; background:{background};">
                <em>DoD:</em> <span class="dod-arrow">{arrow}</span> {delta_text}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def previous_unique_count(frame, mask=None):
    subset = frame if mask is None else frame.loc[mask]
    return subset["master_company_name"].nunique()


def previous_weighted_overdue_days(frame):
    overdue = frame[
        (frame["amount_overdue"].fillna(0) > 0) &
        (frame["count_invoices_overdue"].fillna(0) > 0)
    ]
    invoice_count = overdue["count_invoices_overdue"].sum()
    if invoice_count <= 0:
        return 0
    return (
        overdue["avg_days_overdue"].fillna(0) *
        overdue["count_invoices_overdue"]
    ).sum() / invoice_count


# Previous-snapshot KPI values use the same definitions as current cards.
if previous_snapshot_date is not None:
    prev_total_customers = previous_df["master_company_name"].nunique()
    prev_repeat_customers = previous_unique_count(
        previous_df, previous_df["total_orders"].fillna(0) >= 2
    )
    prev_active_customers = previous_unique_count(
        previous_df, previous_df["recency_status"] == "Active"
    )
    prev_lapsing_customers = previous_unique_count(
        previous_df, previous_df["recency_status"] == "Lapsing"
    )
    prev_inactive_customers = previous_unique_count(
        previous_df, previous_df["recency_status"] == "Inactive"
    )
    prev_new_customers = previous_df["new_customer_l30d"].fillna(0).sum()

    # Portfolio-level sales and receivables KPIs for DoD comparison.
    prev_total_sales = previous_df["total_sales"].fillna(0).sum()
    prev_total_untaxed_sales = previous_df["total_untaxed_sales"].fillna(0).sum()
    prev_total_orders = previous_df["total_orders"].fillna(0).sum()
    prev_aov = (
        prev_total_untaxed_sales / prev_total_orders
        if prev_total_orders > 0 else 0
    )
    prev_total_unpaid_ar = previous_df["unpaid_ar"].fillna(0).sum()

    prev_overall_score = previous_df["priority_score"].mean()
    prev_cashflow_score = previous_df["cashflow_risk_scores"].mean()
    prev_revenue_score = previous_df["revenue_scores"].mean()
    prev_loyalty_score = previous_df["loyalty_scores"].mean()

    prev_customers_with_active_quotations = previous_unique_count(
        previous_df, previous_df["active_quotation_count"].fillna(0) > 0
    )
    prev_active_quotation_count = previous_df["active_quotation_count"].fillna(0).sum()
    prev_expiring_quotation_count = previous_df["expiring_quotation_count"].fillna(0).sum()
    prev_active_quotation_amount = previous_df["active_quotation_amount"].fillna(0).sum()

    prev_overdue_customers = previous_unique_count(
        previous_df, previous_df["amount_overdue"].fillna(0) > 0
    )
    prev_overdue_invoices = previous_df["count_invoices_overdue"].fillna(0).sum()
    prev_overdue_ar = previous_df["amount_overdue"].fillna(0).sum()
    prev_total_ar = previous_df["ar_amount"].fillna(0).sum()
    prev_overdue_ar_percentage = (
        prev_overdue_ar / prev_total_ar * 100 if prev_total_ar > 0 else 0
    )
    prev_avg_days_overdue = previous_weighted_overdue_days(previous_df)

    prev_growth_segments = [
        "Developing High-Value", "Developing Mid-Value", "High Value-First Time"
    ]
    prev_normalized_behaviour = (
        previous_df["behaviour_segment"].astype(str).str.strip().str.lower()
        .str.replace("_", " ", regex=False)
        .str.replace("-", " ", regex=False)
        .str.replace(r"\s+", " ", regex=True)
    )
    prev_growth_labels = [x.lower().replace("-", " ") for x in prev_growth_segments]
    prev_growth_df = previous_df[
        prev_normalized_behaviour.isin(prev_growth_labels)
    ]
    prev_growth_customers = prev_growth_df["master_company_name"].nunique()
    prev_inactive_growth_customers = prev_growth_df[
        prev_growth_df["days_since_last_purchase"].fillna(0) > 90
    ]["master_company_name"].nunique()

# ==================================================
# DASHBOARD HEADER
# ==================================================

header_col1, header_col2, header_col3 = st.columns(
    [2, 7, 2],
    vertical_alignment="center"
)

with header_col1:
    if os.path.exists(logo_file):
        st.image(logo_file, width=240)
    else:
        st.warning("PromoCentral logo file not found.")

with header_col2:
    st.markdown(
        """
        <div style="padding-top:5px; padding-bottom:5px;">
            <h1>Customer Intelligence Dashboard</h1>
            <div class="header-subtitle">
                Review recommended actions and customer profile health
                based on purchasing behaviour, revenue and cash-flow risk.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with header_col3:
    st.markdown(
        f"""
        <div class="header-date">
            <b>SELECTED SNAPSHOT</b><br>
            {pd.Timestamp(selected_snapshot_date).strftime("%B %d, %Y")}
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

if previous_snapshot_date is not None:
    st.caption(
        "DoD comparison: "
        f"{pd.Timestamp(previous_snapshot_date).strftime('%b %d, %Y')} → "
        f"{pd.Timestamp(selected_snapshot_date).strftime('%b %d, %Y')}"
    )
else:
    st.caption("DoD comparison unavailable: no previous snapshot.")


# ==================================================
# 1. CUSTOMER SEGMENT BREAKDOWN
# ==================================================

st.markdown(
    '<div class="section-heading">Customer Segment Breakdown</div>',
    unsafe_allow_html=True
)

# ==================================================
# PORTFOLIO PERFORMANCE
# ==================================================

st.markdown(
    '<div class="section-green" style="font-size:14px; '
    'font-weight:700; margin-top:10px; margin-bottom:8px;">'
    'Portfolio Performance</div>',
    unsafe_allow_html=True
)

total_sales = df["total_sales"].fillna(0).sum()
total_untaxed_sales = df["total_untaxed_sales"].fillna(0).sum()
total_orders = df["total_orders"].fillna(0).sum()

# Portfolio AOV is calculated as total untaxed sales divided by total orders.
# This gives a weighted overall AOV rather than averaging customer-level AOVs.
aov = total_untaxed_sales / total_orders if total_orders > 0 else 0

total_unpaid_ar = df["unpaid_ar"].fillna(0).sum()

portfolio_col1, portfolio_col2, portfolio_col3, portfolio_col4, portfolio_col5 = st.columns(
    5, gap="small"
)

render_dod_metric(
    portfolio_col1,
    "Total Sales",
    f"₱{total_sales:,.0f}",
    total_sales,
    prev_total_sales if previous_snapshot_date is not None else None,
    prefix="₱",
    help_text="Total sales, including applicable taxes, across the selected customer portfolio."
)

render_dod_metric(
    portfolio_col2,
    "Total Untaxed Sales",
    f"₱{total_untaxed_sales:,.0f}",
    total_untaxed_sales,
    prev_total_untaxed_sales if previous_snapshot_date is not None else None,
    prefix="₱",
    help_text="Total untaxed sales across the selected customer portfolio."
)

render_dod_metric(
    portfolio_col3,
    "Total Orders",
    f"{total_orders:,.0f}",
    total_orders,
    prev_total_orders if previous_snapshot_date is not None else None,
    help_text="Total number of orders across the selected customer portfolio."
)

render_dod_metric(
    portfolio_col4,
    "Average Order Value (AOV)",
    f"₱{aov:,.0f}",
    aov,
    prev_aov if previous_snapshot_date is not None else None,
    prefix="₱",
    help_text="Total untaxed sales divided by total orders."
)

render_dod_metric(
    portfolio_col5,
    "Total Unpaid AR",
    f"₱{total_unpaid_ar:,.0f}",
    total_unpaid_ar,
    prev_total_unpaid_ar if previous_snapshot_date is not None else None,
    prefix="₱",
    color_mode="inverse",
    help_text="Total outstanding unpaid accounts receivable."
)


# ==================================================
# CUSTOMER OVERVIEW
# ==================================================

st.markdown(
    '<div class="section-neutral" style="font-size:14px; '
    'font-weight:700; margin-top:10px; margin-bottom:8px;">'
    'Customer Overview</div>',
    unsafe_allow_html=True
)

total_customers = df["master_company_name"].nunique()
repeat_customers = df[df["total_orders"].fillna(0) >= 2]["master_company_name"].nunique()
active_customers = df.loc[df["recency_status"] == "Active", "master_company_name"].nunique()
lapsing_customers = df.loc[df["recency_status"] == "Lapsing", "master_company_name"].nunique()
inactive_customers = df.loc[df["recency_status"] == "Inactive", "master_company_name"].nunique()
new_customers = df["new_customer_l30d"].fillna(0).sum()

col1, col2, col3, col4, col5, col6 = st.columns(6, gap="small")

render_dod_metric(col1, "Total Customers", f"{total_customers:,.0f}",
                  total_customers, prev_total_customers if previous_snapshot_date is not None else None)
render_dod_metric(col2, "Repeat Customers", f"{repeat_customers:,.0f}",
                  repeat_customers, prev_repeat_customers if previous_snapshot_date is not None else None,
                  help_text="Customers with at least 2 orders.")
render_dod_metric(col3, "Active Customers", f"{active_customers:,.0f}",
                  active_customers, prev_active_customers if previous_snapshot_date is not None else None,
                  help_text="Customers with at least one order in the last 60 days.")
# Lapsing customer movement is intentionally neutral/grey at all times.
render_dod_metric(col4, "Lapsing Customers", f"{lapsing_customers:,.0f}",
                  lapsing_customers, prev_lapsing_customers if previous_snapshot_date is not None else None,
                  always_grey=True,
                  help_text="Customers with no orders in the last 60 days, but at least one order in the last 90 days.")
render_dod_metric(col5, "Inactive Customers", f"{inactive_customers:,.0f}",
                  inactive_customers, prev_inactive_customers if previous_snapshot_date is not None else None,
                  color_mode="inverse",
                  help_text="Customers with no orders in the last 90 days.")
render_dod_metric(col6, "New Customers", f"{new_customers:,.0f}",
                  new_customers, prev_new_customers if previous_snapshot_date is not None else None,
                  help_text="Customers whose first purchase was within the last 30 days.")


metric_option = st.radio(
    "View by:",
    [
        "Customer Count",
        "Revenue Contribution (₱)",
        "Amount Overdue (₱)"
    ],
    horizontal=True
)

if metric_option == "Customer Count":
    axis_title = "Number of Customers"
    number_format = ",.0f"

elif metric_option == "Revenue Contribution (₱)":
    axis_title = "Untaxed Sales (₱)"
    number_format = ",.0f"

else:
    axis_title = "Amount Overdue (₱)"
    number_format = ",.0f"


segment_sort_orders = {
    "longevity_grade": [
        "A - Ideal",
        "B - Stable",
        "C - Risky",
        "D - Low Value"
    ],
    "revenue_segment": ["Whale", "Dolphin", "Fish"],
    "behaviour_segment": [
        "Established Bulk",
        "Developing High-Value",
        "Developing Mid-Value",
        "High Value-First Time",
        "Small First-Time"
    ],
    "cashflow_risk_segment": [
        "Very Healthy",
        "Healthy",
        "Low Risk",
        "High Risk"
    ]
}


segment_columns = [
    ("Longevity Grade", "longevity_grade"),
    ("Revenue Segments", "revenue_segment"),
    ("Purchasing Behaviour Segments", "behaviour_segment"),
    ("Cash Flow Risk Segments", "cashflow_risk_segment")
]


chart_information = {

    "longevity_grade": """
    **Overall customer profile**

    Combines revenue contribution, cash-flow risk,
    and purchasing behaviour.

    - **A – Ideal:** Strong overall customer profile.
    - **B – Stable:** Generally healthy and stable customer profile.
    - **C – Risky:** Requires closer attention.
    - **D – Low Value:** Limited overall contribution.
    """,

    "revenue_segment": """
    **Revenue contribution**

    - **Whale:** ₱3M and above.
    - **Dolphin:** ₱500K to below ₱3M.
    - **Fish:** Below ₱500K.
    """,

    "behaviour_segment": """
    **Purchasing behaviour**

    - **Established Bulk:** Established repeat bulk buyers.
    - **Developing High-Value:** Repeat buyers with high-value purchases.
    - **Developing Mid-Value:** Repeat buyers with mid-value purchases.
    - **High Value-First Time:** First-time buyers with high-value purchases.
    - **Small First-Time:** First-time buyers with smaller purchases.

    **High-value:** AOV ≥ ₱150K or basket size ≥ 1,000 units.

    **Established:** More than 10 orders and over 5 months active.
    """,

    "cashflow_risk_segment": """
    **Cash-flow exposure**

    - **Very Healthy:** Short payment terms and little to no overdues.
    - **Healthy:** Short-to-mid payment terms and little to no overdues.
    - **Low Risk:** Usually mid payment terms, with some overdues.
    - **High Risk:** Long payment terms and high overdue amounts.
    """
}


chart_cols = st.columns(4, gap="small")

for chart_col, (chart_title, segment_column) in zip(
    chart_cols,
    segment_columns
):

    with chart_col:

        with st.container(border=True):

            title_col, info_col = st.columns(
                [5, 1],
                vertical_alignment="center"
            )

            with title_col:
                st.markdown(
                    f"""
                    <div style="
                        font-size:14px;
                        font-weight:700;
                        color:#252B33;
                        margin-bottom:4px;
                    ">
                        {chart_title}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with info_col:
                with st.popover("ⓘ"):
                    st.markdown(chart_information[segment_column])

            if segment_column not in df.columns:
                st.warning(f"Missing column: {segment_column}")
                continue

            # SELECT METRIC

            if metric_option == "Customer Count":

                chart_df = (
                    df.groupby(segment_column, dropna=False)[
                        "master_company_name"
                    ]
                    .nunique()
                    .reset_index()
                )

            elif metric_option == "Revenue Contribution (₱)":

                chart_df = (
                    df.groupby(segment_column, dropna=False)[
                        "total_untaxed_sales"
                    ]
                    .sum()
                    .reset_index()
                )

            else:

                chart_df = (
                    df.groupby(segment_column, dropna=False)[
                        "amount_overdue"
                    ]
                    .sum()
                    .reset_index()
                )

            chart_df.columns = ["Segment", "Value"]

            chart_df["Segment"] = (
                chart_df["Segment"].fillna("Unclassified")
            )

            total_value = chart_df["Value"].sum()

            chart_df["Share"] = (
                chart_df["Value"] / total_value * 100
                if total_value != 0
                else 0
            )

            sort_order = segment_sort_orders[segment_column]

            additional_segments = [
                segment
                for segment in chart_df["Segment"].tolist()
                if segment not in sort_order
            ]

            sort_order = sort_order + additional_segments

            max_value = (
                chart_df["Value"].max()
                if not chart_df.empty
                else 0
            )

            x_max = max_value * 1.25 if max_value > 0 else 1

            chart_df["Value_Label"] = chart_df["Value"].apply(
                lambda x: f"{x:,.0f}"
            )

            base = alt.Chart(chart_df).encode(
                x=alt.X(
                    "Value:Q",
                    title=axis_title,
                    scale=alt.Scale(
                        domain=[0, x_max],
                        nice=False
                    ),
                    axis=alt.Axis(
                        titleFontSize=11,
                        titleFontWeight="normal",
                        titleColor="#737B86",
                        titlePadding=7,
                        labelFontSize=10,
                        labelColor="#737B86",
                        format=number_format,
                        grid=False,
                        ticks=False,
                        domain=False
                    )
                ),
                y=alt.Y(
                    "Segment:N",
                    sort=sort_order,
                    title=None,
                    axis=alt.Axis(
                        labelFontSize=10,
                        labelColor="#5F6873",
                        labelPadding=4,
                        labelLimit=125,
                        ticks=False,
                        domain=False,
                        grid=False
                    )
                ),
                tooltip=[
                    alt.Tooltip("Segment:N", title="Segment"),
                    alt.Tooltip(
                        "Value:Q",
                        title=axis_title,
                        format=number_format
                    ),
                    alt.Tooltip(
                        "Share:Q",
                        title="Share",
                        format=".1f"
                    )
                ]
            )

            bar_color = (
                "#2E8B57"
                if segment_column == "longevity_grade"
                else "#2878B5"
            )

            bars = base.mark_bar(
                color=bar_color,
                size=13,
                cornerRadiusEnd=3
            )

            value_labels = base.mark_text(
                align="left",
                baseline="middle",
                dx=4,
                fontSize=10,
                fontWeight="bold",
                color="#252B33",
                clip=False
            ).encode(
                text=alt.Text("Value_Label:N")
            )

            chart = (
                alt.layer(
                    bars,
                    value_labels
                )
                .properties(
                    height=245,
                    padding={
                        "left": 2,
                        "right": 12,
                        "top": 5,
                        "bottom": 5
                    }
                )
                .configure_view(stroke=None)
                .configure_axis(grid=False)
            )

            st.altair_chart(
                chart,
                use_container_width=True
            )


st.divider()


# ==================================================
# 2. CUSTOMER PROFILE SCORES
# ==================================================

st.markdown(
    '<div class="section-heading">Customer Profile Scores</div>',
    unsafe_allow_html=True
)

st.caption(
    "Average customer scores across the currently selected portfolio."
)

overall_profile_score = df["priority_score"].mean()
cashflow_score = df["cashflow_risk_scores"].mean()
revenue_score = df["revenue_scores"].mean()
loyalty_score = df["loyalty_scores"].mean()


def assign_grade(score):

    if pd.isna(score):
        return "Ungraded"
    elif score >= 90:
        return "A - Ideal"
    elif score >= 70:
        return "B - Stable"
    elif score >= 50:
        return "C - Sub-optimal"
    else:
        return "D - Low Value"


overall_longevity_grade = assign_grade(overall_profile_score)


# OVERALL LONGEVITY GRADE FIRST

col1, col2 = st.columns(2, gap="small")

col1.metric(
    "Overall Longevity Grade",
    overall_longevity_grade
)

render_dod_metric(
    col2,
    "Overall Profile Score",
    f"{overall_profile_score:.2f}" if pd.notna(overall_profile_score) else "N/A",
    overall_profile_score,
    prev_overall_score if previous_snapshot_date is not None else None,
    decimals=2,
)

# COMPONENT SCORES

col1, col2, col3 = st.columns(3, gap="small")

render_dod_metric(
    col1, "Cash Flow Risk Score",
    f"{cashflow_score:.2f}" if pd.notna(cashflow_score) else "N/A",
    cashflow_score,
    prev_cashflow_score if previous_snapshot_date is not None else None,
    decimals=2,
    help_text="Measures customer payment terms and overdue receivables exposure.",
)
render_dod_metric(
    col2, "Revenue Score",
    f"{revenue_score:.2f}" if pd.notna(revenue_score) else "N/A",
    revenue_score,
    prev_revenue_score if previous_snapshot_date is not None else None,
    decimals=2,
    help_text="Measures the customer's contribution to total revenue.",
)
render_dod_metric(
    col3, "Purchasing Behaviour Score",
    f"{loyalty_score:.2f}" if pd.notna(loyalty_score) else "N/A",
    loyalty_score,
    prev_loyalty_score if previous_snapshot_date is not None else None,
    decimals=2,
    help_text="Measures purchasing frequency and customer purchasing behaviour.",
)

st.divider()


# ==================================================
# 3. CUSTOMER PRIORITY & ACTION CENTER
# ==================================================

st.markdown(
    '<div class="section-heading">Customer Priority & Action Center</div>',
    unsafe_allow_html=True
)


# ==================================================
# REVIEW ACTIVE QUOTATIONS
# ==================================================

st.markdown(
    '<div class="section-blue" style="font-size:14px; '
    'font-weight:700; margin-top:16px; margin-bottom:8px;">'
    'Review Active Quotations</div>',
    unsafe_allow_html=True
)

customers_with_active_quotations = df[
    df["active_quotation_count"].fillna(0) > 0
]["master_company_name"].nunique()

active_quotation_count = (
    df["active_quotation_count"].fillna(0).sum()
)

expiring_quotation_count = (
    df["expiring_quotation_count"].fillna(0).sum()
)

active_quotation_amount = (
    df["active_quotation_amount"].fillna(0).sum()
)

col1, col2, col3, col4 = st.columns(4, gap="small")

render_dod_metric(
    col1, "Customers with Active Quotations", f"{customers_with_active_quotations:,.0f}",
    customers_with_active_quotations,
    prev_customers_with_active_quotations if previous_snapshot_date is not None else None,
    help_text="Number of unique customers with at least one active quotation.",
)
render_dod_metric(
    col2, "Active Quotations Count", f"{active_quotation_count:,.0f}",
    active_quotation_count,
    prev_active_quotation_count if previous_snapshot_date is not None else None,
    help_text="Total number of active quotations.",
)
render_dod_metric(
    col3, "Quotations Expiring in 7 Days", f"{expiring_quotation_count:,.0f}",
    expiring_quotation_count,
    prev_expiring_quotation_count if previous_snapshot_date is not None else None,
    help_text="Active quotations with a validity date within the next 7 days.",
)
render_dod_metric(
    col4, "Active Quotation Amount", f"₱{active_quotation_amount:,.0f}",
    active_quotation_amount,
    prev_active_quotation_amount if previous_snapshot_date is not None else None,
    prefix="₱",
    help_text="Total untaxed amount of active quotations.",
)


# ==================================================
# COLLECT OVERDUE PAYMENTS
# ==================================================

st.markdown(
    '<div class="section-red" style="font-size:14px; '
    'font-weight:700; margin-top:16px; margin-bottom:8px;">'
    'Collect Overdue Payments</div>',
    unsafe_allow_html=True
)

overdue_customers = df[
    df["amount_overdue"].fillna(0) > 0
]["master_company_name"].nunique()

overdue_invoices = (
    df["count_invoices_overdue"].fillna(0).sum()
)

overdue_ar = (
    df["amount_overdue"].fillna(0).sum()
)

total_ar = df["ar_amount"].fillna(0).sum()

overdue_ar_percentage = (
    overdue_ar / total_ar * 100
    if total_ar > 0
    else 0
)

overdue_df = df[
    (df["amount_overdue"].fillna(0) > 0) &
    (df["count_invoices_overdue"].fillna(0) > 0)
].copy()

total_overdue_invoice_count = (
    overdue_df["count_invoices_overdue"].sum()
)

if total_overdue_invoice_count > 0:

    avg_days_overdue_ar = (
        (
            overdue_df["avg_days_overdue"].fillna(0) *
            overdue_df["count_invoices_overdue"]
        ).sum()
        / total_overdue_invoice_count
    )

else:
    avg_days_overdue_ar = 0

col1, col2, col3, col4 = st.columns(4, gap="small")

render_dod_metric(
    col1, "Customers with Overdue AR", f"{overdue_customers:,.0f}",
    overdue_customers,
    prev_overdue_customers if previous_snapshot_date is not None else None,
    color_mode="inverse",
    help_text="Unique customers with an outstanding overdue balance.",
)
render_dod_metric(
    col2, "Overdue Invoices", f"{overdue_invoices:,.0f}",
    overdue_invoices,
    prev_overdue_invoices if previous_snapshot_date is not None else None,
    color_mode="inverse",
    help_text="Total number of invoices currently overdue.",
)

overdue_ar_dod_value = (
    overdue_ar - prev_overdue_ar
    if previous_snapshot_date is not None else None
)
render_dod_metric(
    col3,
    "Overdue AR",
    f"₱{overdue_ar:,.0f} ({overdue_ar_percentage:.1f}%)",
    overdue_ar,
    prev_overdue_ar if previous_snapshot_date is not None else None,
    prefix="₱",
    color_mode="inverse",
    help_text="Percentage of total AR is shown beside the overdue balance.",
)

render_dod_metric(
    col4, "Avg Days Overdue AR", f"{avg_days_overdue_ar:,.0f} days",
    avg_days_overdue_ar,
    prev_avg_days_overdue if previous_snapshot_date is not None else None,
    suffix=" days",
    color_mode="inverse",
    help_text="Weighted average days overdue across overdue invoices.",
)


# ==================================================
# ENGAGE GROWTH OPPORTUNITIES
# ==================================================

st.markdown(
    '<div class="section-green" style="font-size:14px; '
    'font-weight:700; margin-top:16px; margin-bottom:8px;">'
    'Engage Growth Opportunities</div>',
    unsafe_allow_html=True
)

growth_opportunity_segments = [
    "Developing High-Value",
    "Developing Mid-Value",
    "High Value-First Time"
]

normalized_behaviour = (
    df["behaviour_segment"]
    .astype(str)
    .str.strip()
    .str.lower()
    .str.replace("_", " ", regex=False)
    .str.replace("-", " ", regex=False)
    .str.replace(r"\s+", " ", regex=True)
)

normalized_growth_segments = [
    segment.lower().replace("-", " ")
    for segment in growth_opportunity_segments
]

growth_opportunity_df = df[
    normalized_behaviour.isin(normalized_growth_segments)
].copy()

growth_opportunity_customers = (
    growth_opportunity_df["master_company_name"].nunique()
)

inactive_growth_opportunity_customers = (
    growth_opportunity_df[
        growth_opportunity_df[
            "days_since_last_purchase"
        ].fillna(0) > 90
    ]["master_company_name"].nunique()
)

col1, col2 = st.columns(2, gap="small")

render_dod_metric(
    col1, "Growth Opportunity Customers", f"{growth_opportunity_customers:,.0f}",
    growth_opportunity_customers,
    prev_growth_customers if previous_snapshot_date is not None else None,
    help_text=(
        "Includes Developing High-Value, Developing Mid-Value, "
        "and High Value-First Time customers."
    ),
)
render_dod_metric(
    col2, "Inactive Growth Opportunity Customers",
    f"{inactive_growth_opportunity_customers:,.0f}",
    inactive_growth_opportunity_customers,
    prev_inactive_growth_customers if previous_snapshot_date is not None else None,
    color_mode="inverse",
    help_text=(
        "Growth opportunity customers with no purchase "
        "in the last 90 days."
    ),
)


# ==================================================
# COMPLETE CUSTOMER PROFILE
# ==================================================

st.markdown(
    """
    <div style="
        font-size:17px;
        font-weight:700;
        color:#252B33;
        margin-top:14px;
        margin-bottom:4px;
    ">
        Complete Customer Profile
    </div>
    <div style="
        font-size:11px;
        color:#737B86;
        margin-bottom:8px;
    ">
        Search, filter, and explore individual customer profiles.
    </div>
    """,
    unsafe_allow_html=True
)


# ==================================================
# CUSTOMER TABLE FILTERS
# EXACTLY TWO ROWS
# ==================================================

table_df = df.copy()

filter_row1 = st.columns(
    [1.4, 1, 1, 1, 1, 1],
    gap="small"
)


# RECOMMENDED ACTION

with filter_row1[0]:

    action_options = sorted(
        table_df["recommended_action"]
        .dropna()
        .astype(str)
        .loc[lambda s: s.str.strip() != ""]
        .unique()
    )

    selected_actions = st.multiselect(
        "Recommended Action",
        options=action_options,
        default=[],
        key="table_recommended_action_filter"
    )


# AE NAME

with filter_row1[1]:

    ae_options = sorted(
        table_df["employee_name"].dropna().unique()
    )

    selected_ae = st.multiselect(
        "AE Name",
        options=ae_options,
        default=[],
        key="table_ae_filter"
    )


# ACTIVE QUOTATIONS

with filter_row1[2]:

    active_quotation_filter = st.selectbox(
        "Active Quotations",
        ["All", "Yes", "No"],
        key="table_quotation_filter"
    )


# EXPIRING QUOTATIONS

with filter_row1[3]:

    expiring_quotation_filter = st.selectbox(
        "Quotations Expiring in 7 Days",
        ["All", "Yes", "No"],
        key="table_expiring_quotation_filter"
    )


# SELLER STATUS

with filter_row1[4]:

    seller_status_filter = st.selectbox(
        "Seller Status",
        ["All", "Active", "Lapsing", "Inactive"],
        key="table_seller_status_filter"
    )


# NEW CUSTOMERS

with filter_row1[5]:

    new_customer_filter = st.selectbox(
        "New Customers (L30D)",
        ["All", "Yes", "No"],
        key="table_new_customer_filter"
    )


# ROW 2

filter_row2 = st.columns(
    [1, 1, 1, 1, 1],
    gap="small"
)


# OVERDUE AR

with filter_row2[0]:

    overdue_ar_filter = st.selectbox(
        "W/ Overdue AR",
        ["All", "Yes", "No"],
        key="table_overdue_filter"
    )


# LONGEVITY GRADE

with filter_row2[1]:

    selected_grades = st.multiselect(
        "Longevity Grade",
        options=sorted(table_df["longevity_grade"].dropna().unique()),
        default=[],
        key="table_grade_filter"
    )


# REVENUE SEGMENT

with filter_row2[2]:

    selected_revenue_segments = st.multiselect(
        "Revenue Segment",
        options=sorted(table_df["revenue_segment"].dropna().unique()),
        default=[],
        key="table_revenue_filter"
    )


# BEHAVIOUR SEGMENT

with filter_row2[3]:

    selected_behaviour_segments = st.multiselect(
        "Behaviour Segment",
        options=sorted(table_df["behaviour_segment"].dropna().unique()),
        default=[],
        key="table_behaviour_filter"
    )


# CASH FLOW RISK

with filter_row2[4]:

    selected_cashflow_segments = st.multiselect(
        "Cash Flow Risk Segment",
        options=sorted(
            table_df["cashflow_risk_segment"].dropna().unique()
        ),
        default=[],
        key="table_cashflow_filter"
    )


# ==================================================
# APPLY TABLE FILTERS
# ==================================================

if selected_actions:
    table_df = table_df[
        table_df["recommended_action"].isin(selected_actions)
    ]

if selected_ae:
    table_df = table_df[
        table_df["employee_name"].isin(selected_ae)
    ]

if active_quotation_filter == "Yes":
    table_df = table_df[
        table_df["active_quotation_count"].fillna(0) > 0
    ]

elif active_quotation_filter == "No":
    table_df = table_df[
        table_df["active_quotation_count"].fillna(0) == 0
    ]

if expiring_quotation_filter == "Yes":
    table_df = table_df[
        table_df["expiring_quotation_count"].fillna(0) > 0
    ]

elif expiring_quotation_filter == "No":
    table_df = table_df[
        table_df["expiring_quotation_count"].fillna(0) == 0
    ]

if seller_status_filter != "All":
    table_df = table_df[
        table_df["recency_status"] == seller_status_filter
    ]

if new_customer_filter == "Yes":
    table_df = table_df[
        table_df["new_customer_l30d"].fillna(0) == 1
    ]

elif new_customer_filter == "No":
    table_df = table_df[
        table_df["new_customer_l30d"].fillna(0) == 0
    ]

if overdue_ar_filter == "Yes":
    table_df = table_df[
        table_df["amount_overdue"].fillna(0) > 0
    ]

elif overdue_ar_filter == "No":
    table_df = table_df[
        table_df["amount_overdue"].fillna(0) <= 0
    ]

if selected_grades:
    table_df = table_df[
        table_df["longevity_grade"].isin(selected_grades)
    ]

if selected_revenue_segments:
    table_df = table_df[
        table_df["revenue_segment"].isin(selected_revenue_segments)
    ]

if selected_behaviour_segments:
    table_df = table_df[
        table_df["behaviour_segment"].isin(selected_behaviour_segments)
    ]

if selected_cashflow_segments:
    table_df = table_df[
        table_df["cashflow_risk_segment"].isin(selected_cashflow_segments)
    ]


# ==================================================
# CUSTOMER TABLE DISPLAY
# ==================================================

table_df["priority_score"] = pd.to_numeric(
    table_df["priority_score"],
    errors="coerce"
)

table_df = table_df.sort_values(
    by="priority_score",
    ascending=False,
    na_position="last",
    kind="mergesort"
).reset_index(drop=True)


# DEFAULT VISIBLE COLUMNS

priority_columns = [
    "sales_rank",
    "master_company_name",
    "priority_score",
    "recommended_action",
    "longevity_grade",
    "payment_terms",
    "total_orders",
    "total_untaxed_sales",
    "amount_overdue",
    "active_quotation_count",
    "expiring_quotation_count",
    "active_quotation_amount",
    "days_since_last_purchase",
    "revenue_segment",
    "behaviour_segment",
    "cashflow_risk_segment"
]

default_visible_columns = [
    col for col in priority_columns
    if col in table_df.columns
]


# TABLE INFORMATION

st.caption(
    f"Showing {len(table_df):,} of {len(df):,} customers "
    f"| {len(default_visible_columns):,} default columns displayed "
    "| Sorted by Priority Score (Highest to Lowest)"
)


# COLUMN FORMATTING

column_config = {}

for col in table_df.select_dtypes(include="number").columns:
    column_config[col] = st.column_config.NumberColumn(
        col,
        format="%,.2f"
    )

currency_columns = [
    "total_untaxed_sales",
    "amount_overdue",
    "active_quotation_amount"
]

for col in currency_columns:
    if col in table_df.columns:
        column_config[col] = st.column_config.NumberColumn(
            col,
            format="₱%,.2f"
        )

integer_columns = [
    "sales_rank",
    "priority_score",
    "total_orders",
    "active_quotation_count",
    "expiring_quotation_count"
]

for col in integer_columns:
    if col in table_df.columns:
        column_config[col] = st.column_config.NumberColumn(
            col,
            format="%d"
        )

for col in table_df.columns:
    if col not in default_visible_columns:
        column_config[col] = None


# ==================================================
# CONDITIONAL CELL COLORS
# ==================================================

risk_colors = {
    "Very Healthy": "#D9F0E2",
    "Healthy": "#E7F3E9",
    "Low Risk": "#FFF0CC",
    "High Risk": "#FCE0DC",
    "Unspecified Payment Terms": "#E9E9EC",
    "Unspecified Terms": "#E9E9EC"
}


def color_cashflow_risk(value):

    color = risk_colors.get(str(value).strip(), "")

    if not color:
        return ""

    text_color = (
        "#A93226"
        if str(value).strip() == "High Risk"
        else "#252B33"
    )

    return (
        f"background-color: {color}; "
        f"color: {text_color}; "
        "font-weight: 600;"
    )


def color_recommended_action(value):

    value = str(value).lower()

    if "collect" in value:
        return (
            "background-color: #FCE0DC; "
            "color: #A93226; "
            "font-weight: 600;"
        )

    if "review terms" in value or "renegotiate" in value:
        return (
            "background-color: #FFF0CC; "
            "color: #805B10; "
            "font-weight: 600;"
        )

    if "re-engage" in value or "reassess" in value:
        return (
            "background-color: #E9E9EC; "
            "color: #454B54; "
            "font-weight: 600;"
        )

    if "retain" in value or "grow" in value or "develop" in value:
        return (
            "background-color: #E7F3E9; "
            "color: #276749; "
            "font-weight: 600;"
        )

    return ""


def color_overdue_amount(value):

    try:
        if pd.notna(value) and float(value) > 0:
            return (
                "background-color: #FCE0DC; "
                "color: #A93226; "
                "font-weight: 700;"
            )
    except (ValueError, TypeError):
        pass

    return ""


def color_purchase_recency(value):

    try:
        if pd.notna(value) and float(value) > 90:
            return (
                "background-color: #FCE0DC; "
                "color: #A93226; "
                "font-weight: 600;"
            )
    except (ValueError, TypeError):
        pass

    return ""


def color_active_quotation_count(value):

    try:
        if pd.notna(value) and float(value) >= 1:
            return (
                "background-color: #D9F0E2; "
                "color: #276749; "
                "font-weight: 700;"
            )
    except (ValueError, TypeError):
        pass

    return ""


# PRIORITY SCORE COLOR SCALE

priority_cmap = LinearSegmentedColormap.from_list(
    "blue_gradient",
    [
        "#EAF3FB",
        "#B8D4ED",
        "#6FA8D8",
        "#2878B5",
        "#174A78"
    ]
)


def color_priority_score(value):

    if pd.isna(value):
        return ""

    try:
        value = float(value)
    except (ValueError, TypeError):
        return ""

    if not 0 <= value <= 100:
        return ""

    color = to_hex(priority_cmap(value / 100))

    text_color = "#FFFFFF" if value >= 65 else "#17324A"

    return (
        f"background-color: {color}; "
        f"color: {text_color}; "
        "font-weight: 700;"
    )


# APPLY STYLES

styled_df = table_df.style

if "priority_score" in table_df.columns:
    styled_df = styled_df.map(
        color_priority_score,
        subset=["priority_score"]
    )

if "cashflow_risk_segment" in table_df.columns:
    styled_df = styled_df.map(
        color_cashflow_risk,
        subset=["cashflow_risk_segment"]
    )

if "recommended_action" in table_df.columns:
    styled_df = styled_df.map(
        color_recommended_action,
        subset=["recommended_action"]
    )

if "amount_overdue" in table_df.columns:
    styled_df = styled_df.map(
        color_overdue_amount,
        subset=["amount_overdue"]
    )

if "days_since_last_purchase" in table_df.columns:
    styled_df = styled_df.map(
        color_purchase_recency,
        subset=["days_since_last_purchase"]
    )

if "active_quotation_count" in table_df.columns:
    styled_df = styled_df.map(
        color_active_quotation_count,
        subset=["active_quotation_count"]
    )


# DISPLAY CUSTOMER TABLE

st.dataframe(
    styled_df,
    column_config=column_config,
    column_order=default_visible_columns,
    use_container_width=True,
    hide_index=True,
    height=750,
    key="customer_master_table"
)


# DOWNLOAD FILTERED CUSTOMER DATA

csv = table_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Complete Customer Data (CSV)",
    data=csv,
    file_name="promocentral_customer_profiles.csv",
    mime="text/csv"
)


# ==================================================
# DEVELOPER WATERMARK
# ==================================================

st.markdown("""
<div class="developer-watermark">
    Developed by: Paolo Magalona
</div>
""", unsafe_allow_html=True)
