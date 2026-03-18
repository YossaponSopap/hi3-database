import streamlit as st

st.markdown("""
<style>
[data-testid="stSidebarNav"] span {
    font-size: 1.5rem !important;
}
[data-testid="stSidebarNav"] a {
    padding: 20px !important;
    font-size: 1.5rem !important;
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="HI3 Database", page_icon="⚔️", layout="wide")

events_page = st.Page("pages/events.py", title="Events", icon="📅")
battlesuits_page = st.Page("pages/battlesuits.py", title="Battlesuits", icon="⚔️")
compare_page = st.Page("pages/compare.py", title="Compare", icon="📊")
tier_page = st.Page("pages/tier_list.py", title="Tier List", icon="🏆")


pg = st.navigation([battlesuits_page, events_page, compare_page, tier_page])
pg.run()