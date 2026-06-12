import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.figure_factory as ff
import seaborn as sns

def process_s(df, dff, op_year):
    if op_year == "Overall":
        df = df[df["Season"] == "Summer"]
        df = df.merge(dff, on="NOC", how="left")
        df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
        df.drop_duplicates(subset=["region", "Year", "Event", "Medal"], inplace=True)
        df["Total"] = df["Gold"] + df["Silver"] + df["Bronze"]
        df = df.groupby("region")[["Gold", "Silver", "Bronze", "Total"]].sum().sort_values(by="Gold",ascending=False)
        return df
    else:
        df = df[df["Season"] == "Summer"]
        df = df[df["Year"] == op_year]
        df = df.merge(dff, on="NOC", how="left")
        df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
        df.drop_duplicates(subset=["region", "Year", "Event", "Medal"], inplace=True)
        df["Total"] = df["Gold"] + df["Silver"] + df["Bronze"]
        df = df.groupby("region")[["Gold", "Silver", "Bronze", "Total"]].sum().sort_values(by="Gold",ascending=False)
        return df

def country_s(df, dff, country, op_year):
    if op_year == "Overall":
        df = df[df["Season"] == "Summer"]
        df = df.merge(dff, on="NOC", how="left")
        df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
        df.drop_duplicates(subset=["region", "Year", "Event", "Medal"], inplace=True)
        df = df[df["region"] == country]
        df["Total"] = df["Gold"] + df["Silver"] + df["Bronze"]
        df1 = df.groupby("Sport")[["Gold", "Silver", "Bronze", "Total"]].sum()
        df2 = df.pivot_table(index="Sport", columns="Year", values="Medal", aggfunc="count").fillna(0)
        return df1, df2
    else:
        df = df[df["Season"] == "Summer"]
        df = df[df["Year"] == op_year]
        df = df.merge(dff, on="NOC", how="left")
        df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
        df.drop_duplicates(subset=["region", "Year", "Event", "Medal"], inplace=True)
        df = df[df["region"] == country]
        df["Total"] = df["Gold"] + df["Silver"] + df["Bronze"]
        df1 = df.groupby("Sport")[["Gold", "Silver", "Bronze", "Total"]].sum()
        df2 = df.pivot_table(index="Sport", columns="Year", values="Medal", aggfunc="count").fillna(0)
        return df1, df2

