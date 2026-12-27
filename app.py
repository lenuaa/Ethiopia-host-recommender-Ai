import ast
from difflib import get_close_matches
import folium
from geopy.distance import geodesic
from geopy.geocoders import Nominatim
import pandas as pd
import streamlit as st
st.markdown("""

<style>
/* 1. Change Page Background */
.stApp {
    background: radial-gradient(circle at top right, #064e3b 0%, #0f172a 45%, #020617 100%);
    background-attachment: fixed;
}

/* Make Streamlit's top bar transparent so the background goes all the way up */
header[data-testid="stHeader"] {
    background: transparent;
}

/* 2. New Glass-Style Centered Header */
.hero-box {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    padding: 32px 28px;
    border-radius: 20px;
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-top: 4px solid #10b981;
    text-align: center;
    margin-bottom: 26px;
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.45);
}
.hero-badge {
    display: inline-block;
    background: rgba(16, 185, 129, 0.2);
    color: #34d399;
    border: 1px solid rgba(16, 185, 129, 0.4);
    padding: 4px 14px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 10px;
}
.hero-title {
    font-size: 2.3rem;
    font-weight: 800;
    background: linear-gradient(90deg, #ffffff, #38bdf8, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 8px 0;
}
.hero-sub {
    font-size: 1.02rem;
    color: #cbd5e1;
    margin: 0 auto;
    max-width: 680px;
}

/* Keep your buttons, host cards, and map frame styled */
.stButton > button {
    background: linear-gradient(90deg, #0284c7, #10b981);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.55rem 1.2rem;
    font-weight: 600;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(16, 185, 129, 0.35);
    color: white;
}
.host-card {
    background: rgba(30, 41, 59, 0.85);
    border: 1px solid #334155;
    border-left: 5px solid #10b981;
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 12px;
    transition: transform 0.15s ease, border-color 0.15s ease;
}
.host-card:hover {
    transform: translateX(4px);
    border-color: #38bdf8;
}
.host-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 6px;
}
.host-name {
    font-size: 1.05rem;
    font-weight: 700;
    color: #f8fafc;
}
.dist-badge {
    background: rgba(16, 185, 129, 0.18);
    color: #34d399;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    white-space: nowrap;
}
.host-loc {
    font-size: 0.88rem;
    color: #94a3b8;
    margin-bottom: 8px;
}
.skill-pill {
    display: inline-block;
    background: rgba(56, 189, 248, 0.15);
    color: #7dd3fc;
    border: 1px solid rgba(56, 189, 248, 0.3);
    padding: 2px 9px;
    border-radius: 6px;
    font-size: 0.78rem;
    margin-right: 6px;
    margin-top: 4px;
}
iframe {
    border-radius: 14px !important;
    border: 2px solid #334155 !important;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4) !important;
}
</style>
""", unsafe_allow_html=True)
from streamlit_folium import st_folium

st.set_page_config(page_title="Ethiopia Student Host AI Agent", page_icon="🇪🇹", layout="wide")

st.markdown("""
<style>
.hero-box {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 50%, #065f46 100%);
    padding: 24px 28px;
    border-radius: 16px;
    border: 1px solid rgba(255, 255, 255, 0.12);
    margin-bottom: 22px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
}
.hero-title {
    font-size: 2rem;
    font-weight: 800;
    color: #ffffff;
    margin: 0 0 6px 0;
}
.hero-sub {
    font-size: 1rem;
    color: #cbd5e1;
    margin: 0;
}
.stButton > button {
    background: linear-gradient(90deg, #0284c7, #10b981);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.55rem 1.2rem;
    font-weight: 600;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(16, 185, 129, 0.35);
    color: white;
}
.host-card {
    background: #1e293b;
    border: 1px solid #334155;
    border-left: 5px solid #10b981;
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 12px;
    transition: transform 0.15s ease, border-color 0.15s ease;
}
.host-card:hover {
    transform: translateX(4px);
    border-color: #38bdf8;
}
.host-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 6px;
}
.host-name {
    font-size: 1.05rem;
    font-weight: 700;
    color: #f8fafc;
}
.dist-badge {
    background: rgba(16, 185, 129, 0.18);
    color: #34d399;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    white-space: nowrap;
}
.host-loc {
    font-size: 0.88rem;
    color: #94a3b8;
    margin-bottom: 8px;
}
.skill-pill {
    display: inline-block;
    background: rgba(56, 189, 248, 0.15);
    color: #7dd3fc;
    border: 1px solid rgba(56, 189, 248, 0.3);
    padding: 2px 9px;
    border-radius: 6px;
    font-size: 0.78rem;
    margin-right: 6px;
    margin-top: 4px;
}
iframe {
    border-radius: 14px !important;
    border: 2px solid #334155 !important;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4) !important;
}
</style>
""", unsafe_allow_html=True)

