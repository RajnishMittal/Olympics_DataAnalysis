import streamlit as st
import processor
import importlib
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

importlib.reload(processor)

df = pd.read_csv("athlete_events.csv")
reg = pd.read_csv("noc_regions.csv")
count_ = reg["region"]
years_s = df[df["Season"] == "Summer"]["Year"].sort_values().unique()
years_w = df[df["Season"] == "Winter"]["Year"].sort_values().unique()
list_sports_s = df[df["Season"] == "Summer"]["Sport"].unique()
list_sports_w = df[df["Season"] == "Winter"]["Sport"].unique()

season = st.sidebar.radio(
    "Select Olympics",
    ("SUMMER", "WINTER")
)

title_placeholder = st.empty()

if season == "SUMMER":
    option1 = st.sidebar.selectbox(
        "Choose Analysis",
        (
            "Medal Tally",
            "Country-wise Analysis",
            "Athlete-wise Analysis",
            "Overall Analysis"
        )
    )
    op_year = st.sidebar.selectbox(
        "Choose Year",
        ["Overall"] + list(years_s)
    )
    if option1 == "Medal Tally":
        if op_year == "Overall":
            title_placeholder.header("Overall Medal Tally")
        else:
            title_placeholder.header("Medal Tally Of " + str(op_year) + " " + season + " Olympics")
        dff = processor.process_s(df, reg, op_year)
        st.dataframe(dff)
    elif option1 == "Country-wise Analysis":
        opt = st.selectbox("CHOOSE COUNTRY", (count_))
        dff, dfff = processor.country_s(df, reg, opt, op_year)
        if op_year == "Overall":
            title_placeholder.header("Overall Medal Tally Of " + opt)
        else:
            title_placeholder.header("Medal Tally Of " + opt + " at " + str(op_year) + " " + season + " Olympics")
        st.write(
            "🥇", dff["Gold"].sum(),
            "🥈", dff["Silver"].sum(),
            "🥉", dff["Bronze"].sum()
        )
        st.dataframe(dff)
        fig, ax = plt.subplots(figsize=(40, 40))
        sns.heatmap(dfff, ax=ax)
        st.pyplot(fig)
    elif option1 == "Athlete-wise Analysis":
        st.header("Top performing Athletes")
        opt = st.selectbox("CHOOSE COUNTRY", ["All"] + list(count_))
        optt = st.selectbox("CHOOSE SPORT", ["All"] + list(list_sports_s))
        dff, pic = processor.athlete_s(df, reg, opt, op_year)
        st.dataframe(dff)
        st.header("Age Factor in sports")
        st.plotly_chart(pic)

        st.header("Height vs Weight")
        pic_hw = processor.athlete_hws(df, reg, optt, op_year)
        st.plotly_chart(pic_hw)
    elif option1 == "Overall Analysis":
        result = processor.overall_analysis_s(df, reg, op_year)
        editions, athletes, cities, country, pic, pic2, pic3 = result
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Editions" if op_year == "Overall" else "Edition", editions)
        with col2:
            st.metric("Athletes", athletes)
        col3, col4 = st.columns(2)
        with col3:
            st.metric("Cities" if op_year == "Overall" else "City", cities)
        with col4:
            st.metric("Countries", country)

        if op_year == "Overall":
            st.write("Countries Participation over the years")
            st.plotly_chart(pic)
            st.write("Athlete Participation over the years")
            st.plotly_chart(pic2)
            st.write("Events over the years")
            st.plotly_chart(pic3)
        else:
            st.write("Number of Athletes per Sport")
            st.plotly_chart(pic)
 
else:
    option2 = st.sidebar.selectbox(
        "Choose Analysis",
        (
            "Medal Tally",
            "Country-wise Analysis",
            "Athlete-wise Analysis",
            "Overall Analysis"
        )
    )
    op_year2 = st.sidebar.selectbox(
        "Choose Year",
        ["Overall"] + list(years_w)
    )
    if option2 == "Medal Tally":
        if op_year2 == "Overall":
            title_placeholder.header("Overall Medal Tally")
        else:
            title_placeholder.header("Medal Tally Of " + str(op_year2) + " " + season + " Olympics")
        dff = processor.process_w(df, reg, op_year2)
        st.dataframe(dff)
    elif option2 == "Country-wise Analysis":
        opt = st.selectbox("CHOOSE COUNTRY", (count_))
        dff, dfff = processor.country_w(df, reg, opt, op_year2)
        if op_year2 == "Overall":
            title_placeholder.header("Overall Medal Tally Of " + opt)
        else:
            title_placeholder.header("Medal Tally Of " + opt + " at " + str(op_year2) + " " + season + " Olympics")
        st.write(
            "🥇", dff["Gold"].sum(),
            "🥈", dff["Silver"].sum(),
            "🥉", dff["Bronze"].sum()
        )
        st.dataframe(dff)
        fig, ax = plt.subplots(figsize=(40, 40))
        sns.heatmap(dfff, ax=ax)
        st.pyplot(fig)
    elif option2 == "Athlete-wise Analysis":
        st.header("Top performing Athletes")
        opt = st.selectbox("CHOOSE COUNTRY", ["All"] + list(count_))
        optt = st.selectbox("CHOOSE SPORT", ["All"] + list(list_sports_w))
        dff, pic = processor.athlete_w(df, reg, opt, op_year2)
        st.dataframe(dff)

        st.header("Age Factor in sports")
        st.plotly_chart(pic)

        st.header("Height vs Weight")
        pic_hw = processor.athlete_hww(df, reg, optt, op_year2)
        st.plotly_chart(pic_hw)
    elif option2 == "Overall Analysis":
        result = processor.overall_analysis_w(df, reg, op_year2)
        editions, athletes, cities, country, pic, pic2, pic3 = result
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Editions" if op_year2 == "Overall" else "Edition", editions)
        with col2:
            st.metric("Athletes", athletes)
        col3, col4 = st.columns(2)
        with col3:
            st.metric("Cities" if op_year2 == "Overall" else "City", cities)
        with col4:
            st.metric("Countries", country)

        if op_year2 == "Overall":
            st.write("Countries Participation over the years")
            st.plotly_chart(pic)
            st.write("Athlete Participation over the years")
            st.plotly_chart(pic2)
            st.write("Events over the years")
            st.plotly_chart(pic3)
        else:
            st.write("Number of Athletes per Sport")
            st.plotly_chart(pic)

        
