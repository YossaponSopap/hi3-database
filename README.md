# ⚔️ HI3 Database

> A fan-made interactive database for Honkai Impact 3rd built with Python & Streamlit

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.55-red)
![Plotly](https://img.shields.io/badge/Plotly-6.6-green)

---

## 📌 Overview | ภาพรวม

**EN:** A full end-to-end data project that scrapes, processes, and visualizes Honkai Impact 3rd game data through an interactive web application.

**TH:** โปรเจกต์ที่ครอบคลุมตั้งแต่การดึงข้อมูล ประมวลผล ไปจนถึงแสดงผลผ่านเว็บแอปแบบ Interactive

---

## 🔧 What I built | สิ่งที่ทำ

**Web Scraping**
- ดึงข้อมูลจาก Honkai Impact 3rd Wiki อัตโนมัติด้วย BeautifulSoup + CloudScraper
- ดาวน์โหลดรูปภาพทั้งหมดอัตโนมัติ

**Data Pipeline**
- แปลงข้อมูลดิบเป็น structured CSV (battlesuits, stats, events)
- Data cleaning เช่น จัดการ NaN, แปลง data type, clean filename

**Data Visualization**
- Interactive Bar Chart และ Radar Chart ด้วย Plotly
- Stats comparison table พร้อม highlight ค่าที่สูงกว่า

**Frontend / UI**
- Interactive Web App ด้วย Streamlit
- Drag & Drop Tier List ด้วย HTML/JS (SortableJS)
- Export Tier List เป็นรูปภาพด้วย html2canvas
- Save/Load ด้วย localStorage

## ✨ Features | ฟีเจอร์

| Feature | Description |
|---------|-------------|
| 📋 Battlesuits | Browse all battlesuits with images and stats |
| 📅 Events | View ongoing, future, and permanent events |
| 📊 Compare | Compare 2 battlesuits side by side with charts |
| 🏆 Tier List | Drag & drop tier list with save/load/export |

---

## 🛠️ Tech Stack

- **Python** — core language
- **Streamlit** — web framework
- **Pandas** — data manipulation
- **Plotly** — interactive charts
- **BeautifulSoup4** — web scraping
- **CloudScraper** — bypass Cloudflare protection
- **SortableJS** — drag & drop (HTML/JS)
- **html2canvas** — export tier list as image

---

## 🚀 Installation | วิธีติดตั้ง
```bash
# Clone the repository
git clone https://github.com/username/hi3-scraper.git
cd hi3-scraper

# Install dependencies
pip install -r requirements.txt
```

---

## 📖 Usage | วิธีใช้งาน

**Step 1:** Run the scraper to fetch data and images
```bash
# Open and run scraper.ipynb in Jupyter Notebook
```

**Step 2:** Run the Streamlit app
```bash
streamlit run app.py
```

---

## 📸 Screenshots | ตัวอย่างหน้าจอ

| Battlesuits | Compare | Tier List | Events |
|-------------|---------|-----------|--------|
| ![Battlesuits](screenshots/battlesuits.png) | ![Compare](screenshots/compare.png) | ![Tier List](screenshots/tier_list.png) | ![Tier List](screenshots/events.png) |

---

## 🔮 Future Improvements | การต่อยอด

- **Real Database** — เปลี่ยนจาก CSV เป็น SQLite หรือ PostgreSQL
- **Auto Update** — ตั้ง schedule ให้ scraper รันอัตโนมัติเมื่อมีอัปเดตเกม
- **Deploy** — นำขึ้น Streamlit Cloud หรือ AWS ให้คนอื่นใช้ได้
- **REST API** — สร้าง API ด้วย FastAPI ให้ developer อื่นดึงข้อมูลไปใช้ได้
- **Mobile App** — นำข้อมูลไปสร้าง Mobile App ได้
- **ML/AI** — ใช้ข้อมูล stats มาทำ recommendation ว่าควร build battlesuit ตัวไหน

---

## ⚠️ Disclaimer

This is a fan-made project and is not affiliated with miHoYo / HoYoverse.
All game data and images belong to their respective owners.

## 👤 Author

Made with ❤️ by [Yossapon Sopap](https://github.com/YossaponSopap)