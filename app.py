import streamlit as st
import pandas as pd

# Load CSV
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("calculator.csv")
        df.columns = df.columns.str.strip()
        df = df.dropna(subset=["Room Number"])
        return df
    except FileNotFoundError:
        st.error("⚠️ File 'calculator.csv' not found. Please upload it to the repo.")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"⚠️ Error loading file: {e}")
        return pd.DataFrame()

df = load_data()

st.title("Room → Total Unit Calculator")

if not df.empty:
    st.write("### Data Preview")
    st.dataframe(df[["Room Number", "Total Unit Number"]])

    num_rooms = st.number_input(
        "Enter number of rooms", 
        min_value=1, 
        max_value=len(df), 
        step=1
    )

    total_units = df["Total Unit Number"].head(num_rooms).sum()
    st.metric("Total Units for Selected Rooms", total_units)
else:
    st.warning("Upload a valid `calculator.csv` with Room Number and Total Unit Number columns.")
