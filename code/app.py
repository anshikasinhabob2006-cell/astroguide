

import streamlit as st
import h5py
import numpy as np
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AstroGuide | Night Sky Explorer",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / (
    "VNP46A4.A2023001.h25v07.002.2025162080718.h5"
)

# ---------------- COSMIC THEME ----------------
st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(ellipse at 15% 0%, #25204d 0%, transparent 38%),
        linear-gradient(135deg, #080d20, #10152f 60%, #17102c);
    color: #f4f2ff;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p, label {
    color: #f1efff;
}

.hero {
    padding: 34px;
    border-radius: 24px;
    background: linear-gradient(120deg, #211b4b, #172b4d);
    border: 1px solid rgba(173, 151, 255, 0.32);
    margin-bottom: 22px;
}

.eyebrow {
    color: #b5a4ff;
    font-size: 12px;
    letter-spacing: 3px;
    font-weight: 700;
}

.hero-title {
    font-size: 42px;
    line-height: 1.2;
    font-weight: 800;
    margin: 12px 0;
}

.hero-title span {
    color: #b5a4ff;
}

.hero-copy {
    color: #c8d2f0;
    font-size: 16px;
    max-width: 750px;
}

.panel {
    background: rgba(25, 31, 65, 0.78);
    border: 1px solid rgba(164, 145, 255, 0.23);
    padding: 24px;
    border-radius: 20px;
    margin-bottom: 18px;
}

div[data-testid="stMetric"] {
    background: rgba(123, 97, 255, 0.12);
    border: 1px solid rgba(164, 145, 255, 0.28);
    padding: 20px;
    border-radius: 16px;
}

div[data-testid="stMetricValue"] {
    color: #b9a6ff;
}

.stButton > button {
    width: 100%;
    border: none;
    border-radius: 12px;
    padding: 0.75rem 1rem;
    color: white;
    font-weight: 700;
    background: linear-gradient(90deg, #7957ff, #497dff);
}

.stButton > button:hover {
    color: white;
    border: 1px solid #b9a6ff;
    box-shadow: 0 0 20px rgba(121, 87, 255, 0.4);
}

[data-testid="stSidebar"] {
    background: #0c1026;
    border-right: 1px solid rgba(164, 145, 255, 0.2);
}

.small-note {
    color: #aeb9dc;
    font-size: 13px;
}

hr {
    border-color: rgba(180, 180, 255, 0.18);
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("# 🌌 AstroGuide")
    st.caption("YOUR PERSONAL SKY EXPLORER")
    st.divider()

    st.markdown("### Navigation")
    st.markdown("🪐 **Dashboard**")
    st.markdown("🌃 Night Light Analysis")
    st.markdown("📍 Location Explorer")
    st.markdown("ℹ️ About the Project")

    st.divider()
    st.markdown("### Satellite Dataset")
    st.write("**Source:** NASA Black Marble / VIIRS")
    st.write("**Year:** 2023")
    st.write("**Method:** Rule-based analysis")

    st.caption(
        "Current prototype covers approximately "
        "10°–20° N and 70°–80° E."
    )

# ---------------- HERO SECTION ----------------
st.markdown("""
<div class="hero">
    <div class="eyebrow">YOUR WINDOW TO THE NIGHT SKY</div>
    <div class="hero-title">
        Discover your <span>darker sky.</span>
    </div>
    <div class="hero-copy">
        Explore satellite-measured nighttime lights and examine
        potential stargazing locations using real Earth-observation data.
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------- INTRO CARDS ----------------
card1, card2, card3 = st.columns(3)

with card1:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown("### 🛰️ Satellite data")
    st.write("Analyze nighttime radiance from a NASA VIIRS dataset.")
    st.markdown("</div>", unsafe_allow_html=True)

with card2:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown("### 📍 Location analysis")
    st.write("Enter coordinates within the available dataset coverage.")
    st.markdown("</div>", unsafe_allow_html=True)

with card3:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown("### ✨ Light classification")
    st.write("Use transparent rules to group measured radiance levels.")
    st.markdown("</div>", unsafe_allow_html=True)

st.divider()

# ---------------- LOCATION INPUT ----------------
st.markdown("## 🔭 Explore a location")
st.write(
    "Enter a latitude and longitude to analyze nearby satellite pixels."
)

left, right = st.columns(2)

with left:
    latitude = st.number_input(
        "Latitude (°N)",
        min_value=10.0042,
        max_value=20.0,
        value=15.0,
        step=0.1,
        format="%.4f",
    )

with right:
    longitude = st.number_input(
        "Longitude (°E)",
        min_value=70.0,
        max_value=79.9958,
        value=75.0,
        step=0.1,
        format="%.4f",
    )

st.caption(
    "Try 15.0 latitude and 75.0 longitude to test the prototype."
)

analyze = st.button("✨ Analyze Location", type="primary")

# ---------------- ANALYSIS ----------------
if analyze:
    if not DATA_FILE.exists():
        st.error(
            "Satellite data file not found. Please check that the "
            "HDF5 file is inside the project's data folder."
        )
    else:
        with st.spinner("Reading satellite data and analyzing pixels..."):
            try:
                with h5py.File(DATA_FILE, "r") as f:
                    group = "HDFEOS/GRIDS/VIIRS_Grid_DNB_2d"

                    data = f[
                        f"{group}/Data Fields/"
                        "OffNadir_Composite_Snow_Free"
                    ][:]

                    lat = f[f"{group}/Data Fields/lat"][:]
                    lon = f[f"{group}/Data Fields/lon"][:]

                row = int(np.abs(lat - latitude).argmin())
                col = int(np.abs(lon - longitude).argmin())

                # Average up to 11 x 11 pixels around the location.
                area = data[
                    max(0, row - 5):min(data.shape[0], row + 6),
                    max(0, col - 5):min(data.shape[1], col + 6),
                ]

                valid_values = area[
                    np.isfinite(area) & (area >= 0)
                ]

                if valid_values.size == 0:
                    st.warning("No valid satellite measurements found here.")
                else:
                    average = float(np.mean(valid_values))

                    if average < 1:
                        category = "Lower Light"
                        explanation = (
                            "Lower measured nighttime radiance in this "
                            "prototype's classification."
                        )
                    elif average < 5:
                        category = "Moderate Light"
                        explanation = (
                            "Measured nighttime radiance falls in the "
                            "prototype's moderate category."
                        )
                    else:
                        category = "Higher Light"
                        explanation = (
                            "Higher measured nighttime radiance in this "
                            "prototype's classification."
                        )

                    st.success("Analysis complete!")

                    st.markdown("## 📊 Your results")

                    metric1, metric2, metric3 = st.columns(3)

                    with metric1:
                        st.metric(
                            "Average Radiance",
                            f"{average:.3f}",
                            help="Mean of valid pixels in the selected area.",
                        )

                    with metric2:
                        st.metric("Light Category", category)

                    with metric3:
                        st.metric("Valid Pixels", int(valid_values.size))

                    st.markdown(
                        f'<div class="panel"><h3>🌙 Location insight</h3>'
                        f'<p>{explanation}</p>'
                        f'<p class="small-note">Coordinates entered: '
                        f'{latitude:.4f}°, {longitude:.4f}°</p></div>',
                        unsafe_allow_html=True,
                    )

                    st.info(
                        "Important: these categories use prototype "
                        "thresholds, not official sky-quality ratings. "
                        "Satellite radiance alone cannot determine actual "
                        "sky darkness. Clouds, weather, moonlight, "
                        "atmospheric conditions and local light sources "
                        "also matter."
                    )

            except (OSError, KeyError, ValueError) as error:
                st.error(
                    "Analysis could not be completed. Check the dataset "
                    "and its structure, then try again."
                )
                st.caption(f"Technical detail: {error}")

# ---------------- FOOTER ----------------
st.divider()
st.markdown(
    """
    <div style="text-align:center; padding:12px;">
        <div style="color:#b5a4ff; font-weight:700;">
            🌌 ASTROGUIDE
        </div>
        <p class="small-note">
            A student project exploring satellite-based nighttime
            radiance for potential astronomical observation.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

