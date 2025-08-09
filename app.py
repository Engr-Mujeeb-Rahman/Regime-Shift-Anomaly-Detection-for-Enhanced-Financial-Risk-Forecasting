# Import necessary libraries
import streamlit as st
import pandas as pd
import numpy as np
import base64
import plotly.graph_objects as go
import plotly.express as px

# Load your dataset
data = pd.read_csv('data_without_outliers.csv')

# Set page configuration
st.set_page_config(
    page_icon="Logo4.png",
    page_title="Financial Dashboard",
    layout="wide"
)

# Function to convert an image file to base64 encoding
def get_img_as_base64(file):
    with open(file, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

# Convert the local image "HERO.jpg" to base64 encoding
Background_img = get_img_as_base64("background.jpg")  # Replace with your local image path

def Line_Break(width):
    line_code = f"""
        <hr style="border: none; height: 2px;width: {width}%; background: linear-gradient(90deg, rgba(216,82,82,1) 13%, rgba(237,242,6,1) 57%, rgba(226,0,255,1) 93%); margin: 0 auto;" />
    """
    st.markdown(line_code, unsafe_allow_html=True)

def Line_Break_start(width):
    line_code = f"""
        <hr style="border: none; height: 2px;width: {width}%; background: linear-gradient(90deg, rgba(216,82,82,1) 13%, rgba(237,242,6,1) 57%, rgba(226,0,255,1) 93%);" />
    """
    st.markdown(line_code, unsafe_allow_html=True)

def heading(heading, color):
    heading_code = f"""
        <{heading} style='text-align: center;color: {color};'>Financial Dashboard</{heading}>
    """
    st.markdown(heading_code, unsafe_allow_html=True)

# Define CSS styling
page_bg_img = f"""
<style>
[data-testid="stAppViewContainer"] > .main {{
    background-image: url("data:image/jpeg;base64,{Background_img}");
    background-size: 100%;
    background-position: top left;
}}

[data-testid="stHeader"] {{
    background: rgba(0,0,0,0);
}}

[data-testid="stSidebar"] > div:first-child {{
    background: #0d425d;
}}

.st-emotion-cache-h4xjwg {{
    display: none;
}}

.st-emotion-cache-1jicfl2 {{
    width: 100%;
    padding: 1rem 1rem 1rem;
    min-width: auto;
    max-width: initial;
}}

h1 {{
    font-family: "Source Sans Pro", sans-serif;
    font-weight: 700;
    color: rgb(250, 250, 250);
    padding: 1.25rem 0px 1rem;
    margin: 0px;
    font-size: 60px;
    line-height: 1.2;
}}

.st-emotion-cache-j5r0tf {{
    width: calc(20% - 1rem);
    flex: 1 1 calc(20% - 1rem);
    padding: 10px;
    border:1px solid white;
    background: #ffc10721;
    border-radius: 8px;
    box-shadow: 0 5px 32px rgb(22 131 144 / 70%);
}}

.js-plotly-plot .plotly .user-select-none {{
    border:1px solid white;
    background: #2a391854;
    border-radius: 8px;
    box-shadow: 0 5px 32px rgb(22 131 144 / 70%);
}}

[data-testid="stSidebar"] > div:first-child {{
    background: #168390;
}}
</style>
"""

# Apply CSS styling to the Streamlit app
st.markdown(page_bg_img, unsafe_allow_html=True)

# Define the HTML and CSS for centered metrics
metric_html = """
    <div style="text-align: center;background:#13243d;margin-bottom: 40px;border-radius: 8px;border: 1px solid yellow;">
        <p style="font-size: 20px; margin: 0; color : white;">{label}</p>
        <p style="font-size: 32px; margin: 0; font-weight: bold;color : white;">{value}</p>
    </div>
"""

# Main app layout
col1, col2 = st.columns([1, 4])

with col1:
    st.image("Logo4.png")
    
    # Calculate key metrics
    total_records = data.shape[0]
    total_features = data.shape[1]
    crisis_count = data[data['Crisis_Label'] == 1].shape[0]
    non_crisis_count = data[data['Crisis_Label'] == 0].shape[0]
    default_risk_high = data[data['Loan_Default_Risk'] > 0.5].shape[0]
    default_risk_low = data[data['Loan_Default_Risk'] <= 0.5].shape[0]
    
    # Get data types information
    data_types = data.dtypes
    unique_data_types = set(data_types)
    num_unique_data_types = len(unique_data_types)
    
    # Display metrics
    st.markdown(metric_html.format(label="Total Records", value=total_records), unsafe_allow_html=True)
    st.markdown(metric_html.format(label="Total Features", value=total_features), unsafe_allow_html=True)
    st.markdown(metric_html.format(label="Crisis Periods", value=crisis_count), unsafe_allow_html=True)
    st.markdown(metric_html.format(label="Non-Crisis Periods", value=non_crisis_count), unsafe_allow_html=True)
    st.markdown(metric_html.format(label="High Default Risk", value=default_risk_high), unsafe_allow_html=True)
    st.markdown(metric_html.format(label="Low Default Risk", value=default_risk_low), unsafe_allow_html=True)
    st.markdown(metric_html.format(label="Unique Data Types", value=num_unique_data_types), unsafe_allow_html=True)

with col2:
    st.title("Financial Dashboard: Regime Shift and Anomaly Detection")
    Line_Break(100)
    
    # First row of visualizations
    inner_col1, inner_col2 = st.columns(2)
    
    with inner_col1:
        # Crisis Label Distribution
        st.subheader("Market Crisis Distribution")
        fig_crisis = px.pie(data, names="Crisis_Label", 
                           color="Crisis_Label",
                           color_discrete_map={0: "green", 1: "red"},
                           hole=0.3,
                           labels={"Crisis_Label": "Crisis (0=No, 1=Yes)"})
        fig_crisis.update_layout(
            plot_bgcolor="rgba(0, 0, 0, 0)",
            paper_bgcolor="rgba(0, 0, 0, 0)",
        )
        st.plotly_chart(fig_crisis)
    
    with inner_col2:
        # Loan Default Risk Distribution
        st.subheader("Loan Default Risk Distribution")
        data['Default_Risk_Category'] = np.where(data['Loan_Default_Risk'] > 0.5, 'High Risk', 'Low Risk')
        fig_default = px.pie(data, names="Default_Risk_Category", 
                            color="Default_Risk_Category",
                            color_discrete_map={'High Risk': "red", 'Low Risk': "green"},
                            hole=0.3)
        fig_default.update_layout(
            plot_bgcolor="rgba(0, 0, 0, 0)",
            paper_bgcolor="rgba(0, 0, 0, 0)",
        )
        st.plotly_chart(fig_default)
    
    # Second row of visualizations
    inner_col3, inner_col4 = st.columns(2)
    
    with inner_col3:
        # Equity Return Distribution
        st.subheader("Equity Return Distribution")
        fig_equity = px.histogram(data, x="Equity_Return (Target for ARIMA)", 
                                 color="Crisis_Label",
                                 nbins=30,
                                 color_discrete_map={0: "green", 1: "red"},
                                 labels={"Crisis_Label": "Crisis"})
        fig_equity.update_layout(
            plot_bgcolor="rgba(0, 0, 0, 0)",
            paper_bgcolor="rgba(0, 0, 0, 0)",
        )
        st.plotly_chart(fig_equity)
    
    with inner_col4:
        # Volatility Index vs Bond Yield
        st.subheader("Volatility Index vs Bond Yield")
        fig_volatility = px.scatter(data, x="Bond_yield", y="Volatility_Index", 
                                  color="Crisis_Label",
                                  color_discrete_map={0: "green", 1: "red"},
                                  labels={"Crisis_Label": "Crisis"})
        fig_volatility.update_layout(
            plot_bgcolor="rgba(0, 0, 0, 0)",
            paper_bgcolor="rgba(0, 0, 0, 0)",
        )
        st.plotly_chart(fig_volatility)

# Third row of visualizations
big_col1, big_col2 = st.columns(2)

with big_col1:
    # GDP Growth by Crisis Status
    st.subheader("GDP Growth by Crisis Status")
    fig_gdp = px.box(data, x="Crisis_Label", y="GDP_Growth", 
                    color="Crisis_Label",
                    color_discrete_map={0: "green", 1: "red"},
                    labels={"Crisis_Label": "Crisis (0=No, 1=Yes)"})
    fig_gdp.update_layout(
        plot_bgcolor="rgba(0, 0, 0, 0)",
        paper_bgcolor="rgba(0, 0, 0, 0)",
    )
    st.plotly_chart(fig_gdp)

with big_col2:
    # Inflation Rate Distribution
    st.subheader("Inflation Rate by Crisis Status")
    fig_inflation = px.violin(data, x="Crisis_Label", y="Inflation", 
                            color="Crisis_Label",
                            color_discrete_map={0: "green", 1: "red"},
                            box=True,
                            points="all",
                            labels={"Crisis_Label": "Crisis (0=No, 1=Yes)"})
    fig_inflation.update_layout(
        plot_bgcolor="rgba(0, 0, 0, 0)",
        paper_bgcolor="rgba(0, 0, 0, 0)",
    )
    st.plotly_chart(fig_inflation)

# Footer section
footer = """
    <style>
    .footer {
        left: 0;
        bottom: 0;
        width: 100%;
        text-align: center;
        padding: 10px;
        border-radius: 10px;
        font-size: 14px;
        color: #fcfcfc;
        margin-top: 20px;
    }
    </style>
    <div class="footer">
        <p>Developed by Mujeeb Akbar | © 2024 All Rights Reserved</p>
    </div>
"""
st.markdown(footer, unsafe_allow_html=True)