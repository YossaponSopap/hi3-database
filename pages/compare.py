import streamlit as st
import pandas as pd
import os
import plotly.graph_objects as go

df_battlesuits = pd.read_csv('data/battlesuits.csv')
df_stats = pd.read_csv('data/stats.csv')

st.title("📊 Compare Battlesuits")

battlesuits = list(df_battlesuits['Battlesuit'].unique())

col1, col2 = st.columns(2)

with col1:
    suit1 = st.selectbox('Battlesuit 1', battlesuits, key='suit1')
with col2:
    suit2 = st.selectbox('Battlesuit 2', battlesuits, index=1, key='suit2')

# แสดงรูป
img_col1, img_col2 = st.columns(2)

with img_col1:
    row1 = df_battlesuits[df_battlesuits['Battlesuit'] == suit1].iloc[0]
    if os.path.exists(row1['Image']):
        st.image(row1['Image'], width='stretch')
    st.markdown(f"### {suit1}")

with img_col2:
    row2 = df_battlesuits[df_battlesuits['Battlesuit'] == suit2].iloc[0]
    if os.path.exists(row2['Image']):
        st.image(row2['Image'], width='stretch')
    st.markdown(f"### {suit2}")

st.divider()

# เลือก Rank
available_ranks = ['SSS', 'SS', 'S', 'A', 'B']
selected_rank = st.selectbox('เลือก Rank', available_ranks)

def get_stats(name, rank):
    stats = df_stats[df_stats['Battlesuits'] == name]
    if stats.empty:
        return None
    ranked = stats[stats['Rank'] == rank]
    return ranked.iloc[0] if not ranked.empty else None

stats1 = get_stats(suit1, selected_rank)
stats2 = get_stats(suit2, selected_rank)

if stats1 is None or stats2 is None:
    st.write("⏳ Coming Soon")
else:
    stat_cols = ['HP', 'SP', 'ATK', 'DEF', 'CRT']
    icon_map = {'HP': '❤️ HP', 'SP': '💙 SP', 'ATK': '⚔️ ATK', 'DEF': '🛡️ DEF', 'CRT': '🎯 CRT'}

    val1 = [int(pd.to_numeric(stats1[c], errors='coerce')) for c in stat_cols]
    val2 = [int(pd.to_numeric(stats2[c], errors='coerce')) for c in stat_cols]

    # Highlight ค่าที่สูงกว่า
    def highlight(row):
        s1 = row[suit1]
        s2 = row[suit2]
        if s1 > s2:
            return ['background-color: #2ecc71; color: black', 'background-color: #e74c3c; color: white']
        elif s2 > s1:
            return ['background-color: #e74c3c; color: white', 'background-color: #2ecc71; color: black']
        else:
            return ['', '']

    st.subheader(f"📋 Stats Comparison ({selected_rank} Rank)")
    compare_df = pd.DataFrame({
        'Stat': [icon_map[c] for c in stat_cols],
        suit1: val1,
        suit2: val2,
    })
    st.dataframe(
        compare_df.style.apply(highlight, subset=[suit1, suit2], axis=1),
        hide_index=True,
        width='stretch'
    )

    st.divider()

    # Bar Chart
    st.subheader("📊 Bar Chart")
    fig = go.Figure()
    fig.add_trace(go.Bar(name=suit1, x=stat_cols, y=val1, marker_color='#4169E1'))
    fig.add_trace(go.Bar(name=suit2, x=stat_cols, y=val2, marker_color='#e74c3c'))
    fig.update_layout(
        barmode='group',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        legend=dict(font=dict(color='white'))
    )
    st.plotly_chart(fig, width='stretch')

    # Radar Chart
    st.subheader("🕸️ Radar Chart")

    fig_radar = go.Figure()

    fig_radar.add_trace(go.Scatterpolar(
        r=val1 + [val1[0]],
        theta=stat_cols + [stat_cols[0]],
        fill='toself',
        name=suit1,
        line_color='#4169E1',
        fillcolor='rgba(65, 105, 225, 0.3)'
    ))

    fig_radar.add_trace(go.Scatterpolar(
        r=val2 + [val2[0]],
        theta=stat_cols + [stat_cols[0]],
        fill='toself',
        name=suit2,
        line_color='#e74c3c',
        fillcolor='rgba(231, 76, 60, 0.3)'
    ))

    fig_radar.update_layout(
        polar=dict(
            bgcolor='rgba(0,0,0,0)',
            radialaxis=dict(visible=True, color='white'),
            angularaxis=dict(color='white')
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        legend=dict(font=dict(color='white'))
    )

    st.plotly_chart(fig_radar, width='stretch')