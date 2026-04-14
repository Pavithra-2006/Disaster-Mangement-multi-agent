import streamlit as st
import json
import subprocess
import time

st.set_page_config(page_title="Disaster Response System", layout="wide")

st.title("🌍 Multi-Agent Disaster Response System")

# ---------------------------
# RUN AI BUTTON
# ---------------------------

if st.button("🚀 Run Disaster AI"):
    st.write("Running AI agents...")

    # Run main.py
    subprocess.run(["python", "main.py"])

    st.success("AI Execution Completed!")

# ---------------------------
# LOAD LOCATIONS
# ---------------------------

st.subheader("📍 Disaster Locations Map")

try:
    with open("locations.json", "r") as f:
        locations = json.load(f)

    if locations:
        map_data = [{"lat": loc["lat"], "lon": loc["lng"]} for loc in locations]
        st.map(map_data)

        # Show details
        st.subheader("📋 Location Details")
        for loc in locations:
            st.write(f"📍 {loc['name']} (Lat: {loc['lat']}, Lng: {loc['lng']})")

    else:
        st.warning("No locations available. Run AI first.")

except FileNotFoundError:
    st.error("locations.json not found. Run AI first.")

# ---------------------------
# AUTO REFRESH
# ---------------------------

time.sleep(2)
st.rerun()