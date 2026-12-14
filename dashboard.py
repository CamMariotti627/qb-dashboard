# Quarterback Performance Dashboard

import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(page_title="QB Dashboard", layout="wide")
st.title("Quarterback Performance Dashboard")
st.caption("Fictional classroom dataset · 10 quarterbacks")

# --- Load + prepare ---
df = pd.read_csv(Path(__file__).with_name("players.csv"))
df["YardsPerGame"] = df["PassYards"] / df["Games"]

# --- Filters (sidebar) ---
st.sidebar.header("Filters")
teams = sorted(df["Team"].unique())
selected_teams = st.sidebar.multiselect("Teams", teams, default=teams)
min_games = st.sidebar.slider("Minimum games played", 
                            int(df["Games"].min()),
                            int(df["Games"].max()),
                            int(df["Games"].min()))

filtered = df[df["Team"].isin(selected_teams) & (df["Games"] >= min_games)]
if filtered.empty:
    st.warning("No players match these filters")
    st.stop()

# --- KPIs (4 cards) ---
total_td = int(filtered["TD"].sum())
total_int = int(filtered["INT"].sum())
c1, c2, c3, c4 = st.columns(4)
c1.metric("Quarterbacks", len(filtered))
c2.metric("Passing yards", f'{filtered["PassYards"].sum():,}')
c3.metric("Touchdowns", total_td)
c4.metric("TD : INT ratio", f"{total_td / total_int:.2f}" if total_int else "N/A")

# --- Charts (2 types) ---
left, right = st.columns(2)
with left:
    st.subheader("Passing yards by player")
    st.bar_chart(filtered.set_index("Player")["PassYards"])
with right:
    st.subheader("Touchdowns vs. interceptions")
    st.scatter_chart(filtered, x="INT", y="TD")

# --- Data table ---
st.subheader("Player leaderboard")
st.dataframe(filtered.sort_values("PassYards", ascending=False), hide_index=True)


"""
This module was really interesting, I had previously read and been told that Python was really useful for data analytics and visualization but never understood why until this assignment.  Seeing all of the data visualized after running the program was incredible, and the whole program was so streamlined I am very excited to apply these lessons to other aspects of my education & professional capabilities.  I enjoyed seeing how Pandas handled the math, and the way streamlit works to rerun the program after filters/changes are applied was interesting too.  I remember thinking in an earlier class while using JavaScript that something like this would be incredibly useful because of how it reads top to bottom once, and information needs to be in the appropriate place from the start.
The way Pandas works to handle math was quite interesting as well, how it loads the CSV into a table then calculates it all at once instead of running through a loop like I'm used to seeing is so useful, especially with its flexible functionality around the total number of lines.
The KPIs picked were quarterback count, total passing yards, touchdowns, and the TD:INT ratio because they measure efficiency not just volume.  Although I'm not a big sports person, the way data was sorted really made finding insights easy even in a topic that I don't normally look at, like the relationships between the TD and INT ratio and their placements on the scatter chart to pinpoint their effectiveness with ease.  It seems clear that dashboards like this would be incredibly useful for any organization that manages or navigates large amounts of complex data, making them far easier to navigate, and manipulate to find important insights. 
The biggest challenges I face while finishing this program were remembering to initialize .venv, and remembering capitalization syntax for Python's True/False functions that aren't necessary in the other languages I've learned so far. 
"""