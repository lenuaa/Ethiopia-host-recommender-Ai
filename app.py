import ast
from difflib import get_close_matches
import folium
from geopy.distance import geodesic
from geopy.geocoders import Nominatim
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium
from streamlit_js_eval import get_geolocation

st.set_page_config(page_title="Ethiopia Student Host AI Agent", page_icon="🇪🇹", layout="wide")

st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top right, #064e3b 0%, #0f172a 45%, #020617 100%);
    background-attachment: fixed;
}
header[data-testid="stHeader"] {
    background: transparent;
}
.hero-box {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    padding: 28px 28px;
    border-radius: 20px;
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-top: 4px solid #10b981;
    text-align: center;
    margin-bottom: 24px;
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
    font-size: 2.2rem;
    font-weight: 800;
    background: linear-gradient(90deg, #ffffff, #38bdf8, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 8px 0;
}
.hero-sub {
    font-size: 1rem;
    color: #cbd5e1;
    margin: 0 auto;
    max-width: 680px;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(15, 23, 42, 0.65) !important;
    border: 1px solid rgba(56, 189, 248, 0.25) !important;
    border-radius: 18px !important;
    padding: 18px 20px !important;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.35) !important;
    backdrop-filter: blur(10px);
}
.panel-header {
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 1.25rem;
    font-weight: 700;
    color: #f8fafc;
    padding-bottom: 10px;
    margin-bottom: 14px;
    border-bottom: 2px solid rgba(16, 185, 129, 0.35);
}
.step-num {
    background: linear-gradient(135deg, #0284c7, #10b981);
    color: #ffffff;
    font-size: 0.85rem;
    font-weight: 800;
    padding: 3px 10px;
    border-radius: 8px;
}
.stTextInput label p {
    color: #cbd5e1 !important;
    font-size: 0.92rem !important;
    font-weight: 600 !important;
}
.stTextInput div[data-baseweb="input"] {
    background-color: rgba(30, 41, 59, 0.9) !important;
    border: 1.5px solid #334155 !important;
    border-radius: 12px !important;
    padding: 4px 8px !important;
}
.stTextInput div[data-baseweb="input"]:focus-within {
    border-color: #38bdf8 !important;
    box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.2) !important;
}
.stTextInput input {
    color: #ffffff !important;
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
.pin-card {
    background: rgba(16, 185, 129, 0.12);
    border: 1px solid rgba(16, 185, 129, 0.35);
    border-left: 4px solid #10b981;
    border-radius: 10px;
    padding: 10px 14px;
    margin-top: 10px;
    color: #a7f3d0;
    font-size: 0.9rem;
    font-weight: 600;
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
.gmap-link {
    display: inline-block;
    margin-top: 10px;
    font-size: 0.82rem;
    font-weight: 600;
    color: #34d399 !important;
    text-decoration: none;
    background: rgba(16, 185, 129, 0.12);
    border: 1px solid rgba(16, 185, 129, 0.35);
    padding: 4px 10px;
    border-radius: 8px;
}
.gmap-link:hover {
    background: rgba(16, 185, 129, 0.25);
}
iframe[title="streamlit_folium.st_folium"] {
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
    "haramaya": (9.4200, 42.0350), "jimma": (7.6735, 36.8340), "gondar": (12.6030, 37.4521),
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

def reverse_geocode(coords):
    try:
        geolocator = Nominatim(user_agent="ethiopia_host_gps_reverse")
        loc = geolocator.reverse(coords, timeout=8, language="en")
        if loc:
            addr = loc.raw.get("address", {})
            parts = [
                addr.get("suburb") or addr.get("neighbourhood") or addr.get("road"),
                addr.get("city") or addr.get("town") or addr.get("state"),
                addr.get("country")
            ]
            clean = ", ".join([p for p in parts if p])
            return clean if clean else loc.address
    except Exception:
        pass
    return None

hosts_df = load_hosts()

if "user_coords" not in st.session_state:
    st.session_state.user_coords = None
if "last_map_click" not in st.session_state:
    st.session_state.last_map_click = None
if "last_gps_coords" not in st.session_state:
    st.session_state.last_gps_coords = None
if "location_label" not in st.session_state:
    st.session_state.location_label = None

st.markdown("""
<div class="hero-box">
<div class="hero-badge">🇪🇹 AI Internship & Host Matcher</div>
<div class="hero-title">Ethiopia Computing Host Organization Agent</div>
<p class="hero-sub">Enter your computing skills and turn on GPS, type your city, or click on Google Maps to discover the closest host organizations.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1.4])

with col1:
    with st.container(border=True):
        st.markdown(
            '<div class="panel-header"><span class="step-num">STEP 1</span> Student Information</div>',
            unsafe_allow_html=True
        )

        raw_skills = st.text_input(
            "💻 What is your computing skill? (separate multiple with commas)",
            placeholder="e.g., cybersecurity, data science, development, networking"
        )

        use_gps = st.toggle("📡 Open My Live GPS Location (Auto-Detect)")

        if use_gps:
            loc = get_geolocation()
            if loc and "error" in loc:
                if loc["error"]["code"] == 1:
                    st.error("❌ Location permission denied. Turn off GPS to type your city or click the map.")
                else:
                    st.warning(f"⚠️ GPS unavailable: {loc['error']['message']}")
            elif loc and "coords" in loc:
                gps_coords = (loc["coords"]["latitude"], loc["coords"]["longitude"])
                if gps_coords != st.session_state.last_gps_coords:
                    st.session_state.last_gps_coords = gps_coords
                    st.session_state.user_coords = gps_coords
                    st.session_state.location_label = reverse_geocode(gps_coords) or "Live GPS Location"
                    st.rerun()
            else:
                st.info("⏳ Waiting for browser location permission...")
        else:
            st.session_state.last_gps_coords = None
            place_input = st.text_input(
                "🏙️ Or type your city / area in Ethiopia:",
                placeholder="e.g., Adama, Hawassa, Jimma, Bole Addis Ababa"
            )
            if st.button("📍 Find My City / Area", use_container_width=True) and place_input:
                coords, label = geocode_place(place_input)
                if coords:
                    st.session_state.user_coords = coords
                    st.session_state.location_label = label
                    st.success(f"Location set to: {label}")
                else:
                    st.error("City not found. Please click directly on the map!")

        if st.session_state.user_coords:
            lat, lon = st.session_state.user_coords
            loc_text = f" ({st.session_state.location_label})" if st.session_state.location_label else ""
            st.markdown(
                f'<div class="pin-card">📌 Active Location{loc_text}: {lat:.4f}, {lon:.4f}</div>',
                unsafe_allow_html=True
            )

    if st.session_state.user_coords and not raw_skills.strip():
        st.info("👆 Location ready! Now type your computing skill above (e.g., development, networking, cybersecurity, data science) to see the nearest hosts.")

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

        results = sorted(results, key=lambda x: (-x["matched"], x["distance_km"]))[:10]

        if results:
            st.subheader("🎯 Top Recommended Hosts")
            u_lat, u_lon = st.session_state.user_coords
            for i, org in enumerate(results, 1):
                skills_html = "".join(
                    f'<span class="skill-pill">{s.strip()}</span>'
                    for s in org["skills"].split(",")
                )
                gmap_url = f"https://www.google.com/maps/dir/?api=1&origin={u_lat},{u_lon}&destination={org['lat']},{org['lon']}"
                st.markdown(
                    f'<div class="host-card">'
                    f'<div class="host-header">'
                    f'<span class="host-name">{i}. {org["name"]}</span>'
                    f'<span class="dist-badge">{org["distance_km"]} km</span>'
                    f'</div>'
                    f'<div class="host-loc">📍 {org["city"]} — {org["area"]}</div>'
                    f'<div>{skills_html}</div>'
                    f'<a class="gmap-link" href="{gmap_url}" target="_blank">🧭 Directions in Google Maps</a>'
                    f'</div>',
                    unsafe_allow_html=True
                )
        else:
            st.warning("No matching host organizations found. Try: cybersecurity, data science, development, or networking.")

with col2:
    st.markdown(
        '<div class="panel-header"><span class="step-num">STEP 2</span> Google Map (Click Location or View Results)</div>',
        unsafe_allow_html=True
    )
    center = st.session_state.user_coords if st.session_state.user_coords else [9.1450, 40.4897]
    zoom = 14 if st.session_state.user_coords else 6

    # Default: Google Hybrid (Satellite + Exact Streets & Place Labels)
    m = folium.Map(
        location=center,
        zoom_start=zoom,
        tiles="https://mt1.google.com/vt/lyrs=y&x={x}&y={y}&z={z}",
        attr="Google",
        name="Google Hybrid (Satellite + Streets)"
    )

    # Extra map layers (show=False so they don't cover Google Hybrid by default)
    folium.TileLayer(
        tiles="https://mt1.google.com/vt/lyrs=m&x={x}&y={y}&z={z}",
        attr="Google",
        name="Google Street Map",
        overlay=False,
        show=False
    ).add_to(m)

    folium.TileLayer(
        tiles="https://mt1.google.com/vt/lyrs=s&x={x}&y={y}&z={z}",
        attr="Google",
        name="Google Satellite Only",
        overlay=False,
        show=False
    ).add_to(m)

    folium.TileLayer(
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
        attr="Esri",
        name="Esri Street Map (Backup)",
        overlay=False,
        show=False
    ).add_to(m)

    folium.LayerControl().add_to(m)

    if st.session_state.user_coords:
        folium.Marker(
            st.session_state.user_coords,
            popup="You are here (Current Location)",
            icon=folium.Icon(color="blue", icon="user")
        ).add_to(m)

    for org in results:
        u_lat, u_lon = st.session_state.user_coords
        gmap_url = f"https://www.google.com/maps/dir/?api=1&origin={u_lat},{u_lon}&destination={org['lat']},{org['lon']}"
        folium.Marker(
            [org["lat"], org["lon"]],
            popup=f"<b>{org['name']}</b><br>{org['city']} ({org['distance_km']} km)<br><a href='{gmap_url}' target='_blank'>Open in Google Maps</a>",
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
            st.session_state.location_label = "Selected on Map"
            st.rerun()