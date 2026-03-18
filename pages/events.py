import streamlit as st
import pandas as pd
import os

df_events = pd.read_csv('data/events.csv')

st.title("📅 Events")

categories = {
    'Ongoing Events': 'Ongoing Events',
    'Future Events': 'Future Events',
    'Permanent Events': 'Permanent Events',
}

badge_colors = {
    'Ongoing Events': '#2ecc71',
    'Future Events': '#3498db', 
    'Permanent Events': '#FFD700',
}

for cat_key, cat_label in categories.items():
    events = df_events[df_events['Category'] == cat_key]
    if events.empty:
        continue

    color = badge_colors.get(cat_key, '#888')
    st.markdown(f"""
        <div style='display:flex; align-items:center; gap:12px; margin-bottom:12px;'>
            <span style='background:{color}; color:black; padding:4px 16px; 
                border-radius:20px; font-weight:bold; font-size:1.5rem;'>
                {cat_label}
            </span>
            <span style='color:#aaa;'>({len(events)} events)</span>
        </div>
    """, unsafe_allow_html=True)
    
    cols = st.columns(3)
    for i, (_, row) in enumerate(events.iterrows()):
        with cols[i % 3]:
            if os.path.exists(row['Image']):
                st.image(row['Image'], width='stretch')
            else:
                st.write("🖼️ No Image")
            st.markdown(f"**{row['Name']}**")  # ใหญ่ขึ้น

    st.divider()