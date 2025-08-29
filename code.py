import streamlit as st
import pandas as pd
import os

# ==============================
# Streamlit Page Configuration
# ==============================
st.set_page_config(page_title="🎓 College Allocation Result", layout="centered")
st.title("🎓 Student College Allocation Result Checker")

# ==============================
# Load Final Allocation CSV Safely
# ==============================
@st.cache_data
def load_final_allocation():
    file_path = "final_allocation.csv"
    if not os.path.exists(file_path):
        st.error(f"❌ CSV file not found at: {file_path}")
        return pd.DataFrame()
    try:
        df = pd.read_csv(file_path, dtype=str)
        return df.fillna("N/A")
    except Exception as e:
        st.error(f"⚠️ Error loading CSV: {e}")
        return pd.DataFrame()

# Load data
df = load_final_allocation()

# ==============================
# If No Data Available
# ==============================
if df.empty:
    st.warning("⚠️ No data available. Please ensure 'final_allocation.csv' exists.")
else:
    st.subheader("🔍 Search Your College Allocation Result")

    # Input for Unique ID
    student_id = st.text_input("Enter your Unique ID (Roll Number):")

    if student_id:
        # Check if UniqueID column exists
        if "UniqueID" not in df.columns:
            st.error("❌ 'UniqueID' column missing in CSV.")
        else:
            # Find matching record
            result = df[df["UniqueID"].astype(str) == student_id]

            if not result.empty:
                st.success("✅ Allocation Result Found!")
                student = result.iloc[0]

                # ==============================
                # Display Student Allocation Details
                # ==============================
                st.write("### 🎯 Allocation Details")
                st.metric("Unique ID", student["UniqueID"])
                st.metric("Name", student["Name"])
                st.metric("Rank", student["Rank"])
                st.metric("Caste", student["Caste"])
                st.metric("Gender", student["Gender"])
                st.metric("College ID", student["CollegeID"])
                st.metric("Institution", student["Institution"])
                st.metric("Preference No.", student["PrefNumber"])

                # Display full row in table format too
                st.write("### 📄 Full Record")
                st.dataframe(result)

            else:
                st.error("❌ No record found for this Unique ID")

