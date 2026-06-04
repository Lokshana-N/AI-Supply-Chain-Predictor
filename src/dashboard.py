import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="AI Supply Chain Predictor",
    layout="wide"
)

# -----------------------------------
# LOAD DATA
# -----------------------------------

df = pd.read_csv(
    "data/clean_supply_chain.csv"
)

# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.title("📦 Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Executive Dashboard",
        "Inventory Intelligence",
        "Supplier Intelligence",
        "Logistics Intelligence",
        "Risk Predictor",
        "AI Assistant"
    ]
)

# ===================================
# EXECUTIVE DASHBOARD
# ===================================

if page == "Executive Dashboard":

    st.title("📊 Executive Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Records",
        len(df)
    )

    col2.metric(
        "Suppliers",
        df["supplier_id"].nunique()
    )

    col3.metric(
        "Countries",
        df["supplier_country"].nunique()
    )

    col4.metric(
        "Avg Delay %",
        round(
            df["delay_probability"].mean(),
            2
        )
    )

    st.divider()

    risk_fig = px.pie(
        df,
        names="risk_classification",
        title="Risk Distribution"
    )

    st.plotly_chart(
        risk_fig,
        use_container_width=True
    )

    delay_fig = px.histogram(
        df,
        x="delay_probability",
        title="Delay Probability"
    )

    st.plotly_chart(
        delay_fig,
        use_container_width=True
    )

# ===================================
# INVENTORY PAGE
# ===================================

elif page == "Inventory Intelligence":

    st.title("📦 Inventory Intelligence")

    st.metric(
        "Average Inventory",
        round(
            df["warehouse_inventory_level"].mean(),
            2
        )
    )

    fig = px.histogram(
        df,
        x="warehouse_inventory_level",
        title="Warehouse Inventory Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ===================================
# SUPPLIER PAGE
# ===================================

elif page == "Supplier Intelligence":

    st.title("🏭 Supplier Intelligence")

    st.metric(
        "Average Reliability",
        round(
            df["supplier_reliability_score"].mean(),
            2
        )
    )

    fig = px.histogram(
        df,
        x="supplier_reliability_score",
        title="Supplier Reliability Score"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    country_fig = px.bar(
        df["supplier_country"]
        .value_counts()
        .head(10)
        .reset_index(),
        x="supplier_country",
        y="count",
        title="Top Supplier Countries"
    )

    st.plotly_chart(
        country_fig,
        use_container_width=True
    )

# ===================================
# LOGISTICS PAGE
# ===================================

elif page == "Logistics Intelligence":

    st.title("🚚 Logistics Intelligence")

    st.metric(
        "Average Shipping Cost",
        round(
            df["shipping_costs"].mean(),
            2
        )
    )

    cost_fig = px.box(
        df,
        y="shipping_costs",
        title="Shipping Cost Analysis"
    )

    st.plotly_chart(
        cost_fig,
        use_container_width=True
    )

    lead_fig = px.histogram(
        df,
        x="lead_time_days",
        title="Lead Time Distribution"
    )

    st.plotly_chart(
        lead_fig,
        use_container_width=True
    )
    # ===================================
# RISK PREDICTOR
# ===================================

elif page == "Risk Predictor":

    st.title("⚠️ Risk Predictor")

    inventory = st.number_input(
        "Inventory Level",
        value=500.0
    )

    lead_time = st.number_input(
        "Lead Time Days",
        value=10.0
    )

    reliability = st.slider(
        "Supplier Reliability",
        0.0,
        1.0,
        0.5
    )

    delay = st.slider(
        "Delay Probability",
        0.0,
        1.0,
        0.5
    )

    if st.button("Predict Risk"):

        if delay > 0.7:
            risk = "High Risk"

        elif delay > 0.4:
            risk = "Moderate Risk"

        else:
            risk = "Low Risk"

        st.success(
            f"Predicted Risk: {risk}"
        )
        # ===================================
# AI ASSISTANT
# ===================================

elif page == "AI Assistant":

    from ai_suggest import get_ai_advice

    st.title("🤖 AI Supply Chain Assistant")

    question = st.text_area(
        "Ask a Supply Chain Question"
    )

    if st.button("Generate Advice"):

        if question.strip():

            with st.spinner(
                "Generating AI Recommendation..."
            ):

                answer = get_ai_advice(question)

                st.success(answer)

        else:

            st.warning(
                "Please enter a question."
            )