def athlete_s(df, dff, opt, yearrr):
    df = df[df["Season"] == "Summer"]
    df = df.merge(dff, on="NOC", how="left")
    df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
    df = df.dropna(subset=["Medal"])
    
    if opt == "All":
        if yearrr == "Overall":
            df1 = df.groupby("Name")[["Gold", "Silver","Bronze"]].sum().sort_values(ascending=False, by="Gold")
            age_df = pd.concat([
                pd.DataFrame({"Age": df["Age"], "Category": "Overall"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Gold"]["Age"], "Category": "Gold"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Silver"]["Age"], "Category": "Silver"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Bronze"]["Age"], "Category": "Bronze"}),
            ])
            fig = px.histogram(age_df, x="Age", color="Category", barmode="overlay", histnorm="probability density")
            return df1, fig
        else:
            df = df[df["Year"] == yearrr]
            df1 = df.groupby("Name")[["Gold", "Silver","Bronze"]].sum().sort_values(ascending=False, by="Gold")
            age_df = pd.concat([
                pd.DataFrame({"Age": df["Age"], "Category": "Overall"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Gold"]["Age"], "Category": "Gold"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Silver"]["Age"], "Category": "Silver"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Bronze"]["Age"], "Category": "Bronze"}),
            ])
            fig = px.histogram(age_df, x="Age", color="Category", barmode="overlay", histnorm="probability density")
            return df1, fig
    else:
        df = df[df["region"] == opt]
        if yearrr == "Overall":
            df1 = df.groupby("Name")[["Gold", "Silver","Bronze"]].sum().sort_values(ascending=False, by="Gold")
            age_df = pd.concat([
                pd.DataFrame({"Age": df["Age"], "Category": "Overall"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Gold"]["Age"], "Category": "Gold"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Silver"]["Age"], "Category": "Silver"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Bronze"]["Age"], "Category": "Bronze"}),
            ])
            fig = px.histogram(age_df, x="Age", color="Category", barmode="overlay", histnorm="probability density")
            return df1, fig
        else:
            df = df[df["Year"] == yearrr]
            df1 = df.groupby("Name")[["Gold", "Silver","Bronze"]].sum().sort_values(ascending=False, by="Gold")
            age_df = pd.concat([
                pd.DataFrame({"Age": df["Age"], "Category": "Overall"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Gold"]["Age"], "Category": "Gold"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Silver"]["Age"], "Category": "Silver"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Bronze"]["Age"], "Category": "Bronze"}),
            ])
            fig = px.histogram(age_df, x="Age", color="Category", barmode="overlay", histnorm="probability density")
            return df1, fig


def process_w(df, dff, op_year):
    if op_year == "Overall":
        df = df[df["Season"] == "Winter"]
        df = df.merge(dff, on="NOC", how="left")
        df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
        df.drop_duplicates(subset=["region", "Year", "Event", "Medal"], inplace=True)
        df["Total"] = df["Gold"] + df["Silver"] + df["Bronze"]
        df = df.groupby("region")[["Gold", "Silver", "Bronze", "Total"]].sum().sort_values(by="Gold",ascending=False)
        return df
    else:
        df = df[df["Season"] == "Winter"]
        df = df[df["Year"] == op_year]
        df = df.merge(dff, on="NOC", how="left")
        df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
        df.drop_duplicates(subset=["region", "Year", "Event", "Medal"], inplace=True)
        df["Total"] = df["Gold"] + df["Silver"] + df["Bronze"]
        df = df.groupby("region")[["Gold", "Silver", "Bronze", "Total"]].sum().sort_values(by="Gold",ascending=False)
        return df

def country_w(df, dff, country, op_year):
    if op_year == "Overall":
        df = df[df["Season"] == "Winter"]
        df = df.merge(dff, on="NOC", how="left")
        df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
        df.drop_duplicates(subset=["region", "Year", "Event", "Medal"], inplace=True)
        df = df[df["region"] == country]
        df["Total"] = df["Gold"] + df["Silver"] + df["Bronze"]
        df1 = df.groupby("Sport")[["Gold", "Silver", "Bronze", "Total"]].sum()
        df2 = df.pivot_table(index="Sport", columns="Year", values="Medal", aggfunc="count").fillna(0)
        return df1, df2
    else:
        df = df[df["Season"] == "Winter"]
        df = df[df["Year"] == op_year]
        df = df.merge(dff, on="NOC", how="left")
        df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
        df.drop_duplicates(subset=["region", "Year", "Event", "Medal"], inplace=True)
        df = df[df["region"] == country]
        df["Total"] = df["Gold"] + df["Silver"] + df["Bronze"]
        df1 = df.groupby("Sport")[["Gold", "Silver", "Bronze", "Total"]].sum()
        df2 = df.pivot_table(index="Sport", columns="Year", values="Medal", aggfunc="count").fillna(0)
        return df1, df2

def athlete_w(df, dff, opt, yearrr):
    df = df[df["Season"] == "Winter"]
    df = df.merge(dff, on="NOC", how="left")
    df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
    df = df.dropna(subset=["Medal"])

    if opt == "All":
        if yearrr == "Overall":
            df1 = df.groupby("Name")[["Gold", "Silver","Bronze"]].sum().sort_values(ascending=False, by="Gold")
            age_df = pd.concat([
                pd.DataFrame({"Age": df["Age"], "Category": "Overall"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Gold"]["Age"], "Category": "Gold"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Silver"]["Age"], "Category": "Silver"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Bronze"]["Age"], "Category": "Bronze"}),
            ])
            fig = px.histogram(age_df, x="Age", color="Category", barmode="overlay", histnorm="probability density")
            return df1, fig
        else:
            df = df[df["Year"] == yearrr]
            df1 = df.groupby("Name")[["Gold", "Silver","Bronze"]].sum().sort_values(ascending=False, by="Gold")
            age_df = pd.concat([
                pd.DataFrame({"Age": df["Age"], "Category": "Overall"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Gold"]["Age"], "Category": "Gold"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Silver"]["Age"], "Category": "Silver"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Bronze"]["Age"], "Category": "Bronze"}),
            ])
            fig = px.histogram(age_df, x="Age", color="Category", barmode="overlay", histnorm="probability density")
            return df1, fig
    else:
        df = df[df["region"] == opt]
        if yearrr == "Overall":
            df1 = df.groupby("Name")[["Gold", "Silver","Bronze"]].sum().sort_values(ascending=False, by="Gold")
            age_df = pd.concat([
                pd.DataFrame({"Age": df["Age"], "Category": "Overall"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Gold"]["Age"], "Category": "Gold"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Silver"]["Age"], "Category": "Silver"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Bronze"]["Age"], "Category": "Bronze"}),
            ])
            fig = px.histogram(age_df, x="Age", color="Category", barmode="overlay", histnorm="probability density")
            return df1, fig
        else:
            df = df[df["Year"] == yearrr]
            df1 = df.groupby("Name")[["Gold", "Silver","Bronze"]].sum().sort_values(ascending=False, by="Gold")
            age_df = pd.concat([
                pd.DataFrame({"Age": df["Age"], "Category": "Overall"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Gold"]["Age"], "Category": "Gold"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Silver"]["Age"], "Category": "Silver"}),
                pd.DataFrame({"Age": df[df["Medal"] == "Bronze"]["Age"], "Category": "Bronze"}),
            ])
            fig = px.histogram(age_df, x="Age", color="Category", barmode="overlay", histnorm="probability density")
            return df1, fig


def overall_analysis_s(df, reg, op_years):
    df = df[df["Season"] == "Summer"]
    df = df.merge(reg, on="NOC", how="left")
    df = df.sort_values("Year")
    df["edition"] = df["Year"].rank(method="dense").astype(int)

    if op_years == "Overall":
        editions = df["edition"].nunique()
        athletes = df["Name"].nunique()
        cities = df["City"].nunique()
        country = df["region"].nunique()

        df["Cont"] = df.groupby("Year")["region"].transform("nunique")
        plot0 = df[["Year", "Cont"]].sort_values(by="Year").drop_duplicates(["Year", "Cont"])
        fig = px.line(plot0, x="Year", y="Cont")

        df["Athlete_count"] = df.groupby("Year")["Name"].transform("nunique")
        plot1 = df[["Year", "Athlete_count"]].sort_values(by="Year").drop_duplicates(["Year", "Athlete_count"])
        fig2 = px.line(plot1, x="Year", y="Athlete_count")

        df["Event_count"] = df.groupby("Year")["Event"].transform("nunique")
        plot2 = df[["Year", "Event_count"]].sort_values(by="Year").drop_duplicates(["Year", "Event_count"])
        fig3 = px.line(plot2, x="Year", y="Event_count")

        return editions, athletes, cities, country, fig, fig2, fig3
    else:
        df_year = df[df["Year"] == op_years]
        editions = df_year["edition"].iloc[0]
        athletes = df_year["Name"].nunique()
        cities = df_year["City"].iloc[0]
        country = df_year["region"].nunique()

        df_year = df_year.copy()
        df_year["num_of_athletes"] = df_year.groupby("Sport")["Name"].transform("nunique")
        plot2 = df_year[["Sport", "num_of_athletes"]].drop_duplicates().sort_values(by="num_of_athletes", ascending=False)
        fig3 = px.bar(plot2, x="Sport", y="num_of_athletes")

        return editions, athletes, cities, country, fig3, None, None


def overall_analysis_w(df, reg, op_years):
    df = df[df["Season"] == "Winter"]
    df = df.merge(reg, on="NOC", how="left")
    df = df.sort_values("Year")
    df["edition"] = df["Year"].rank(method="dense").astype(int)

    if op_years == "Overall":
        editions = df["edition"].nunique()
        athletes = df["Name"].nunique()
        cities = df["City"].nunique()
        country = df["region"].nunique()

        df["Cont"] = df.groupby("Year")["region"].transform("nunique")
        plot0 = df[["Year", "Cont"]].sort_values(by="Year").drop_duplicates(["Year", "Cont"])
        fig = px.line(plot0, x="Year", y="Cont")

        df["Athlete_count"] = df.groupby("Year")["Name"].transform("nunique")
        plot1 = df[["Year", "Athlete_count"]].sort_values(by="Year").drop_duplicates(["Year", "Athlete_count"])
        fig2 = px.line(plot1, x="Year", y="Athlete_count")

        df["Event_count"] = df.groupby("Year")["Event"].transform("nunique")
        plot2 = df[["Year", "Event_count"]].sort_values(by="Year").drop_duplicates(["Year", "Event_count"])
        fig3 = px.line(plot2, x="Year", y="Event_count")

        return editions, athletes, cities, country, fig, fig2, fig3
    else:
        df_year = df[df["Year"] == op_years]
        editions = df_year["edition"].iloc[0]
        athletes = df_year["Name"].nunique()
        cities = df_year["City"].iloc[0]
        country = df_year["region"].nunique()

        df_year = df_year.copy()
        df_year["num_of_athletes"] = df_year.groupby("Sport")["Name"].transform("nunique")
        plot2 = df_year[["Sport", "num_of_athletes"]].drop_duplicates().sort_values(by="num_of_athletes", ascending=False)
        fig3 = px.bar(plot2, x="Sport", y="num_of_athletes")

        return editions, athletes, cities, country, fig3, None, None
    
def athlete_hws(df, dff, optt, yearr):
    df = df[df["Season"] == "Summer"]
    df = df.merge(dff, on="NOC", how="left")
    df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
    df = df.dropna(subset=["Height", "Weight"])

    if optt == "All":
        if yearr == "Overall":
            fig = px.scatter(
                df, x="Weight", y="Height",
                color="Sex",
                hover_data=["Name", "Sport"]
            )
            return fig 
        else:
            df = df[df["Year"] == yearr]
            fig = px.scatter(
                df, x="Weight", y="Height",
                color="Sex",
                hover_data=["Name", "Sport"]
            )
            return fig
    else:
        df = df[df["Sport"] == optt]
        if yearr == "Overall":
            fig = px.scatter(
                df, x="Weight", y="Height",
                color="Sex",
                hover_data=["Name", "Sport"]
            )
            return fig
        else:
            df = df[df["Year"] == yearr]
            fig = px.scatter(
                df, x="Weight", y="Height",
                color="Sex",
                hover_data=["Name", "Sport"]
            )
            return fig

def athlete_hww(df, dff, optt, yearr):
    df = df[df["Season"] == "Winter"]
    df = df.merge(dff, on="NOC", how="left")
    df = pd.concat([df, pd.get_dummies(df["Medal"], dtype=int)], axis=1)
    df = df.dropna(subset=["Height", "Weight"])

    if optt == "All":
        if yearr == "Overall":
            fig = px.scatter(
                df, x="Weight", y="Height",
                color="Sex",
                hover_data=["Name", "Sport"]
            )
            return fig 
        else:
            df = df[df["Year"] == yearr]
            fig = px.scatter(
                df, x="Weight", y="Height",
                color="Sex",
                hover_data=["Name", "Sport"]
            )
            return fig
    else:
        df = df[df["Sport"] == optt]
        if yearr == "Overall":
            fig = px.scatter(
                df, x="Weight", y="Height",
                color="Sex",
                hover_data=["Name", "Sport"]
            )
            return fig
        else:
            df = df[df["Year"] == yearr]
            fig = px.scatter(
                df, x="Weight", y="Height",
                color="Sex",
                hover_data=["Name", "Sport"]
            )
            return fig