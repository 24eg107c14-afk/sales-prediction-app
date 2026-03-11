import streamlit as st
import pandas as pd

# Linear Regression Model Coefficients
intercept = 3.16
tv_coef = 0.044
radio_coef = 0.187
news_coef = 0.002


# Prediction Function
def predict_sales(tv, radio, newspaper):
    prediction = (
        intercept
        + (tv_coef * tv)
        + (radio_coef * radio)
        + (news_coef * newspaper)
    )
    return max(0, prediction)


# Impact Calculation
def calculate_impacts(tv, radio, newspaper):

    tv_impact = abs(tv_coef * tv)
    radio_impact = abs(radio_coef * radio)
    news_impact = abs(news_coef * newspaper)

    total = tv_impact + radio_impact + news_impact

    tv_percent = (tv_impact / total) * 100 if total else 0
    radio_percent = (radio_impact / total) * 100 if total else 0
    news_percent = (news_impact / total) * 100 if total else 0

    return {
        "TV Impact Score": tv_impact,
        "Radio Impact Score": radio_impact,
        "Newspaper Impact Score": news_impact,
        "TV Impact %": tv_percent,
        "Radio Impact %": radio_percent,
        "Newspaper Impact %": news_percent
    }


# App Title
st.title("📊 Sales Prediction App")

st.write("Enter advertising budgets to predict sales")

# Sliders for Inputs
tv = st.slider("TV Advertising Budget", 0.0, 300.0, 100.0)
radio = st.slider("Radio Advertising Budget", 0.0, 100.0, 20.0)
newspaper = st.slider("Newspaper Advertising Budget", 0.0, 100.0, 10.0)


# Prediction Button
if st.button("Predict Sales"):

    prediction = predict_sales(tv, radio, newspaper)
    impacts = calculate_impacts(tv, radio, newspaper)

    st.subheader("📈 Predicted Sales")
    st.success(f"${prediction:.2f}")

    st.subheader("💰 Total Advertising Budget")
    st.info(f"${tv + radio + newspaper:.2f}")

    st.subheader("📊 Impact Scores")

    st.write(f"TV Impact Score: {impacts['TV Impact Score']:.2f}")
    st.write(f"Radio Impact Score: {impacts['Radio Impact Score']:.2f}")
    st.write(f"Newspaper Impact Score: {impacts['Newspaper Impact Score']:.2f}")

    st.subheader("📉 Impact Percentages")

    st.write(f"TV Impact: {impacts['TV Impact %']:.2f}%")
    st.write(f"Radio Impact: {impacts['Radio Impact %']:.2f}%")
    st.write(f"Newspaper Impact: {impacts['Newspaper Impact %']:.2f}%")

    # Visualization
    chart_data = pd.DataFrame({
        "Marketing Channel": ["TV", "Radio", "Newspaper"],
        "Impact %": [
            impacts["TV Impact %"],
            impacts["Radio Impact %"],
            impacts["Newspaper Impact %"]
        ]
    })

    st.subheader("📊 Marketing Impact Chart")
    st.bar_chart(chart_data.set_index("Marketing Channel"))

