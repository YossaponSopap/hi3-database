import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import base64
import json
import os

df_battlesuits = pd.read_csv('data/battlesuits.csv')

# แปลงรูปเป็น base64
def img_to_base64(path):
    if os.path.exists(path):
        with open(path, 'rb') as f:
            return base64.b64encode(f.read()).decode()
    return None

# เตรียมข้อมูล battlesuit + รูป
suits = []
for _, row in df_battlesuits.iterrows():
    b64 = img_to_base64(row['Image'])
    if b64:
        suits.append({'name': row['Battlesuit'], 'img': b64})

st.title("🏆 Tier List")

# สร้าง HTML/JS
items_js = json.dumps(suits)

html = f"""
<style>
    body {{ background: transparent; color: white; font-family: sans-serif; }}
    .tier-row {{ display: flex; align-items: center; margin: 8px 0; min-height: 80px; }}
    .tier-label {{ width: 60px; text-align: center; font-weight: bold; font-size: 1.2rem; border-radius: 8px; padding: 8px; }}
    .tier-zone {{ display: flex; flex-wrap: wrap; gap: 8px; min-width: 200px; min-height: 140px;
                border: 2px dashed #444; border-radius: 8px; padding: 8px; flex: 1; }}
    .suit-card {{ display: flex; flex-direction: column; align-items: center; cursor: grab;
                background: #1e1e2e; border-radius: 8px; padding: 4px; width: 120px; }}
    .suit-card img {{ width: 120px; height: 120px; object-fit: cover; border-radius: 6px; }}
    .suit-card span {{ display: none; }}
        #unranked {{ display: flex; flex-wrap: wrap; gap: 8px; padding: 8px;
                border: 2px dashed #555; border-radius: 8px; min-height: 80px; }}

    #toast {{
        position: fixed;
        top: 30px;
        left: 50%;
        transform: translateX(-50%);
        background: #2ecc71;
        color: white;
        padding: 20px 48px;
        border-radius: 12px;
        font-size: 1.5rem;
        font-weight: bold;
        opacity: 0;
        transition: opacity 0.3s;
        z-index: 9999;
        box-shadow: 0 4px 20px rgba(0,0,0,0.4);
    }}
</style>

<div style="display:flex; justify-content:space-between; align-items:center; margin-right:20px;">
    <h3 style="margin:0; color:white;">Drag battlesuits to rank them</h3>
    <div style="display:flex; gap:8px;">
        <button onclick="saveTier()" style="padding:12px 32px; background:#2ecc71; 
            color:white; border:none; border-radius:8px; cursor:pointer; font-size:1.1rem; font-weight:bold;">
            Save
        </button>
        <button onclick="loadTier()" style="padding:12px 32px; background:#3498db; 
            color:white; border:none; border-radius:8px; cursor:pointer; font-size:1.1rem; font-weight:bold;">
            Load
        </button>
        <button onclick="resetAll()" style="padding:12px 32px; background:#e74c3c; 
            color:white; border:none; border-radius:8px; cursor:pointer; font-size:1.1rem; font-weight:bold;">
            Reset
        </button>
        <button onclick="exportImg()" style="padding:12px 32px; background:#9b59b6; 
            color:white; border:none; border-radius:8px; cursor:pointer; font-size:1.1rem; font-weight:bold;">
            Export
        </button>
    </div>
</div>

<div id="toast">บันทึกแล้ว!</div>

<div id="app">    
    <div class="tier-row"><div class="tier-label" style="background:#FF7F7F">SSS</div><div class="tier-zone" id="SSS"></div></div>
    <div class="tier-row"><div class="tier-label" style="background:#FFBF7F">SS</div><div class="tier-zone" id="SS"></div></div>
    <div class="tier-row"><div class="tier-label" style="background:#FFDF7F">S</div><div class="tier-zone" id="S"></div></div>
    <div class="tier-row"><div class="tier-label" style="background:#7FBF7F">A</div><div class="tier-zone" id="A"></div></div>
    <div class="tier-row"><div class="tier-label" style="background:#7F9FFF">B</div><div class="tier-zone" id="B"></div></div>
    <p style="margin-top:16px">Unranked</p>
    <div id="unranked"></div>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/sortablejs@1.15.0/Sortable.min.js"></script>
<script>
    const suits = {items_js};

    // สร้าง card แต่ละตัว
    const unranked = document.getElementById('unranked');
    suits.forEach(suit => {{
        const card = document.createElement('div');
        card.className = 'suit-card';
        card.setAttribute('data-name', suit.name);
        const img = document.createElement('img');
        img.src = 'data:image/png;base64,' + suit.img;
        img.title = suit.name;
        const span = document.createElement('span');
        span.textContent = suit.name;
        card.appendChild(img);
        card.appendChild(span);
        unranked.appendChild(card);
    }});

    // Drag & Drop
    const zones = document.querySelectorAll('.tier-zone, #unranked');
    zones.forEach(zone => {{
        new Sortable(zone, {{
            group: 'shared',
            animation: 150,
        }});
    }});

    function resetAll() {{
        const unranked = document.getElementById('unranked');
        const zones = document.querySelectorAll('.tier-zone');
        zones.forEach(zone => {{
            while (zone.firstChild) {{
                unranked.appendChild(zone.firstChild);
            }}
        }});
    }}

    function showToast(msg, color='#2ecc71') {{
        const toast = document.getElementById('toast');
        toast.textContent = msg;
        toast.style.background = color;
        toast.style.opacity = '1';
        setTimeout(() => {{ toast.style.opacity = '0'; }}, 2000);
    }}

    function saveTier() {{
        const data = {{}};
        document.querySelectorAll('.tier-zone').forEach(zone => {{
            data[zone.id] = Array.from(zone.querySelectorAll('.suit-card'))
                .map(card => card.getAttribute('data-name'));
        }});
        localStorage.setItem('hi3_tierlist', JSON.stringify(data));
        showToast('บันทึกแล้ว!');
    }}

    function loadTier() {{
        const saved = localStorage.getItem('hi3_tierlist');
        if (!saved) {{ showToast('ไม่มีข้อมูลที่บันทึกไว้', '#e74c3c'); return; }}
        
        const data = JSON.parse(saved);
        const allCards = {{}};
        document.querySelectorAll('.suit-card').forEach(card => {{
            allCards[card.getAttribute('data-name')] = card;
        }});
        
        // เคลียร์ทุก zone ก่อน
        document.querySelectorAll('.tier-zone, #unranked').forEach(zone => {{
            zone.innerHTML = '';
        }});
        
        // วางตาม tier ที่บันทึกไว้
        Object.entries(data).forEach(([tierId, names]) => {{
            const zone = document.getElementById(tierId);
            names.forEach(name => {{
                if (allCards[name]) zone.appendChild(allCards[name]);
            }});
        }});
        
        // ที่เหลือไปอยู่ Unranked
        const placed = Object.values(data).flat();
        const unranked = document.getElementById('unranked');
        Object.entries(allCards).forEach(([name, card]) => {{
            if (!placed.includes(name)) unranked.appendChild(card);
        }});

        showToast('โหลดแล้ว!', '#3498db');
    }}

    function exportImg() {{
        showToast('⏳ กำลัง Export...', '#9b59b6');
        html2canvas(document.getElementById('app'), {{
            backgroundColor: '#0e1117',
            useCORS: true,
            logging: true,
            scale: 1
        }}).then(canvas => {{
            const link = document.createElement('a');
            link.download = 'hi3_tierlist.png';
            link.href = canvas.toDataURL();
            link.click();
            showToast('Export แล้ว!', '#9b59b6');
        }}).catch(err => {{
            console.error(err);
            showToast('Export ไม่สำเร็จ', '#e74c3c');
        }});
    }}

</script>
"""

components.html(html, height=3000, scrolling=False)