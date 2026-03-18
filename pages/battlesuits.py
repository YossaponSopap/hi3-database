import streamlit as st
import pandas as pd
import os

def color_rank(val):
    colors = {
        'SSS': 'background-color: #FFD700; color: black',
        'SS': 'background-color: #C0C0C0; color: black',
        'S': 'background-color: #CD7F32; color: black',
        'A': 'background-color: #4169E1; color: white',
        'B': 'background-color: #2E8B57; color: white',
    }
    return colors.get(val, '')

# Header
st.markdown("""
    <div style='text-align: center; padding: 20px 0'>
        <h1 style='color: #FFD700; font-size: 2.5rem'>⚔️ Honkai Impact 3rd</h1>
        <p style='color: #aaa'>Battlesuit Database</p>
    </div>
""", unsafe_allow_html=True)

# CSS
st.markdown("""
<style>
div.stButton > button {
    width: 100%;
    background-color: #1e1e2e;
    color: white;
    border: 1px solid #444;
    border-radius: 8px;
    font-size: 0.75rem;
    padding: 6px;
}
div.stButton > button:hover {
    border-color: #FFD700;
    color: #FFD700;
}
</style>
""", unsafe_allow_html=True)

df_battlesuits = pd.read_csv('data/battlesuits.csv')
df_stats = pd.read_csv('data/stats.csv')

if 'selected_battlesuit' not in st.session_state:
    st.session_state.selected_battlesuit = None

# Sidebar filter
with st.sidebar:
    st.header("🔍 Filter")
    characters = ['All'] + list(df_battlesuits['Character'].unique())

    # Show display names without underscore
    display_names = ['All'] + [c.replace('_', ' ') for c in characters[1:]]
    selected_display = st.selectbox('Choose a character', display_names)

    # Convert back to underscore for filtering
    selected = selected_display.replace(' ', '_')
    search = st.text_input("🔎 Search Battlesuit")

# Filter by character
if selected == 'All':
    filtered = df_battlesuits
else:
    filtered = df_battlesuits[df_battlesuits['Character'] == selected]

filtered = filtered.sort_values('Character')

# Filter by search
if search:
    filtered = filtered[filtered['Battlesuit'].str.contains(search, case=False)]

# Group by character
for character, group in filtered.groupby('Character'):
    st.subheader(f"{character.replace('_', ' ')} ({len(group)})")

    # Display images
    image_cols = st.columns(4)
    for i, (_, row) in enumerate(group.iterrows()):
        with image_cols[i % 4]:
            if os.path.exists(row['Image']):
                st.image(row['Image'], width='stretch')
            else:
                st.write("🖼️ No Image")

            is_selected = st.session_state.selected_battlesuit == row['Battlesuit']
            label = f"✦ {row['Battlesuit']}" if is_selected else row['Battlesuit']
            if st.button(label, key=f"btn_{row['Battlesuit']}"):
                if is_selected:
                    st.session_state.selected_battlesuit = None
                else:
                    st.session_state.selected_battlesuit = row['Battlesuit']
                st.rerun()

    # Show stats below character row
    if st.session_state.selected_battlesuit in group['Battlesuit'].values:
        st.markdown(f"### {st.session_state.selected_battlesuit}")
        stats = df_stats[df_stats['Battlesuits'] == st.session_state.selected_battlesuit]

        stat_cols = ['Lvl', 'HP', 'SP', 'ATK', 'DEF', 'CRT']
        if stats.empty or stats[stat_cols].isna().all(axis=None):
            st.write("⏳ Coming Soon")
        else:
            # Convert to int
            stats = stats.copy()
            for col in stat_cols:
                stats[col] = pd.to_numeric(stats[col], errors='coerce').fillna(0).astype(int)

            icon_map = {
                'Rank': '🏆 Rank', 'Lvl': '⭐ Lvl', 'HP': '❤️ HP',
                'SP': '💙 SP', 'ATK': '⚔️ ATK', 'DEF': '🛡️ DEF', 'CRT': '🎯 CRT'
            }
            display = stats[['Rank', 'Lvl', 'HP', 'SP', 'ATK', 'DEF', 'CRT']].rename(columns=icon_map)
            st.dataframe(
                display.style.map(color_rank, subset=['🏆 Rank']),
                width='stretch',
                hide_index=True
            )

    # Divider between characters
    st.divider()