STANDARD_SKILLS = ["cybersecurity", "data science", "development", "networking"]

CITY_FALLBACK = {
    "addis ababa": (9.0054, 38.7636), "adama": (8.5400, 39.2700), "hawassa": (7.0504, 38.4955),
    "bahir dar": (11.5742, 37.3614), "mekelle": (13.4967, 39.4753), "dire dawa": (9.6009, 41.8501),
    "haramaya": (9.4200, 42.0350), "jimma": (7.6734, 36.8344), "gondar": (12.6030, 37.4521),
    "dessie": (11.1333, 39.6333), "kombolcha": (11.0815, 39.7434), "debre berhan": (9.6795, 39.5326),
    "jigjiga": (9.3500, 42.8000), "arba minch": (6.0333, 37.5500), "wolaita sodo": (6.8600, 37.7600),
    "dilla": (6.4100, 38.3100), "ambo": (8.9833, 37.8500), "nekemte": (9.0833, 36.5500),
    "wolkite": (8.2833, 37.7833), "axum": (14.1211, 38.7234), "adigrat": (14.2770, 39.4620),
    "semera": (11.7956, 41.0086), "gambella": (8.2500, 34.5833), "assosa": (10.0667, 34.5333),
    "debre markos": (10.3500, 37.7333), "debre tabor": (11.8500, 38.0167), "woldia": (11.8333, 39.6000),
    "injibara": (10.9500, 36.9333), "asella": (7.9500, 39.1333), "bule hora": (5.6333, 38.2333),
    "bale robe": (7.1167, 40.0000), "mettu": (8.3000, 35.5833), "mizan teferi": (6.9833, 35.5833),
    "bonga": (7.2667, 36.2333), "hosaena": (7.5500, 37.8500), "werabe": (7.8500, 38.1833),
    "chiro": (9.0700, 40.8667), "kebri dehar": (6.7333, 44.2667), "jinka": (5.7833, 36.5667),
    "maichew": (12.7833, 39.5333), "fiche": (9.8000, 38.7333), "debark": (13.1500, 37.8980),
    "dambi dollo": (8.5333, 34.8000), "yabelo": (4.8833, 38.0833),
}

@st.cache_data
def load_hosts():
    df = pd.read_csv("ethiopia_hosts_dataset.csv")
    df["skills"] = df["skills"].apply(lambda x: ast.literal_eval(x) if isinstance(x, str) else x)
    return df

def normalize_skill(text):
    cleaned = text.strip().lower()
    for s in STANDARD_SKILLS:
        if cleaned in s or s in cleaned:
            return s
    matches = get_close_matches(cleaned, STANDARD_SKILLS, n=1, cutoff=0.45)
    return matches[0] if matches else cleaned

def geocode_place(place):
    place_lower = place.strip().lower()
    for city, coords in CITY_FALLBACK.items():
        if city in place_lower:
            return coords, city.title()
    try:
        geolocator = Nominatim(user_agent="ethiopia_host_vscode")
        loc = geolocator.geocode(f"{place}, Ethiopia", timeout=10)
        if loc:
            return (loc.latitude, loc.longitude), loc.address
    except Exception:
        pass
    return None, None

hosts_df = load_hosts()

if "user_coords" not in st.session_state:
    st.session_state.user_coords = None
if "last_map_click" not in st.session_state:
    st.session_state.last_map_click = None

st.markdown("""
<div class="hero-box">
<div class="hero-title">🎓 Ethiopia Computing Host Organization Agent</div>
<p class="hero-sub">Enter your computing skills and click on the map (or type your Ethiopian city) to find the closest host organizations.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1.4])

with col1:
    st.subheader("1️⃣ Student Information")
    raw_skills = st.text_input(
        "What is your computing skill? (separate multiple with commas)",
        placeholder="e.g., cybersecurity, data science, development, networking"
    )

    place_input = st.text_input(
        "Or type your city / area in Ethiopia:",
        placeholder="e.g., Adama, Hawassa, Bole Addis Ababa"
    )
    if st.button("📍 Find My City / Area") and place_input:
        coords, label = geocode_place(place_input)
        if coords:
            st.session_state.user_coords = coords
            st.success(f"Location set to: {label}")
        else:
            st.error("City not found. Please click directly on the map!")

    if st.session_state.user_coords:
        st.info(f"📌 Current Pin: {st.session_state.user_coords[0]:.4f}, {st.session_state.user_coords[1]:.4f}")

    results = []
    if raw_skills.strip() and st.session_state.user_coords:
        student_skills = [normalize_skill(s) for s in raw_skills.split(",") if s.strip()]
        st.caption(f"🔎 Matched Skills: {', '.join(student_skills)}")

        for _, row in hosts_df.iterrows():
            matched_count = sum(1 for sk in student_skills if any(sk in org_sk for org_sk in row["skills"]))
            if matched_count > 0:
                dist_km = geodesic(st.session_state.user_coords, (row["lat"], row["lon"])).km
                results.append({
                    "name": row["name"],
                    "city": row.get("city", "Ethiopia"),
                    "area": row.get("area", ""),
                    "skills": ", ".join(row["skills"]),
                    "matched": matched_count,
                    "lat": row["lat"],
                    "lon": row["lon"],
                    "distance_km": round(dist_km, 2),
                })

        results = sorted(results, key=lambda x: (-x["matched"], x["distance_km"]))[:5]

        if results:
            st.subheader("🎯 Top 5 Recommended Hosts")
            for i, org in enumerate(results, 1):
                skills_html = "".join(
                    f'<span class="skill-pill">{s.strip()}</span>'
                    for s in org["skills"].split(",")
                )
                st.markdown(
                    f'<div class="host-card">'
                    f'<div class="host-header">'
                    f'<span class="host-name">{i}. {org["name"]}</span>'
                    f'<span class="dist-badge">{org["distance_km"]} km</span>'
                    f'</div>'
                    f'<div class="host-loc">📍 {org["city"]} — {org["area"]}</div>'
                    f'<div>{skills_html}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )
        else:
            st.warning("No matching host organizations found. Try: cybersecurity, data science, development, or networking.")

with col2:
    st.subheader("2️⃣ Click Map to Pick Location (or View Results)")
    center = st.session_state.user_coords if st.session_state.user_coords else [9.1450, 40.4897]
    zoom = 12 if st.session_state.user_coords else 6

    m = folium.Map(
        location=center,
        zoom_start=zoom,
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
        attr="Tiles &copy; Esri"
    )

    if st.session_state.user_coords:
        folium.Marker(
            st.session_state.user_coords,
            popup="You are here",
            icon=folium.Icon(color="blue", icon="user")
        ).add_to(m)

    for org in results:
        folium.Marker(
            [org["lat"], org["lon"]],
            popup=f"<b>{org['name']}</b><br>{org['city']} ({org['distance_km']} km)",
            icon=folium.Icon(color="green", icon="briefcase")
        ).add_to(m)

    if results and st.session_state.user_coords:
        points = [list(st.session_state.user_coords)] + [[org["lat"], org["lon"]] for org in results]
        m.fit_bounds(points, padding=(30, 30))

    map_data = st_folium(m, width=750, height=520, key="ethiopia_map")

    if map_data and map_data.get("last_clicked"):
        clicked = (map_data["last_clicked"]["lat"], map_data["last_clicked"]["lng"])
        if clicked != st.session_state.last_map_click:
            st.session_state.last_map_click = clicked
            st.session_state.user_coords = clicked
            st.rerun()