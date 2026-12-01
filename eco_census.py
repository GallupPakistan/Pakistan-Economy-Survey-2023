import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

st.set_page_config(
    page_title="Pakistan Economic Census 2023 – Dashboard",
    page_icon="🇵🇰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.main { background: #f0f4f8; }

.metric-card {
    background: linear-gradient(135deg, #1a237e 0%, #0d47a1 100%);
    border-radius: 16px;
    padding: 20px 24px;
    color: white;
    text-align: center;
    box-shadow: 0 8px 32px rgba(26,35,126,0.3);
    margin-bottom: 10px;
    transition: transform 0.2s;
}
.metric-card:hover { transform: translateY(-3px); }
.metric-card .value { font-size: 2rem; font-weight: 800; letter-spacing: -1px; }
.metric-card .label { font-size: 0.78rem; opacity: 0.85; font-weight: 500; text-transform: uppercase; letter-spacing: 1px; margin-top: 4px; }

.metric-card-green { background: linear-gradient(135deg, #1b5e20 0%, #2e7d32 100%); }
.metric-card-purple { background: linear-gradient(135deg, #4a148c 0%, #6a1b9a 100%); }
.metric-card-orange { background: linear-gradient(135deg, #bf360c 0%, #e64a19 100%); }
.metric-card-teal   { background: linear-gradient(135deg, #004d40 0%, #00695c 100%); }
.metric-card-red    { background: linear-gradient(135deg, #b71c1c 0%, #c62828 100%); }

.section-header {
    background: linear-gradient(90deg, #1a237e, #0d47a1);
    color: white;
    padding: 12px 20px;
    border-radius: 10px;
    font-size: 1.1rem;
    font-weight: 700;
    margin: 20px 0 12px 0;
    letter-spacing: 0.5px;
}

.insight-box {
    background: #e3f2fd;
    border-left: 5px solid #1565c0;
    border-radius: 8px;
    padding: 14px 18px;
    margin: 10px 0;
    font-size: 0.88rem;
    color: #0d1b2a;
    font-weight: 500;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 4px !important;
    display: flex !important;
    flex-wrap: nowrap !important;
    width: 100% !important;
    justify-content: stretch !important;
    border-bottom: 2px solid #1a237e !important;
}
.stTabs [data-baseweb="tab"] {
    background: #f0f2f6 !important;
    border-radius: 8px 8px 0 0 !important;
    padding: 10px 4px !important;
    font-weight: 600 !important;
    font-size: 0.76rem !important;
    border: 1px solid #d0d4de !important;
    border-bottom: none !important;
    color: #333 !important;
    white-space: nowrap !important;
    flex: 1 1 0 !important;
    min-width: 0 !important;
    text-align: center !important;
    justify-content: center !important;
}
.stTabs [data-baseweb="tab"]:hover {
    background: #e3e8f5 !important;
    color: #1a237e !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #1a237e, #1565c0) !important;
    color: white !important;
    border-color: #1a237e !important;
    box-shadow: 0 -2px 8px rgba(26,35,126,0.15) !important;
}
.stTabs [data-baseweb="tab"] > div {
    overflow: hidden !important;
    text-overflow: ellipsis !important;
    width: 100% !important;
    text-align: center !important;
}

footer { visibility: hidden; }

/* ── Gallup Branding ── */
.gallup-topbar {
    background: linear-gradient(90deg, #002147 0%, #003580 60%, #005eb8 100%);
    padding: 10px 28px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 14px;
    box-shadow: 0 4px 18px rgba(0,33,71,0.35);
}
.gallup-topbar .g-left {
    display: flex;
    align-items: center;
    gap: 14px;
}
.gallup-topbar img {
    height: 42px;
    background: white;
    padding: 4px 8px;
    border-radius: 6px;
}
.gallup-topbar .g-tagline {
    color: rgba(255,255,255,0.85);
    font-size: 0.78rem;
    font-weight: 500;
    letter-spacing: 0.4px;
    border-left: 2px solid rgba(255,255,255,0.3);
    padding-left: 14px;
    line-height: 1.5;
}
.gallup-topbar .g-right {
    color: rgba(255,255,255,0.7);
    font-size: 0.72rem;
    text-align: right;
    line-height: 1.6;
}
.gallup-topbar .g-right b {
    color: #ffd700;
    font-size: 0.8rem;
}

.gallup-sidebar-brand {
    background: linear-gradient(135deg, #002147, #003580);
    border-radius: 10px;
    padding: 14px 16px;
    text-align: center;
    margin-bottom: 14px;
    box-shadow: 0 3px 12px rgba(0,33,71,0.3);
}
.gallup-sidebar-brand img {
    background: white;
    padding: 5px 10px;
    border-radius: 6px;
    width: 130px;
    margin-bottom: 8px;
}
.gallup-sidebar-brand .g-since {
    color: rgba(255,255,255,0.75);
    font-size: 0.7rem;
    letter-spacing: 1px;
    text-transform: uppercase;
    font-weight: 600;
}
.gallup-sidebar-brand .g-name {
    color: #ffd700;
    font-size: 0.85rem;
    font-weight: 700;
    margin: 2px 0 0 0;
}

.gallup-footer {
    background: linear-gradient(90deg, #002147, #003580);
    border-radius: 10px;
    padding: 16px 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 20px;
    box-shadow: 0 -2px 12px rgba(0,33,71,0.2);
}
.gallup-footer img {
    background: white;
    padding: 4px 8px;
    border-radius: 5px;
    height: 34px;
}
.gallup-footer .gf-text {
    color: rgba(255,255,255,0.75);
    font-size: 0.75rem;
    text-align: center;
    line-height: 1.6;
}
.gallup-footer .gf-text b { color: #ffd700; }
.gallup-footer .gf-right {
    color: rgba(255,255,255,0.6);
    font-size: 0.7rem;
    text-align: right;
    line-height: 1.6;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# DATA LAYER
# ─────────────────────────────────────────────
# ─────────────────────────────────────────────
# DISTRICT DATA LOADER
# ─────────────────────────────────────────────
@st.cache_data
def load_district_data():
    import os
    # Look next to this script first, then the working directory
    for path in [os.path.join(BASE_DIR, "district_data.csv"), "district_data.csv"]:
        if os.path.exists(path):
            df = pd.read_csv(path)
            df['WF_per_Est'] = df['Workforce'] / df['Establishments'].replace(0, np.nan)
            return df
    return pd.DataFrame()  # fallback empty

df_dist = load_district_data()
DIST_LOADED = len(df_dist) > 0

PROVINCES = ["Pakistan", "Punjab", "KPK", "Sindh", "Balochistan", "ICT"]
PROVINCE_COLORS = {
    "Pakistan":    "#1a237e",
    "Punjab":      "#2196F3",
    "KPK":         "#4CAF50",
    "Sindh":       "#FF9800",
    "Balochistan": "#9C27B0",
    "ICT":         "#F44336",
}

SECTORS = [
    "Agriculture, forestry and fishing",
    "Mining and quarrying",
    "Manufacturing",
    "Electricity, gas, steam and air conditioning supply",
    "Water supply; sewerage, waste management and remediation activities",
    "Construction",
    "Wholesale and retail trade; repair of motor vehicles and motorcycles",
    "Transportation and storage",
    "Accommodation and food service activities",
    "Information and communication",
    "Financial and insurance activities",
    "Real estate activities",
    "Professional, scientific and technical activities",
    "Administrative and support service activities",
    "Public administration and defence; compulsory social security",
    "Education",
    "Human health and social work activities",
    "Arts, entertainment and recreation",
    "Other service activities",
    "Activities of extraterritorial organizations and bodies",
    "Others",
]

SECTOR_SHORT = [
    "Agriculture", "Mining", "Manufacturing", "Electricity/Gas",
    "Water/Sewerage", "Construction", "Wholesale & Retail Trade",
    "Transportation", "Accommodation & Food", "Information & Comm.",
    "Finance & Insurance", "Real Estate", "Professional Services",
    "Administrative Services", "Public Administration", "Education",
    "Health & Social Work", "Arts & Recreation", "Other Services",
    "Extraterritorial", "Others",
]

# Table 1-6: Sector data per province
raw = {
    "Pakistan":    [1102497,161,696558,904,68555,4128,3223227,97279,272147,43497,22264,60571,31641,28768,31790,326868,123973,19343,945013,2,43755],
    "Punjab":      [837561,18,442640,255,40232,2042,1882159,40411,160076,22957,12572,36063,20420,17193,14836,164477,67013,12509,563011,2,27846],
    "KPK":         [134387,14,90062,396,11648,535,456231,17063,35337,6071,2775,4712,3721,4572,5777,65133,20652,1036,139333,0,4780],
    "Sindh":       [100994,35,133185,190,10383,903,695488,32902,58435,11004,5130,12807,5305,4937,7533,72832,28071,4830,190778,0,9428],
    "Balochistan": [24852,92,20884,46,5821,180,151427,5881,12200,2023,883,2604,946,972,2934,20243,6087,578,43048,0,1386],
    "ICT":         [4701,2,9787,17,471,468,37922,1022,6099,1442,904,4385,1249,1094,710,4183,2150,390,8843,0,315],
}

workforce_raw = {
    "Pakistan":    [2231990,5630,3175433,43140,149655,39284,7443985,416304,1150525,284175,301543,192300,142659,145301,832407,5138696,814096,70178,2585085,56,181679],
    "Punjab":      [1510865,342,1978072,9091,71096,13726,4134073,176082,592759,127236,152874,98436,88739,73927,385745,2477741,397310,37559,1228009,56,91539],
    "KPK":         [275856,1937,279452,1465,31651,9088,916802,45817,150485,28424,26103,21295,15709,16159,128400,1250564,129543,5358,634777,0,12581],
    "Sindh":       [312626,1219,799650,30984,29464,9992,1905010,162470,298072,85954,95542,39307,24710,32618,234903,875154,216861,21261,468595,0,68927],
    "Balochistan": [94636,2124,77870,1350,15126,1914,338232,20067,61357,14755,7917,8679,5483,3770,53942,421082,45116,2654,201066,0,5405],
    "ICT":         [38007,8,40389,250,2318,4564,149868,11868,47852,27806,19107,24583,8018,18827,29417,114155,25266,3346,52638,0,3227],
}

# Build main dataframe
df_sectors = pd.DataFrame(raw, index=SECTOR_SHORT)
df_sectors.index.name = "Sector"

df_workforce = pd.DataFrame(workforce_raw, index=SECTOR_SHORT)
df_workforce.index.name = "Sector"

# Summary totals
province_totals_est = {
    "Pakistan": 7142941, "Punjab": 4364293, "KPK": 1004235,
    "Sindh": 1385170, "Balochistan": 303089, "ICT": 86154
}
province_totals_wf = {
    "Pakistan": 25344121, "Punjab": 13645277, "KPK": 3981466,
    "Sindh": 5713319, "Balochistan": 1382545, "ICT": 621514
}

# Table 7: Establishment types
types_data = {
    "Type": ["Old homes/Orphanage","Hostel","Hotel","Jail","Hospital","Madrasa","School","College","University",
              "Masjid","Shop Retail","Shop Wholesale","Shop Service","Shop Production","Factory",
              "Semi Govt. Office","Govt. Office","Post Office","Bank","Police Station","Cattle Farming","Others"],
    "Pakistan_Est": [201,16565,256926,168,119789,36331,242616,11568,214,600403,2779899,188843,825254,643501,23119,10452,29836,5773,19645,4387,1110771,216680],
    "Punjab_Est":   [82,7648,152984,67,64821,16117,123076,6635,91,327251,1609106,109652,526913,415676,14544,5499,14633,3115,10960,1399,843522,110502],
    "KPK_Est":      [25,4337,31387,28,20034,11182,45318,2356,46,112642,403600,21773,85195,81762,2101,902,5416,947,2438,1073,135852,35821],
    "Sindh_Est":    [67,3048,55632,55,27009,5630,57602,1765,43,120009,605306,44594,166141,120878,5525,3276,7116,1126,4696,1187,101469,52996],
    "Balochistan_Est": [20,744,11555,18,5911,3138,14228,486,12,36856,130584,9993,28472,16959,645,447,2055,413,812,687,25148,13906],
    "ICT_Est":      [7,788,5368,0,2014,264,2392,326,22,3645,31303,2831,18533,8226,304,328,616,172,739,41,4780,3455],

    "Pakistan_WF": [3066,195601,991371,26253,768002,477174,3832495,387535,49004,2063114,6338959,502059,1954113,1554852,1494740,176225,823395,42595,271470,106474,2245220,1040404],
    "Punjab_WF":   [1454,95909,510343,17234,378625,133769,1982096,197506,14910,877201,3502695,277830,1130259,957583,948171,77779,363268,21049,141728,37220,1519751,458897],
    "KPK_WF":      [503,52323,110929,3566,122581,179352,891540,89879,8793,609609,785052,55044,201196,188486,81705,12651,110891,5973,24103,25960,278050,143280],
    "Sindh_WF":    [944,29158,275363,4915,203091,67865,667051,55514,10968,355064,1646469,131030,434706,336159,430534,68940,238993,10147,82261,28446,314201,321500],
    "Balochistan_WF": [41,9702,54461,538,42645,92018,247515,30463,5975,195265,276951,27221,84607,49772,20574,4746,58941,3089,7312,12767,95069,62873],
    "ICT_WF":      [124,8509,40275,0,21060,4170,44293,14173,8358,25975,127792,10934,103345,22852,13756,12109,51302,2337,16066,2081,38149,53854],
}
df_types = pd.DataFrame(types_data)

# Table 8 & 9: Employment size (< 10, ≥ 10) by sector and type
emp_size_sector = {
    "Sector": SECTOR_SHORT,
    "Pak_lt10":  [1085083,35,660648,661,67229,3493,3162859,90859,254022,39040,10969,58349,30086,27237,19637,229254,110439,18605,910579,1,41847],
    "Pak_ge10":  [17414,126,35910,243,1326,635,60368,6420,18125,4457,11295,2222,1555,1531,12153,97614,13534,738,34434,1,1908],
    "Pun_lt10":  [828505,11,418631,131,39675,1748,1849020,37660,151606,20947,6215,34896,19534,16475,9175,112845,59738,12140,549187,1,26823],
    "Pun_ge10":  [9056,7,24009,124,557,294,33139,2751,8470,2010,6357,1167,886,718,5661,51632,7275,369,13824,1,1023],
    "KPK_lt10":  [131794,1,87042,367,11404,465,448478,16469,33032,5610,1678,4537,3552,4396,3590,46301,18588,944,128534,0,4661],
    "KPK_ge10":  [2593,13,3020,29,244,70,7753,594,2305,461,1097,175,169,176,2187,18832,2064,92,10799,0,119],
    "Sin_lt10":  [96991,10,125712,123,10064,758,680232,30412,52944,9658,2148,12399,4996,4535,4560,53383,24965,4647,184814,0,8725],
    "Sin_ge10":  [4003,25,7473,67,319,145,15256,2490,5491,1346,2982,408,309,402,2973,19449,3106,183,5964,0,703],
    "Bal_lt10":  [23510,11,19968,30,5652,151,148990,5496,11292,1784,571,2522,859,915,1868,14676,5390,531,39608,0,1342],
    "Bal_ge10":  [1344,81,916,16,169,29,2437,385,908,239,312,82,87,57,1066,5567,697,47,3440,0,44],
    "ICT_lt10":  [4283,2,9295,10,434,371,36139,822,5148,1041,357,3995,1145,916,444,2049,1758,343,8436,0,296],
    "ICT_ge10":  [418,0,492,7,37,97,1783,200,951,401,547,390,104,178,266,2134,392,47,407,0,19],
}
df_emp_sector = pd.DataFrame(emp_size_sector)

emp_size_type = {
    "Type":      ["Old homes/Orphanage","Hostel","Hotel","Jail","Hospital","Madrasa","School","College","University",
                  "Masjid","Shop Retail","Shop Wholesale","Shop Service","Shop Production","Factory",
                  "Semi Govt. Office","Govt. Office","Post Office","Banks","Police Station","Cattle Farming","Others"],
    "Pak_lt10":  [122,13053,241789,62,107275,29652,164947,4346,28,567154,2728243,183327,811197,626143,5576,7821,18273,4963,8753,1900,1093264,203044],
    "Pak_ge10":  [79,3512,15137,106,12514,6679,77669,7222,186,33249,51656,5516,14057,17358,17543,2631,11563,810,10892,2487,17507,13636],
    "Pun_lt10":  [39,5881,146073,17,57995,13758,80454,2603,11,314311,1580480,106962,519461,404212,2592,4203,9167,2732,4753,429,834420,104410],
    "Pun_ge10":  [43,1767,6911,50,6826,2359,42622,4032,80,12940,28626,2690,7452,11464,11952,1296,5466,383,6207,970,9102,6092],
    "KPK_lt10":  [14,3367,29883,5,18128,8901,31582,777,7,101753,397108,21129,83621,80073,829,718,3482,819,1371,462,133243,34171],
    "KPK_ge10":  [11,970,1504,23,1906,2281,13736,1579,39,10889,6492,644,1574,1689,1272,184,1934,128,1067,611,2609,1650],
    "Sin_lt10":  [46,2605,50496,33,24177,4604,41525,683,4,114398,592224,42843,162927,117424,1758,2363,4332,953,1859,625,97442,48755],
    "Sin_ge10":  [21,443,5136,22,2832,1026,16077,1082,39,5611,13082,1751,3214,3454,3767,913,2784,173,2837,562,4027,4241],
    "Bal_lt10":  [20,596,10749,7,5272,2196,10404,194,2,33340,128653,9701,27845,16471,282,325,1099,321,517,372,23799,13001],
    "Bal_ge10":  [0,148,806,11,639,942,3824,292,10,3516,1931,292,627,488,363,122,956,92,295,315,1349,905],
    "ICT_lt10":  [3,604,4588,0,1703,193,982,89,4,3352,29778,2692,17343,7963,115,212,193,138,253,12,4360,2707],
    "ICT_ge10":  [4,184,780,0,311,71,1410,237,18,293,1525,139,1190,263,189,116,423,34,486,29,420,748],
}
df_emp_type = pd.DataFrame(emp_size_type)

# ─────────────────────────────────────────────
# GALLUP TOP BANNER
# ─────────────────────────────────────────────
st.markdown("""
<div class="gallup-topbar">
  <div class="g-left">
    <img src="https://www.gallup.com.pk/Logo.png" alt="Gallup Pakistan">
    <div class="g-tagline">
      <strong style="color:white;font-size:0.9rem;">Gallup Pakistan</strong><br>
      Pakistan's Premier Research Organisation &nbsp;·&nbsp; Established 1980
    </div>
  </div>
  <div class="g-right">
    <b>Data Analytics & Visualization</b><br>
    Economic Census 2023 · PBS Data<br>
    <span style="color:rgba(255,255,255,0.5);">www.gallup.com.pk</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
col_logo, col_title = st.columns([1, 9])
with col_logo:
    st.markdown("<div style='font-size:3.5rem;text-align:center;padding-top:10px;'>🇵🇰</div>", unsafe_allow_html=True)
with col_title:
    st.markdown("""
    <h1 style='margin:0;padding:0;font-size:2.2rem;font-weight:800;
    background:linear-gradient(90deg,#1a237e,#1565c0,#0288d1);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;'>
    Pakistan Economic Census 2023
    </h1>
    <p style='color:#546e7a;font-size:0.95rem;margin:4px 0 0 0;font-weight:500;'>
    Pakistan Bureau of Statistics &nbsp;|&nbsp; Integrated with 7th Population & Housing Census &nbsp;|&nbsp;
    <span style='color:#1a237e;font-weight:700;'>7.1M+ Establishments &nbsp;|&nbsp; 25.3M+ Workforce</span>
    </p>
    <p style='margin:6px 0 0 0;'>
    <span style='background:#002147;color:#ffd700;font-size:0.75rem;font-weight:700;
    padding:3px 10px;border-radius:20px;letter-spacing:0.5px;'>
    🔬 Analysed &amp; Visualised by Gallup Pakistan
    </span>
    </p>
    """, unsafe_allow_html=True)

st.markdown("<hr style='margin:12px 0;border:none;border-top:2px solid #e0e0e0;'>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SIDEBAR FILTERS
# ─────────────────────────────────────────────
with st.sidebar:
    # Gallup sidebar branding
    st.markdown("""
    <div class="gallup-sidebar-brand">
        <img src="https://www.gallup.com.pk/Logo.png" alt="Gallup Pakistan"><br>
        <div class="g-since">Established 1980</div>
        <div class="g-name">Pakistan's Premier Research Org</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 🔍 Dashboard Filters")
    st.markdown("---")

    selected_provinces = st.multiselect(
        "Select Province(s)",
        options=["Punjab", "KPK", "Sindh", "Balochistan", "ICT"],
        default=["Punjab", "KPK", "Sindh", "Balochistan", "ICT"],
        help="Filter charts by province"
    )
    if not selected_provinces:
        selected_provinces = ["Punjab", "KPK", "Sindh", "Balochistan", "ICT"]

    selected_sectors = st.multiselect(
        "Select Sector(s)",
        options=SECTOR_SHORT,
        default=SECTOR_SHORT,
        help="Filter sector-level charts"
    )
    if not selected_sectors:
        selected_sectors = SECTOR_SHORT

    chart_theme = st.selectbox("Chart Color Theme", ["Plotly", "Blues", "Viridis", "Turbo", "RdBu"], index=0)
    show_data = st.checkbox("Show Raw Data Tables", value=False)

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.78rem;color:#78909c;'>
    <b>Data Source:</b> Pakistan Bureau of Statistics<br>
    <b>Census Year:</b> 2023<br>
    <b>Coverage:</b> All Provinces + ICT<br>
    <b>Sectors:</b> 21 PSIC Categories<br><br>
    <span style='color:#002147;font-weight:700;'>🔬 Analysed by Gallup Pakistan</span><br>
    <a href='https://www.gallup.com.pk' target='_blank' style='color:#003580;'>www.gallup.com.pk</a>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# TOP KPI CARDS
# ─────────────────────────────────────────────
k1, k2, k3, k4, k5, k6 = st.columns(6)
kpi_data = [
    (k1, "7.14M", "Total Establishments", "", "metric-card"),
    (k2, "25.34M", "Total Workforce", "", "metric-card metric-card-green"),
    (k3, "3.55", "Avg Workers / Est.", "", "metric-card metric-card-purple"),
    (k4, "95%", "Micro Enterprises (<10)", "", "metric-card metric-card-orange"),
    (k5, "21", "Economic Sectors", "", "metric-card metric-card-teal"),
    (k6, "5+", "Regions Covered", "", "metric-card metric-card-red"),
]
for col, val, lbl, _, cls in kpi_data:
    with col:
        st.markdown(f"""
        <div class="{cls}">
            <div class="value">{val}</div>
            <div class="label">{lbl}</div>
        </div>""", unsafe_allow_html=True)

# Province-level KPIs
st.markdown("<div class='section-header'>📊 Provincial Overview</div>", unsafe_allow_html=True)
prov_cols = st.columns(5)
prov_list = ["Punjab", "KPK", "Sindh", "Balochistan", "ICT"]
prov_est  = [4364293, 1004235, 1385170, 303089, 86154]
prov_wf   = [13645277, 3981466, 5713319, 1382545, 621514]
prov_icons = ["🟦","🟩","🟧","🟪","🟥"]
for col, p, e, w, ic in zip(prov_cols, prov_list, prov_est, prov_wf, prov_icons):
    with col:
        st.markdown(f"""
        <div style='background:white;border-radius:12px;padding:16px;text-align:center;
        box-shadow:0 2px 12px rgba(0,0,0,0.08);border-top:4px solid {PROVINCE_COLORS[p]};'>
            <div style='font-size:1.8rem;'>{ic}</div>
            <div style='font-weight:800;font-size:1.1rem;color:{PROVINCE_COLORS[p]};'>{p}</div>
            <div style='font-size:0.85rem;color:#333;margin-top:4px;'>
            🏪 <b>{e:,}</b> Est.<br>👷 <b>{w:,}</b> WF
            </div>
        </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
tabs = st.tabs([
    "🏠 Overview",
    "🗺️ Maps",
    "📊 Provincial Analysis",
    "🏭 Sector Deep-Dive",
    "🏪 Estab. Types",
    "👷 Employment Size",
    "🏆 Rankings",
    "💡 Insights",
    "📍 District Analysis",
    "📋 Data Tables"
])

# ═══════════════════════════════════════
# TAB 1: OVERVIEW
# ═══════════════════════════════════════
with tabs[0]:
    st.markdown("<div class='section-header'>📊 National Economic Snapshot</div>", unsafe_allow_html=True)

    # 1. Establishments by Province – Donut
    c1, c2 = st.columns(2)
    with c1:
        prov_df = pd.DataFrame({"Province": prov_list, "Establishments": prov_est})
        fig = px.pie(prov_df, values="Establishments", names="Province",
                     hole=0.55, title="Share of Establishments by Province",
                     color="Province",
                     color_discrete_map=PROVINCE_COLORS)
        fig.update_traces(textposition='outside', textinfo='percent+label',
                          marker=dict(line=dict(color='white', width=2)))
        fig.update_layout(showlegend=False, title_font_size=15, margin=dict(t=50,b=10,l=10,r=10))
        st.plotly_chart(fig, use_container_width=True)

    # 2. Workforce by Province – Bar
    with c2:
        prov_wf_df = pd.DataFrame({"Province": prov_list, "Workforce": prov_wf})
        fig2 = px.bar(prov_wf_df, x="Province", y="Workforce",
                      title="Workforce by Province",
                      color="Province", color_discrete_map=PROVINCE_COLORS,
                      text_auto=".2s")
        fig2.update_layout(showlegend=False, title_font_size=15,
                           yaxis_title="Workforce", xaxis_title="")
        fig2.update_traces(textposition="outside")
        st.plotly_chart(fig2, use_container_width=True)

    # 3. Top Sectors Nationally – Horizontal Bar
    st.markdown("<div class='section-header'>🏭 National Sector Distribution</div>", unsafe_allow_html=True)
    nat_sect = df_sectors["Pakistan"].reset_index()
    nat_sect.columns = ["Sector", "Establishments"]
    nat_sect = nat_sect[nat_sect["Sector"].isin(selected_sectors)].sort_values("Establishments", ascending=True)
    fig3 = px.bar(nat_sect, x="Establishments", y="Sector", orientation='h',
                  title="Establishments by Sector – Pakistan",
                  color="Establishments", color_continuous_scale="Blues",
                  text_auto=".2s")
    fig3.update_layout(height=600, title_font_size=15, coloraxis_showscale=False,
                       yaxis_title="", xaxis_title="Number of Establishments")
    st.plotly_chart(fig3, use_container_width=True)

    # 4. Workforce by Sector – Nationally
    nat_wf = df_workforce["Pakistan"].reset_index()
    nat_wf.columns = ["Sector", "Workforce"]
    nat_wf = nat_wf[nat_wf["Sector"].isin(selected_sectors)].sort_values("Workforce", ascending=True)
    fig4 = px.bar(nat_wf, x="Workforce", y="Sector", orientation='h',
                  title="Workforce by Sector – Pakistan",
                  color="Workforce", color_continuous_scale="Greens",
                  text_auto=".2s")
    fig4.update_layout(height=600, title_font_size=15, coloraxis_showscale=False,
                       yaxis_title="", xaxis_title="Workforce")
    st.plotly_chart(fig4, use_container_width=True)

    # 5. Productivity (Workforce per Establishment)
    st.markdown("<div class='section-header'>⚡ Workforce Intensity by Sector</div>", unsafe_allow_html=True)
    ratio = (df_workforce["Pakistan"] / df_sectors["Pakistan"].replace(0, np.nan)).dropna()
    ratio_df = ratio.reset_index()
    ratio_df.columns = ["Sector", "WF_per_Est"]
    ratio_df = ratio_df[ratio_df["Sector"].isin(selected_sectors)].sort_values("WF_per_Est", ascending=False)
    fig5 = px.bar(ratio_df, x="Sector", y="WF_per_Est",
                  title="Average Workforce per Establishment by Sector",
                  color="WF_per_Est", color_continuous_scale="RdYlGn",
                  text_auto=".1f")
    fig5.update_layout(height=450, xaxis_tickangle=-45, title_font_size=15,
                       coloraxis_showscale=True, yaxis_title="Workers / Establishment")
    st.plotly_chart(fig5, use_container_width=True)

    # 6. Treemap – Establishments
    st.markdown("<div class='section-header'>🌳 Sector Treemap</div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        fig6 = px.treemap(nat_sect, path=["Sector"], values="Establishments",
                          title="Establishments Treemap", color="Establishments",
                          color_continuous_scale="Blues")
        fig6.update_layout(title_font_size=15)
        st.plotly_chart(fig6, use_container_width=True)
    with c2:
        fig7 = px.treemap(nat_wf, path=["Sector"], values="Workforce",
                          title="Workforce Treemap", color="Workforce",
                          color_continuous_scale="Greens")
        fig7.update_layout(title_font_size=15)
        st.plotly_chart(fig7, use_container_width=True)

    st.markdown("""
    <div class='insight-box'>
    💡 <b>Key Insight:</b> Wholesale & Retail Trade dominates with 45% of all establishments (3.2M).
    Education leads workforce with 5.1M workers (20.3%). Punjab alone holds 61% of total establishments.
    </div>""", unsafe_allow_html=True)

# ═══════════════════════════════════════
# TAB 2: PROVINCIAL ANALYSIS
# ═══════════════════════════════════════
with tabs[2]:
    st.markdown("<div class='section-header'>🗺️ Provincial Deep-Dive</div>", unsafe_allow_html=True)

    sel_prov = st.selectbox("Select a Province to Analyse", ["Punjab","KPK","Sindh","Balochistan","ICT"])

    # 7. Province Sector Distribution
    prov_sect = df_sectors[sel_prov].reset_index()
    prov_sect.columns = ["Sector","Establishments"]
    prov_sect = prov_sect[prov_sect["Sector"].isin(selected_sectors)].sort_values("Establishments", ascending=False)
    prov_wf_sect = df_workforce[sel_prov].reset_index()
    prov_wf_sect.columns = ["Sector","Workforce"]
    prov_wf_sect = prov_wf_sect[prov_wf_sect["Sector"].isin(selected_sectors)]

    c1, c2 = st.columns(2)
    with c1:
        fig8 = px.pie(prov_sect.head(10), values="Establishments", names="Sector",
                      title=f"Top 10 Sectors – {sel_prov} (Establishments)",
                      hole=0.4)
        fig8.update_traces(textposition='inside', textinfo='percent+label')
        fig8.update_layout(title_font_size=14, showlegend=False)
        st.plotly_chart(fig8, use_container_width=True)
    with c2:
        fig9 = px.pie(prov_wf_sect.nlargest(10,"Workforce"), values="Workforce", names="Sector",
                      title=f"Top 10 Sectors – {sel_prov} (Workforce)",
                      hole=0.4, color_discrete_sequence=px.colors.sequential.Greens_r)
        fig9.update_traces(textposition='inside', textinfo='percent+label')
        fig9.update_layout(title_font_size=14, showlegend=False)
        st.plotly_chart(fig9, use_container_width=True)

    # 8. Province vs National share
    st.markdown("<div class='section-header'>📊 Province vs. National Share by Sector</div>", unsafe_allow_html=True)
    share_df = pd.DataFrame({
        "Sector": SECTOR_SHORT,
        f"{sel_prov} Share (%)": (df_sectors[sel_prov] / df_sectors["Pakistan"] * 100).values,
    })
    share_df = share_df[share_df["Sector"].isin(selected_sectors)].sort_values(f"{sel_prov} Share (%)", ascending=False)
    fig10 = px.bar(share_df, x="Sector", y=f"{sel_prov} Share (%)",
                   title=f"{sel_prov}'s Share of National Establishments per Sector",
                   color=f"{sel_prov} Share (%)", color_continuous_scale="RdYlGn",
                   text_auto=".1f")
    fig10.add_hline(y=province_totals_est[sel_prov]/province_totals_est["Pakistan"]*100,
                    line_dash="dash", line_color="red",
                    annotation_text=f"Overall {sel_prov} share: {province_totals_est[sel_prov]/province_totals_est['Pakistan']*100:.1f}%")
    fig10.update_layout(height=420, xaxis_tickangle=-40, title_font_size=14, coloraxis_showscale=False)
    st.plotly_chart(fig10, use_container_width=True)

    # 9. Province comparative bar
    st.markdown("<div class='section-header'>🔄 All-Province Sector Comparison</div>", unsafe_allow_html=True)
    prov_compare_df = df_sectors[selected_provinces + (["Pakistan"] if "Pakistan" not in selected_provinces else [])].copy()
    prov_compare_df = prov_compare_df[prov_compare_df.index.isin(selected_sectors)].reset_index()
    prov_compare_melt = prov_compare_df.melt(id_vars="Sector", var_name="Province", value_name="Establishments")
    prov_compare_melt = prov_compare_melt[prov_compare_melt["Province"] != "Pakistan"]
    fig11 = px.bar(prov_compare_melt, x="Sector", y="Establishments", color="Province",
                   title="Establishments by Sector and Province (Grouped)",
                   barmode="group", color_discrete_map=PROVINCE_COLORS,
                   text_auto=".2s")
    fig11.update_layout(height=480, xaxis_tickangle=-40, title_font_size=14)
    st.plotly_chart(fig11, use_container_width=True)

    # 10. Stacked bar
    fig12 = px.bar(prov_compare_melt, x="Sector", y="Establishments", color="Province",
                   title="Establishments by Sector and Province (Stacked)",
                   barmode="stack", color_discrete_map=PROVINCE_COLORS)
    fig12.update_layout(height=480, xaxis_tickangle=-40, title_font_size=14)
    st.plotly_chart(fig12, use_container_width=True)

    # 11. Radar chart – Province profile
    st.markdown("<div class='section-header'>🕸️ Provincial Sector Radar Profile</div>", unsafe_allow_html=True)
    top_sectors_radar = df_sectors["Pakistan"].nlargest(8).index.tolist()
    radar_df = df_sectors.loc[top_sectors_radar, [p for p in selected_provinces if p in df_sectors.columns]].copy()
    radar_df_norm = radar_df.div(radar_df.max(axis=1), axis=0) * 100
    fig13 = go.Figure()
    for prov in [p for p in selected_provinces if p in radar_df_norm.columns]:
        fig13.add_trace(go.Scatterpolar(
            r=radar_df_norm[prov].values.tolist() + [radar_df_norm[prov].values[0]],
            theta=top_sectors_radar + [top_sectors_radar[0]],
            fill='toself', name=prov,
            line_color=PROVINCE_COLORS.get(prov,"#333")
        ))
    fig13.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0,100])),
                        showlegend=True, title="Province Sector Radar (Normalized)", title_font_size=14)
    st.plotly_chart(fig13, use_container_width=True)

    # 12. Workforce Heatmap
    st.markdown("<div class='section-header'>🌡️ Workforce Heatmap – Province × Sector</div>", unsafe_allow_html=True)
    heat_df = df_workforce[[p for p in ["Punjab","KPK","Sindh","Balochistan","ICT"] if p in selected_provinces]].copy()
    heat_df = heat_df[heat_df.index.isin(selected_sectors)]
    fig14 = px.imshow(heat_df.T, aspect="auto", color_continuous_scale="Blues",
                      title="Workforce Distribution Heatmap (Province × Sector)",
                      labels=dict(x="Sector", y="Province", color="Workforce"))
    fig14.update_layout(height=350, title_font_size=14, xaxis_tickangle=-35)
    st.plotly_chart(fig14, use_container_width=True)

# ═══════════════════════════════════════
# TAB 3: SECTOR DEEP-DIVE
# ═══════════════════════════════════════
with tabs[3]:
    st.markdown("<div class='section-header'>🏭 Sector-Level Analysis</div>", unsafe_allow_html=True)

    sel_sector = st.selectbox("Select a Sector", SECTOR_SHORT)

    # 13. Sector by Province – Est and WF
    sect_prov_est = df_sectors.loc[sel_sector, ["Punjab","KPK","Sindh","Balochistan","ICT"]]
    sect_prov_wf  = df_workforce.loc[sel_sector, ["Punjab","KPK","Sindh","Balochistan","ICT"]]

    c1, c2 = st.columns(2)
    with c1:
        fig15 = px.bar(x=sect_prov_est.index, y=sect_prov_est.values,
                       title=f"Establishments – {sel_sector}",
                       color=sect_prov_est.index, color_discrete_map=PROVINCE_COLORS,
                       labels={"x":"Province","y":"Establishments"}, text_auto=True)
        fig15.update_layout(showlegend=False, title_font_size=13)
        st.plotly_chart(fig15, use_container_width=True)
    with c2:
        fig16 = px.bar(x=sect_prov_wf.index, y=sect_prov_wf.values,
                       title=f"Workforce – {sel_sector}",
                       color=sect_prov_wf.index, color_discrete_map=PROVINCE_COLORS,
                       labels={"x":"Province","y":"Workforce"}, text_auto=True)
        fig16.update_layout(showlegend=False, title_font_size=13)
        st.plotly_chart(fig16, use_container_width=True)

    # 14. Productivity per sector per province
    ratio_sect = (sect_prov_wf / sect_prov_est.replace(0, np.nan)).dropna()
    fig17 = px.bar(x=ratio_sect.index, y=ratio_sect.values,
                   title=f"Workers per Establishment – {sel_sector}",
                   color=ratio_sect.index, color_discrete_map=PROVINCE_COLORS,
                   labels={"x":"Province","y":"Workers/Establishment"}, text_auto=".1f")
    fig17.update_layout(showlegend=False, title_font_size=13)
    st.plotly_chart(fig17, use_container_width=True)

    # 15. All-Sector Bubble Chart
    st.markdown("<div class='section-header'>🔵 Establishments vs Workforce Bubble Chart</div>", unsafe_allow_html=True)
    bubble_df = pd.DataFrame({
        "Sector": SECTOR_SHORT,
        "Establishments": df_sectors["Pakistan"].values,
        "Workforce": df_workforce["Pakistan"].values,
    })
    bubble_df["Ratio"] = bubble_df["Workforce"] / bubble_df["Establishments"].replace(0, np.nan)
    bubble_df = bubble_df[bubble_df["Sector"].isin(selected_sectors)].dropna()
    fig18 = px.scatter(bubble_df, x="Establishments", y="Workforce",
                       size="Ratio", color="Sector", hover_name="Sector",
                       title="Establishments vs Workforce (bubble=workers/est) – National",
                       size_max=60, log_x=True, log_y=True)
    fig18.update_layout(height=500, title_font_size=14, showlegend=False)
    st.plotly_chart(fig18, use_container_width=True)

    # 16. Sector contribution waterfall
    st.markdown("<div class='section-header'>🌊 Sector Contribution Waterfall</div>", unsafe_allow_html=True)
    wfall_df = df_sectors["Pakistan"].reset_index()
    wfall_df.columns = ["Sector","Establishments"]
    wfall_df = wfall_df[wfall_df["Sector"].isin(selected_sectors)].sort_values("Establishments", ascending=False)
    fig19 = go.Figure(go.Waterfall(
        name="", orientation="v",
        measure=["relative"] * len(wfall_df),
        x=wfall_df["Sector"],
        y=wfall_df["Establishments"],
        connector={"line":{"color":"rgba(63, 63, 63, 0.1)"}},
        decreasing={"marker":{"color":"#ef5350"}},
        increasing={"marker":{"color":"#42a5f5"}},
    ))
    fig19.update_layout(title="Cumulative Establishment Count by Sector", height=480,
                        xaxis_tickangle=-40, title_font_size=14)
    st.plotly_chart(fig19, use_container_width=True)

    # 17. Sector share Sunburst
    st.markdown("<div class='section-header'>🌞 Sunburst – Province × Sector</div>", unsafe_allow_html=True)
    sun_rows = []
    for prov in [p for p in selected_provinces if p != "Pakistan"]:
        for s in selected_sectors:
            sun_rows.append({"Province": prov, "Sector": s, "Establishments": df_sectors.loc[s, prov]})
    sun_df = pd.DataFrame(sun_rows)
    fig20 = px.sunburst(sun_df, path=["Province","Sector"], values="Establishments",
                        title="Sunburst: Province → Sector (Establishments)",
                        color="Province", color_discrete_map=PROVINCE_COLORS)
    fig20.update_layout(title_font_size=14)
    st.plotly_chart(fig20, use_container_width=True)

# ═══════════════════════════════════════
# TAB 4: ESTABLISHMENT TYPES
# ═══════════════════════════════════════
with tabs[4]:
    st.markdown("<div class='section-header'>🏪 Establishment Type Analysis</div>", unsafe_allow_html=True)

    # 18. Types overview bar
    type_nat = df_types[["Type","Pakistan_Est","Pakistan_WF"]].sort_values("Pakistan_Est", ascending=False)
    fig21 = px.bar(type_nat, x="Type", y="Pakistan_Est",
                   title="Establishments by Type – National",
                   color="Pakistan_Est", color_continuous_scale="Blues",
                   text_auto=".2s")
    fig21.update_layout(height=450, xaxis_tickangle=-40, title_font_size=14, coloraxis_showscale=False)
    st.plotly_chart(fig21, use_container_width=True)

    # 19. Workforce by Type
    fig22 = px.bar(type_nat.sort_values("Pakistan_WF", ascending=False),
                   x="Type", y="Pakistan_WF",
                   title="Workforce by Type – National",
                   color="Pakistan_WF", color_continuous_scale="Greens", text_auto=".2s")
    fig22.update_layout(height=450, xaxis_tickangle=-40, title_font_size=14, coloraxis_showscale=False)
    st.plotly_chart(fig22, use_container_width=True)

    # 20. Type – Province Grouped
    st.markdown("<div class='section-header'>🏪 Establishment Type by Province</div>", unsafe_allow_html=True)
    sel_types = st.multiselect("Filter Types",
        options=df_types["Type"].tolist(),
        default=df_types["Type"].head(10).tolist())
    types_filt = df_types[df_types["Type"].isin(sel_types)].copy()
    est_cols = [c for c in df_types.columns if c.endswith("_Est") and not c.startswith("Pakistan")]
    est_map = {"Punjab_Est":"Punjab","KPK_Est":"KPK","Sindh_Est":"Sindh","Balochistan_Est":"Balochistan","ICT_Est":"ICT"}
    type_melt = types_filt.melt(id_vars="Type", value_vars=[k for k in est_map.keys() if k.replace("_Est","") in selected_provinces], var_name="Province", value_name="Establishments")
    type_melt["Province"] = type_melt["Province"].map(est_map)
    fig23 = px.bar(type_melt, x="Type", y="Establishments", color="Province",
                   barmode="group", color_discrete_map=PROVINCE_COLORS,
                   title="Establishment Type by Province (Grouped)")
    fig23.update_layout(height=500, xaxis_tickangle=-35, title_font_size=14)
    st.plotly_chart(fig23, use_container_width=True)

    # 21. Stacked
    fig24 = px.bar(type_melt, x="Type", y="Establishments", color="Province",
                   barmode="stack", color_discrete_map=PROVINCE_COLORS,
                   title="Establishment Type by Province (Stacked)")
    fig24.update_layout(height=500, xaxis_tickangle=-35, title_font_size=14)
    st.plotly_chart(fig24, use_container_width=True)

    # 22. Workforce by type – province heatmap
    st.markdown("<div class='section-header'>🌡️ Workforce Heatmap – Type × Province</div>", unsafe_allow_html=True)
    wf_map = {"Punjab_WF":"Punjab","KPK_WF":"KPK","Sindh_WF":"Sindh","Balochistan_WF":"Balochistan","ICT_WF":"ICT"}
    wf_cols_sel = [k for k in wf_map if wf_map[k] in selected_provinces]
    hm2 = types_filt[["Type"] + wf_cols_sel].set_index("Type").rename(columns=wf_map)
    fig25 = px.imshow(hm2.T, aspect="auto", color_continuous_scale="YlOrRd",
                      title="Workforce Heatmap – Type × Province",
                      labels=dict(x="Type", y="Province", color="Workforce"))
    fig25.update_layout(height=350, title_font_size=14, xaxis_tickangle=-35)
    st.plotly_chart(fig25, use_container_width=True)

    # 23. Ratio workers per establishment by type
    st.markdown("<div class='section-header'>⚡ Workforce Intensity by Establishment Type</div>", unsafe_allow_html=True)
    df_types["WF_per_Est"] = df_types["Pakistan_WF"] / df_types["Pakistan_Est"].replace(0, np.nan)
    type_ratio = df_types[["Type","WF_per_Est"]].dropna().sort_values("WF_per_Est", ascending=True)
    fig26 = px.bar(type_ratio, x="WF_per_Est", y="Type", orientation='h',
                   title="Workers per Establishment by Type",
                   color="WF_per_Est", color_continuous_scale="RdYlGn", text_auto=".1f")
    fig26.update_layout(height=600, title_font_size=14, coloraxis_showscale=False)
    st.plotly_chart(fig26, use_container_width=True)

    # 24. Scatter – type level
    fig27 = px.scatter(df_types, x="Pakistan_Est", y="Pakistan_WF",
                       text="Type", title="Establishments vs Workforce – By Type",
                       size="WF_per_Est", color="WF_per_Est",
                       color_continuous_scale="Viridis", size_max=50, log_x=True, log_y=True)
    fig27.update_traces(textposition="top center")
    fig27.update_layout(height=550, title_font_size=14)
    st.plotly_chart(fig27, use_container_width=True)

# ═══════════════════════════════════════
# TAB 5: EMPLOYMENT SIZE
# ═══════════════════════════════════════
with tabs[5]:
    st.markdown("<div class='section-header'>👷 Employment Size Analysis (<10 vs ≥10 Employees)</div>", unsafe_allow_html=True)

    # 25. National: <10 vs >=10 by Sector
    emp_nat = pd.DataFrame({
        "Sector": df_emp_sector["Sector"],
        "< 10 Employees": df_emp_sector["Pak_lt10"],
        "≥ 10 Employees": df_emp_sector["Pak_ge10"],
    })
    emp_nat = emp_nat[emp_nat["Sector"].isin(selected_sectors)]
    emp_melt = emp_nat.melt(id_vars="Sector", var_name="Size", value_name="Establishments")
    fig28 = px.bar(emp_melt, x="Sector", y="Establishments", color="Size",
                   barmode="stack", title="Establishments by Employment Size – National (Sector)",
                   color_discrete_map={"< 10 Employees":"#1565c0","≥ 10 Employees":"#e53935"})
    fig28.update_layout(height=480, xaxis_tickangle=-40, title_font_size=14)
    st.plotly_chart(fig28, use_container_width=True)

    # 26. % share
    emp_nat2 = emp_nat.copy()
    emp_nat2["Total"] = emp_nat2["< 10 Employees"] + emp_nat2["≥ 10 Employees"]
    emp_nat2["Micro %"] = emp_nat2["< 10 Employees"] / emp_nat2["Total"] * 100
    fig29 = px.bar(emp_nat2.sort_values("Micro %"), x="Sector", y="Micro %",
                   title="% Micro Establishments (<10) by Sector",
                   color="Micro %", color_continuous_scale="RdYlGn_r", text_auto=".1f")
    fig29.add_hline(y=95.1, line_dash="dash", line_color="red",
                    annotation_text="National Avg: 95.1%")
    fig29.update_layout(height=450, xaxis_tickangle=-40, title_font_size=14, coloraxis_showscale=False)
    st.plotly_chart(fig29, use_container_width=True)

    # 27. By Province - <10
    st.markdown("<div class='section-header'>📊 Employment Size by Province</div>", unsafe_allow_html=True)
    prov_emp_lt10 = {
        "Province": ["Punjab","KPK","Sindh","Balochistan","ICT"],
        "< 10 Employees": [df_emp_sector[c].sum() for c in ["Pun_lt10","KPK_lt10","Sin_lt10","Bal_lt10","ICT_lt10"]],
        "≥ 10 Employees": [df_emp_sector[c].sum() for c in ["Pun_ge10","KPK_ge10","Sin_ge10","Bal_ge10","ICT_ge10"]],
    }
    prov_emp_df = pd.DataFrame(prov_emp_lt10)
    prov_emp_df = prov_emp_df[prov_emp_df["Province"].isin(selected_provinces)]
    prov_emp_melt = prov_emp_df.melt(id_vars="Province", var_name="Size", value_name="Establishments")
    c1, c2 = st.columns(2)
    with c1:
        fig30 = px.bar(prov_emp_melt, x="Province", y="Establishments", color="Size",
                       barmode="group", title="Employment Size by Province",
                       color_discrete_map={"< 10 Employees":"#1565c0","≥ 10 Employees":"#e53935"},
                       text_auto=".2s")
        fig30.update_layout(title_font_size=14)
        st.plotly_chart(fig30, use_container_width=True)
    with c2:
        fig31 = px.pie(prov_emp_melt[prov_emp_melt["Size"]=="< 10 Employees"],
                       values="Establishments", names="Province",
                       title="Micro Enterprise Share by Province",
                       color="Province", color_discrete_map=PROVINCE_COLORS, hole=0.45)
        fig31.update_layout(title_font_size=14)
        st.plotly_chart(fig31, use_container_width=True)

    # 28. By Type - <10 vs >=10
    st.markdown("<div class='section-header'>🏪 Employment Size by Establishment Type</div>", unsafe_allow_html=True)
    type_emp = pd.DataFrame({
        "Type": df_emp_type["Type"],
        "< 10 Employees": df_emp_type["Pak_lt10"],
        "≥ 10 Employees": df_emp_type["Pak_ge10"],
    })
    type_emp["Total"] = type_emp["< 10 Employees"] + type_emp["≥ 10 Employees"]
    type_emp["Micro %"] = type_emp["< 10 Employees"] / type_emp["Total"] * 100
    type_emp_melt = type_emp.melt(id_vars="Type", value_vars=["< 10 Employees","≥ 10 Employees"],
                                   var_name="Size", value_name="Establishments")
    fig32 = px.bar(type_emp_melt, x="Type", y="Establishments", color="Size",
                   barmode="stack", title="Employment Size by Establishment Type",
                   color_discrete_map={"< 10 Employees":"#1565c0","≥ 10 Employees":"#e53935"})
    fig32.update_layout(height=480, xaxis_tickangle=-40, title_font_size=14)
    st.plotly_chart(fig32, use_container_width=True)

    # 29. Lollipop – Formal vs Informal
    fig33 = go.Figure()
    type_emp_s = type_emp.sort_values("Micro %", ascending=True)
    fig33.add_trace(go.Scatter(x=type_emp_s["Micro %"], y=type_emp_s["Type"],
                               mode='markers+lines', name='Micro %',
                               marker=dict(size=12, color=type_emp_s["Micro %"],
                                           colorscale='RdYlGn_r', showscale=True),
                               line=dict(color='#ccc', width=1)))
    fig33.add_vline(x=95, line_dash="dot", line_color="red", annotation_text="95%")
    fig33.update_layout(title="Micro Enterprise % by Type (Lollipop)", height=600,
                        xaxis_title="% with <10 employees", yaxis_title="", title_font_size=14)
    st.plotly_chart(fig33, use_container_width=True)

    # 30. Province × Sector heatmap – lt10 share
    st.markdown("<div class='section-header'>🌡️ Micro Enterprise % Heatmap – Province × Sector</div>", unsafe_allow_html=True)
    lt10_cols = {"Punjab":("Pun_lt10","Pun_ge10"),"KPK":("KPK_lt10","KPK_ge10"),
                 "Sindh":("Sin_lt10","Sin_ge10"),"Balochistan":("Bal_lt10","Bal_ge10"),"ICT":("ICT_lt10","ICT_ge10")}
    micro_pct = {}
    for prov, (lc, gc) in lt10_cols.items():
        if prov in selected_provinces:
            total = df_emp_sector[lc] + df_emp_sector[gc]
            micro_pct[prov] = (df_emp_sector[lc] / total.replace(0, np.nan) * 100).values
    micro_pct_df = pd.DataFrame(micro_pct, index=df_emp_sector["Sector"])
    micro_pct_df = micro_pct_df[micro_pct_df.index.isin(selected_sectors)]
    fig34 = px.imshow(micro_pct_df.T, aspect="auto", color_continuous_scale="RdYlGn_r",
                      title="Micro Enterprise % Heatmap – Province × Sector",
                      labels=dict(x="Sector",y="Province",color="Micro %"),
                      zmin=0, zmax=100)
    fig34.update_layout(height=300, title_font_size=14, xaxis_tickangle=-30)
    st.plotly_chart(fig34, use_container_width=True)

# ═══════════════════════════════════════
# TAB 6: COMPARISONS & RANKINGS
# ═══════════════════════════════════════
with tabs[6]:
    st.markdown("<div class='section-header'>📊 Cross-Dimensional Comparisons & Rankings</div>", unsafe_allow_html=True)

    # 31. Top 5 provinces per sector – table + bar
    st.markdown("### 🏆 Sector Leadership by Province")
    leader_rows = []
    for s in selected_sectors:
        row = df_sectors.loc[s, ["Punjab","KPK","Sindh","Balochistan","ICT"]]
        leader = row.idxmax()
        leader_rows.append({"Sector": s, "Leading Province": leader, "Count": row.max()})
    leader_df = pd.DataFrame(leader_rows)
    lead_count = leader_df["Leading Province"].value_counts().reset_index()
    lead_count.columns = ["Province", "Sectors Led"]
    fig35 = px.bar(lead_count, x="Province", y="Sectors Led",
                   color="Province", color_discrete_map=PROVINCE_COLORS,
                   title="Number of Sectors Where Each Province Leads",
                   text="Sectors Led")
    fig35.update_layout(showlegend=False, title_font_size=14)
    st.plotly_chart(fig35, use_container_width=True)

    # 32. Rankings table
    st.markdown("### 📋 Full Rankings: Provinces by Total Establishments")
    rank_df = pd.DataFrame({
        "Province": list(province_totals_est.keys()),
        "Establishments": list(province_totals_est.values()),
        "Workforce": list(province_totals_wf.values()),
    })
    rank_df["Workers/Est"] = rank_df["Workforce"] / rank_df["Establishments"]
    rank_df["Est Rank"] = rank_df["Establishments"].rank(ascending=False).astype(int)
    rank_df["WF Rank"] = rank_df["Workforce"].rank(ascending=False).astype(int)
    st.dataframe(rank_df.sort_values("Establishments", ascending=False).set_index("Province"),
                 use_container_width=True)

    # 33. Scatter: Province performance
    fig36 = px.scatter(rank_df[rank_df["Province"]!="Pakistan"], x="Establishments", y="Workforce",
                       text="Province", size="Workers/Est", color="Province",
                       color_discrete_map=PROVINCE_COLORS,
                       title="Province: Establishments vs Workforce", size_max=60)
    fig36.update_traces(textposition="top center")
    fig36.update_layout(height=450, title_font_size=14, showlegend=False)
    st.plotly_chart(fig36, use_container_width=True)

    # 34. Sector rankings
    st.markdown("### 🏭 Top 10 Sectors by Establishments – National")
    top10_est = df_sectors["Pakistan"].nlargest(10).reset_index()
    top10_est.columns = ["Sector","Establishments"]
    fig37 = px.funnel(top10_est.sort_values("Establishments"), x="Establishments", y="Sector",
                      title="Top 10 Sectors by Establishments (Funnel)",
                      color_discrete_sequence=["#1a237e"])
    fig37.update_layout(title_font_size=14)
    st.plotly_chart(fig37, use_container_width=True)

    # 35. Top 10 by Workforce
    st.markdown("### 👷 Top 10 Sectors by Workforce – National")
    top10_wf = df_workforce["Pakistan"].nlargest(10).reset_index()
    top10_wf.columns = ["Sector","Workforce"]
    fig38 = px.funnel(top10_wf.sort_values("Workforce"), x="Workforce", y="Sector",
                      title="Top 10 Sectors by Workforce (Funnel)",
                      color_discrete_sequence=["#1b5e20"])
    fig38.update_layout(title_font_size=14)
    st.plotly_chart(fig38, use_container_width=True)

    # 36. Parallel coordinates – province sector profile
    st.markdown("<div class='section-header'>📐 Parallel Coordinates – Province Sector Profile</div>", unsafe_allow_html=True)
    top6_sectors = df_sectors["Pakistan"].nlargest(6).index.tolist()
    par_data = df_sectors.loc[top6_sectors, ["Punjab","KPK","Sindh","Balochistan","ICT"]].T.reset_index()
    par_data.columns = ["Province"] + top6_sectors
    par_data["Province_Code"] = range(len(par_data))
    dims = [dict(range=[par_data[s].min(), par_data[s].max()],
                 label=s[:20], values=par_data[s]) for s in top6_sectors]
    fig39 = go.Figure(data=go.Parcoords(
        line=dict(color=par_data["Province_Code"], colorscale="Viridis", showscale=False),
        dimensions=dims
    ))
    fig39.update_layout(title="Parallel Coordinates – Province Sector Profile", title_font_size=14)
    st.plotly_chart(fig39, use_container_width=True)

    # 37. Workforce share vs establishment share – bubble
    st.markdown("<div class='section-header'>🔄 Workforce Concentration Index</div>", unsafe_allow_html=True)
    conc_df = pd.DataFrame({
        "Sector": SECTOR_SHORT,
        "Est Share %": df_sectors["Pakistan"].values / df_sectors["Pakistan"].sum() * 100,
        "WF Share %": df_workforce["Pakistan"].values / df_workforce["Pakistan"].sum() * 100,
    })
    conc_df = conc_df[conc_df["Sector"].isin(selected_sectors)]
    conc_df["WF Concentration Index"] = conc_df["WF Share %"] / conc_df["Est Share %"]
    fig40 = px.scatter(conc_df, x="Est Share %", y="WF Share %",
                       size="WF Concentration Index", color="WF Concentration Index",
                       text="Sector", color_continuous_scale="RdYlGn",
                       title="Workforce Concentration Index (bubble=WF%/Est%)",
                       size_max=60, log_x=True)
    fig40.add_shape(type="line", x0=0.001, y0=0.001, x1=100, y1=100,
                    line=dict(color="gray", dash="dash"))
    fig40.update_traces(textposition="top center")
    fig40.update_layout(height=550, title_font_size=14)
    st.plotly_chart(fig40, use_container_width=True)

# ═══════════════════════════════════════
# TAB 7: INSIGHTS & TRENDS
# ═══════════════════════════════════════
with tabs[7]:
    st.markdown("<div class='section-header'>💡 Advanced Insights & Statistical Analysis</div>", unsafe_allow_html=True)

    # 38. Gini-like distribution
    st.markdown("### 📈 Establishment Distribution Inequality (Province Level)")
    gini_df = pd.DataFrame({"Province": prov_list, "Establishments": prov_est})
    gini_df = gini_df.sort_values("Establishments")
    gini_df["Cum Share"] = gini_df["Establishments"].cumsum() / gini_df["Establishments"].sum() * 100
    gini_df["Pop Share"] = range(1, len(gini_df)+1)
    gini_df["Pop Share"] = gini_df["Pop Share"] / len(gini_df) * 100
    fig41 = go.Figure()
    fig41.add_trace(go.Scatter(x=gini_df["Pop Share"], y=gini_df["Cum Share"],
                               mode='lines+markers+text', name='Lorenz Curve',
                               text=gini_df["Province"], textposition='top left',
                               line=dict(color='#1a237e', width=3),
                               marker=dict(size=10)))
    fig41.add_trace(go.Scatter(x=[0,100], y=[0,100], mode='lines', name='Perfect Equality',
                               line=dict(color='gray', dash='dash')))
    fig41.update_layout(title="Lorenz Curve – Establishment Distribution by Province",
                        xaxis_title="Province Share (%)", yaxis_title="Establishment Share (%)",
                        title_font_size=14)
    st.plotly_chart(fig41, use_container_width=True)

    # 39. Sector diversification – Shannon entropy
    st.markdown("### 🧮 Sector Diversification Index by Province (Shannon Entropy)")
    entropy_vals = {}
    for prov in ["Punjab","KPK","Sindh","Balochistan","ICT"]:
        shares = df_sectors[prov] / df_sectors[prov].sum()
        shares = shares[shares > 0]
        entropy_vals[prov] = -np.sum(shares * np.log2(shares))
    ent_df = pd.DataFrame(list(entropy_vals.items()), columns=["Province","Entropy"])
    fig42 = px.bar(ent_df, x="Province", y="Entropy",
                   color="Province", color_discrete_map=PROVINCE_COLORS,
                   title="Shannon Entropy of Sector Distribution by Province",
                   text_auto=".2f")
    fig42.update_layout(showlegend=False, title_font_size=14, yaxis_title="Shannon Entropy (bits)")
    st.plotly_chart(fig42, use_container_width=True)

    # 40. Correlation matrix
    st.markdown("### 🔗 Sector Correlation Matrix (Establishments across Provinces)")
    corr_df = df_sectors[["Punjab","KPK","Sindh","Balochistan","ICT"]].corr()
    fig43 = px.imshow(corr_df, aspect="auto", color_continuous_scale="RdBu",
                      title="Province Sector-Mix Correlation Matrix",
                      zmin=-1, zmax=1, text_auto=".2f")
    fig43.update_layout(title_font_size=14)
    st.plotly_chart(fig43, use_container_width=True)

    # 41. Top types workforce heatmap
    st.markdown("### 🌡️ Top Establishment Types Heatmap – Province × Type")
    top_types = df_types.nlargest(12, "Pakistan_Est")["Type"].tolist()
    wf_map2 = {"Punjab_WF":"Punjab","KPK_WF":"KPK","Sindh_WF":"Sindh","Balochistan_WF":"Balochistan","ICT_WF":"ICT"}
    hm_wf = df_types[df_types["Type"].isin(top_types)][["Type"]+list(wf_map2.keys())].set_index("Type").rename(columns=wf_map2)
    fig44 = px.imshow(hm_wf.T, aspect="auto", color_continuous_scale="YlGnBu",
                      title="Workforce by Top-12 Types and Province",
                      labels=dict(x="Type",y="Province",color="Workforce"))
    fig44.update_layout(height=350, title_font_size=14, xaxis_tickangle=-30)
    st.plotly_chart(fig44, use_container_width=True)

    # 42. Workforce intensity ranking
    st.markdown("### ⚡ Sector Workforce Intensity – Province Comparison")
    intensity_rows = []
    for prov in [p for p in selected_provinces if p != "Pakistan"]:
        for s in selected_sectors:
            est = df_sectors.loc[s, prov]
            wf  = df_workforce.loc[s, prov]
            if est > 0:
                intensity_rows.append({"Province":prov,"Sector":s,"Intensity":wf/est})
    intensity_df = pd.DataFrame(intensity_rows)
    top10_int = intensity_df.nlargest(20, "Intensity")
    fig45 = px.bar(top10_int, x="Intensity", y="Sector", color="Province",
                   orientation='h', barmode="group",
                   color_discrete_map=PROVINCE_COLORS,
                   title="Top 20 Sector-Province Workforce Intensity",
                   text_auto=".1f")
    fig45.update_layout(height=500, title_font_size=14)
    st.plotly_chart(fig45, use_container_width=True)

    # 43. Formal vs informal – donut
    st.markdown("### 🏢 Formal vs Informal Economy")
    total_lt10 = df_emp_sector["Pak_lt10"].sum()
    total_ge10 = df_emp_sector["Pak_ge10"].sum()
    fig46 = px.pie(values=[total_lt10, total_ge10],
                   names=["Micro (<10 emp)","Formal (≥10 emp)"],
                   hole=0.6, title="Formal vs Informal Economy (by Employment Size)",
                   color_discrete_sequence=["#1565c0","#e53935"])
    fig46.update_traces(textinfo='percent+label')
    fig46.update_layout(title_font_size=14)
    st.plotly_chart(fig46, use_container_width=True)

    # 44. Treemap Province × Type
    st.markdown("### 🌳 Treemap – Province × Establishment Type")
    tree2_rows = []
    for prov in [p for p in selected_provinces if p != "Pakistan"]:
        col = f"{prov}_Est" if f"{prov}_Est" in df_types.columns else None
        if col:
            for _, row in df_types.iterrows():
                tree2_rows.append({"Province":prov,"Type":row["Type"],"Establishments":row[col]})
    tree2_df = pd.DataFrame(tree2_rows)
    fig47 = px.treemap(tree2_df, path=["Province","Type"], values="Establishments",
                       title="Treemap – Province → Establishment Type",
                       color="Province", color_discrete_map=PROVINCE_COLORS)
    fig47.update_layout(title_font_size=14)
    st.plotly_chart(fig47, use_container_width=True)

    # 45. Box plot simulation – est distribution by province
    st.markdown("### 📦 Sector Establishment Distribution by Province (Box)")
    box_rows = []
    for prov in [p for p in selected_provinces if p != "Pakistan"]:
        for s in selected_sectors:
            box_rows.append({"Province":prov,"Sector":s,"Establishments":df_sectors.loc[s,prov]})
    box_df = pd.DataFrame(box_rows)
    fig48 = px.box(box_df, x="Province", y="Establishments", color="Province",
                   color_discrete_map=PROVINCE_COLORS,
                   title="Sector Establishment Distribution by Province",
                   log_y=True, points="all")
    fig48.update_layout(showlegend=False, title_font_size=14)
    st.plotly_chart(fig48, use_container_width=True)

    # 46. Violin
    fig49 = px.violin(box_df, x="Province", y="Establishments", color="Province",
                      color_discrete_map=PROVINCE_COLORS,
                      title="Violin Plot – Sector Establishment Distribution by Province",
                      box=True, log_y=True)
    fig49.update_layout(showlegend=False, title_font_size=14)
    st.plotly_chart(fig49, use_container_width=True)

    # 47. Agriculture vs Manufacturing vs Services
    st.markdown("### ⚖️ Economic Structure – Primary vs Secondary vs Tertiary")
    structure_df = pd.DataFrame({
        "Province": ["Punjab","KPK","Sindh","Balochistan","ICT"],
        "Primary (Agri+Mining)": [
            df_sectors.loc["Agriculture","Punjab"]+df_sectors.loc["Mining","Punjab"],
            df_sectors.loc["Agriculture","KPK"]+df_sectors.loc["Mining","KPK"],
            df_sectors.loc["Agriculture","Sindh"]+df_sectors.loc["Mining","Sindh"],
            df_sectors.loc["Agriculture","Balochistan"]+df_sectors.loc["Mining","Balochistan"],
            df_sectors.loc["Agriculture","ICT"]+df_sectors.loc["Mining","ICT"],
        ],
        "Secondary (Mfg+Const)": [
            df_sectors.loc["Manufacturing","Punjab"]+df_sectors.loc["Construction","Punjab"],
            df_sectors.loc["Manufacturing","KPK"]+df_sectors.loc["Construction","KPK"],
            df_sectors.loc["Manufacturing","Sindh"]+df_sectors.loc["Construction","Sindh"],
            df_sectors.loc["Manufacturing","Balochistan"]+df_sectors.loc["Construction","Balochistan"],
            df_sectors.loc["Manufacturing","ICT"]+df_sectors.loc["Construction","ICT"],
        ],
        "Tertiary (Services)": [
            df_sectors.loc["Wholesale & Retail Trade","Punjab"]+df_sectors.loc["Education","Punjab"],
            df_sectors.loc["Wholesale & Retail Trade","KPK"]+df_sectors.loc["Education","KPK"],
            df_sectors.loc["Wholesale & Retail Trade","Sindh"]+df_sectors.loc["Education","Sindh"],
            df_sectors.loc["Wholesale & Retail Trade","Balochistan"]+df_sectors.loc["Education","Balochistan"],
            df_sectors.loc["Wholesale & Retail Trade","ICT"]+df_sectors.loc["Education","ICT"],
        ],
    })
    structure_df = structure_df[structure_df["Province"].isin(selected_provinces)]
    struct_melt = structure_df.melt(id_vars="Province", var_name="Sector Type", value_name="Establishments")
    fig50 = px.bar(struct_melt, x="Province", y="Establishments", color="Sector Type",
                   barmode="stack",
                   title="Economic Structure – Primary vs Secondary vs Tertiary by Province",
                   color_discrete_sequence=["#f57c00","#1565c0","#2e7d32"])
    fig50.update_layout(title_font_size=14)
    st.plotly_chart(fig50, use_container_width=True)

    # 48. Sankey: Province -> Sector Type
    st.markdown("### 🌊 Sankey Flow – Province to Top Sectors")
    top5_s = df_sectors["Pakistan"].nlargest(5).index.tolist()
    sankey_provs = [p for p in selected_provinces if p != "Pakistan"]
    nodes = sankey_provs + top5_s
    source_ids = []
    target_ids = []
    values = []
    for pi, prov in enumerate(sankey_provs):
        for si, sec in enumerate(top5_s):
            source_ids.append(pi)
            target_ids.append(len(sankey_provs) + si)
            values.append(int(df_sectors.loc[sec, prov]))
    fig51 = go.Figure(go.Sankey(
        node=dict(
            pad=15, thickness=20,
            label=nodes,
            color=[PROVINCE_COLORS.get(p,"#999") for p in sankey_provs] + ["#1565c0"]*5
        ),
        link=dict(source=source_ids, target=target_ids, value=values)
    ))
    fig51.update_layout(title="Sankey: Province → Top 5 Sectors (Establishments)", title_font_size=14)
    st.plotly_chart(fig51, use_container_width=True)

    # 49. 3D scatter
    st.markdown("### 🧊 3D Scatter – Province × Sector")
    threed_rows = []
    for pi, prov in enumerate([p for p in selected_provinces if p!="Pakistan"]):
        for si, sec in enumerate(selected_sectors):
            threed_rows.append({
                "Province": prov,
                "Sector": sec,
                "Establishments": df_sectors.loc[sec, prov],
                "Workforce": df_workforce.loc[sec, prov],
                "Province_idx": pi,
                "Sector_idx": si,
            })
    threed_df = pd.DataFrame(threed_rows)
    threed_df = threed_df[(threed_df["Establishments"]>0) & (threed_df["Workforce"]>0)]
    fig52 = px.scatter_3d(threed_df, x="Establishments", y="Workforce",
                          z="Province_idx", color="Province",
                          hover_data=["Sector"],
                          color_discrete_map=PROVINCE_COLORS,
                          title="3D Scatter – Province × Sector (Est. vs Workforce)",
                          log_x=True, log_y=True, opacity=0.75)
    fig52.update_layout(title_font_size=14, height=600)
    st.plotly_chart(fig52, use_container_width=True)

    # 50. Key Insights Panel
    st.markdown("<div class='section-header'>🔑 Key Findings Summary</div>", unsafe_allow_html=True)
    insights = [
        ("📊", "Punjab Dominance", "Punjab holds 61.1% of all establishments (4.36M) and 53.8% of total workforce. Its economic weight is >2x the combined share of Sindh and KPK."),
        ("🏪", "Trade Sector Rules", "Wholesale & Retail Trade accounts for 45.1% of all national establishments (3.22M) making it the single largest employer sector."),
        ("📚", "Education Employs Most", "Education sector employs 5.14M people (20.3% of national workforce) despite having only 326,868 establishments — showing very high workforce intensity."),
        ("🐄", "Agriculture's Hidden Scale", "Cattle Farming alone accounts for 1.11M establishments nationally, primarily in Punjab (843K) — bigger than entire ICT region."),
        ("🕌", "Religious Infrastructure", "Pakistan has 600K+ Mosques, employing 2.06M — larger in count than hospitals, banks, and universities combined."),
        ("🏭", "Manufacturing Hub", "Punjab drives 63.5% of all manufacturing establishments and 62.3% of manufacturing workforce nationally."),
        ("💊", "Healthcare Concentration", "Punjab has 64.8K hospitals vs Balochistan's 5.9K — a 10:1 ratio despite 7:1 population ratio, indicating healthcare inequality."),
        ("🏫", "Schooling Coverage", "242K schools nationally with Punjab leading (123K). The school-to-college ratio is 21:1 nationally."),
        ("🏦", "Banking Penetration", "ICT (Islamabad) has 739 banks with 16K workers — highest bank-worker ratio per establishment, reflecting white-collar concentration."),
        ("📉", "Micro Economy", "95% of all establishments have <10 employees. Even in manufacturing, 94.8% are micro enterprises — indicating a highly informal economy."),
    ]
    for i in range(0, len(insights), 2):
        c1, c2 = st.columns(2)
        for col, (icon, title, txt) in [(c1, insights[i]), (c2, insights[i+1] if i+1 < len(insights) else ("","",""))]:
            if title:
                with col:
                    st.markdown(f"""
                    <div style='background:white;border-radius:12px;padding:16px;
                    box-shadow:0 2px 12px rgba(0,0,0,0.07);
                    border-left:5px solid #1a237e;margin-bottom:10px;'>
                    <div style='font-size:1.5rem;'>{icon}</div>
                    <div style='font-weight:700;color:#1a237e;font-size:1rem;margin:4px 0;'>{title}</div>
                    <div style='font-size:0.85rem;color:#444;line-height:1.5;'>{txt}</div>
                    </div>""", unsafe_allow_html=True)

# ═══════════════════════════════════════
# TAB 8: DISTRICT ANALYSIS
# ═══════════════════════════════════════
with tabs[8]:
    _n_dist = df_dist['District'].nunique() if DIST_LOADED else 0
    st.markdown(f"<div class='section-header'>🗺️ District-Level Analysis – {_n_dist} Districts (4 Provinces + ICT)</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='insight-box' style='margin-bottom:12px;'>
    🏙️ <b>Note:</b> Karachi's 7 administrative districts (Central, East, South, West, Keamari, Korangi, Malir)
    have been merged into a single <b>Karachi</b> district to reflect it as Pakistan's largest economic hub.
    With <b>544,236 establishments</b> and <b>2.84M workforce</b>, Karachi ranks <b>#1 nationally</b> across all districts.
    </div>""", unsafe_allow_html=True)

    if not DIST_LOADED:
        st.error("⚠️ district_data.csv not found. Please ensure it is in the same folder as app.py")
    else:
        # ── District KPI row ──
        total_districts = df_dist['District'].nunique()
        total_est_d = df_dist['Establishments'].sum()
        total_wf_d  = df_dist['Workforce'].sum()
        top_district = df_dist.groupby('District')['Establishments'].sum().idxmax()

        _gap_est = province_totals_est["Pakistan"] - int(total_est_d)
        _gap_wf  = province_totals_wf["Pakistan"] - int(total_wf_d)
        if _gap_est != 0 or _gap_wf != 0:
            st.markdown(f"""
            <div class='insight-box' style='margin-bottom:12px;'>
            ℹ️ <b>Note on totals:</b> District figures sum to <b>{int(total_est_d):,}</b> establishments and
            <b>{int(total_wf_d):,}</b> workforce, versus the national headline of
            <b>{province_totals_est["Pakistan"]:,}</b> and <b>{province_totals_wf["Pakistan"]:,}</b>.
            The difference of {_gap_est:,} establishment(s) and {_gap_wf:,} worker(s) comes from small rounding/classification
            differences between PBS's district-level tables and its provincial summary tables (Balochistan −1, KPK −3).
            </div>""", unsafe_allow_html=True)

        dk1,dk2,dk3,dk4 = st.columns(4)
        for col,val,lbl,cls in [
            (dk1, f"{total_districts}", "Total Districts Covered","metric-card"),
            (dk2, f"{total_est_d:,.0f}", "Total Establishments","metric-card metric-card-green"),
            (dk3, f"{total_wf_d:,.0f}", "Total Workforce","metric-card metric-card-purple"),
            (dk4, top_district, "Top District (Est.)","metric-card metric-card-orange"),
        ]:
            with col:
                st.markdown(f'<div class="{cls}"><div class="value" style="font-size:1.4rem;">{val}</div><div class="label">{lbl}</div></div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Sidebar-like province filter for this tab ──
        dist_prov_sel = st.selectbox("📍 Select Province for District Analysis",
                                      ["All Provinces","Punjab","KPK","Sindh","Balochistan"],
                                      key="dist_prov")

        df_d = df_dist if dist_prov_sel == "All Provinces" else df_dist[df_dist['Province'] == dist_prov_sel]

        # Aggregated by district
        dist_agg = df_d.groupby(['Province','District']).agg(
            Establishments=('Establishments','sum'),
            Workforce=('Workforce','sum')
        ).reset_index()
        dist_agg['WF_per_Est'] = (dist_agg['Workforce'] / dist_agg['Establishments'].replace(0,np.nan)).round(2)
        dist_agg['District_Province'] = dist_agg['District'] + ' (' + dist_agg['Province'] + ')'

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>🏆 Top & Bottom Districts – Establishments</div>", unsafe_allow_html=True)
        c1,c2 = st.columns(2)
        with c1:
            top_n = st.slider("Show Top N Districts", 5, 30, 15, key="top_n_dist")
            top_dist = dist_agg.nlargest(top_n,'Establishments')
            fig_td = px.bar(top_dist, x='Establishments', y='District_Province', orientation='h',
                            color='Province', color_discrete_map=PROVINCE_COLORS,
                            title=f"Top {top_n} Districts by Establishments",
                            text_auto='.2s')
            fig_td.update_layout(height=max(500, top_n*28),
                                 yaxis={'categoryorder':'total ascending', 'automargin': True},
                                 yaxis_title='', title_font_size=14, showlegend=True,
                                 margin=dict(l=180, r=20, t=40, b=40))
            st.plotly_chart(fig_td, use_container_width=True)
        with c2:
            bot_dist = dist_agg.nsmallest(top_n,'Establishments')
            fig_bd = px.bar(bot_dist, x='Establishments', y='District_Province', orientation='h',
                            color='Province', color_discrete_map=PROVINCE_COLORS,
                            title=f"Bottom {top_n} Districts by Establishments",
                            text_auto='.2s')
            fig_bd.update_layout(height=max(500, top_n*28),
                                 yaxis={'categoryorder':'total descending', 'automargin': True},
                                 yaxis_title='', title_font_size=14, showlegend=True,
                                 margin=dict(l=180, r=20, t=40, b=40))
            st.plotly_chart(fig_bd, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>👷 Top & Bottom Districts – Workforce</div>", unsafe_allow_html=True)
        c1,c2 = st.columns(2)
        with c1:
            fig_twf = px.bar(dist_agg.nlargest(top_n,'Workforce'),
                             x='Workforce', y='District_Province', orientation='h',
                             color='Province', color_discrete_map=PROVINCE_COLORS,
                             title=f"Top {top_n} Districts by Workforce", text_auto='.2s')
            fig_twf.update_layout(height=max(500, top_n*28),
                                  yaxis={'categoryorder':'total ascending', 'automargin': True},
                                  yaxis_title='', title_font_size=14,
                                  margin=dict(l=180, r=20, t=40, b=40))
            st.plotly_chart(fig_twf, use_container_width=True)
        with c2:
            fig_bwf = px.bar(dist_agg.nsmallest(top_n,'Workforce'),
                             x='Workforce', y='District_Province', orientation='h',
                             color='Province', color_discrete_map=PROVINCE_COLORS,
                             title=f"Bottom {top_n} Districts by Workforce", text_auto='.2s')
            fig_bwf.update_layout(height=max(500, top_n*28),
                                  yaxis={'categoryorder':'total descending', 'automargin': True},
                                  yaxis_title='', title_font_size=14,
                                  margin=dict(l=180, r=20, t=40, b=40))
            st.plotly_chart(fig_bwf, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>⚡ Workforce Intensity – Workers per Establishment</div>", unsafe_allow_html=True)
        c1,c2 = st.columns(2)
        with c1:
            fig_wfi = px.bar(dist_agg.nlargest(top_n,'WF_per_Est'),
                             x='WF_per_Est', y='District_Province', orientation='h',
                             color='Province', color_discrete_map=PROVINCE_COLORS,
                             title=f"Top {top_n} Districts – Workers per Establishment",
                             text_auto='.1f')
            fig_wfi.update_layout(height=max(500, top_n*28),
                                  yaxis={'categoryorder':'total ascending', 'automargin': True},
                                  yaxis_title='', title_font_size=14,
                                  margin=dict(l=180, r=20, t=40, b=40))
            st.plotly_chart(fig_wfi, use_container_width=True)
        with c2:
            fig_scatter_d = px.scatter(dist_agg, x='Establishments', y='Workforce',
                                       color='Province', hover_name='District',
                                       size='WF_per_Est', size_max=30,
                                       color_discrete_map=PROVINCE_COLORS,
                                       title="Districts – Establishments vs Workforce (bubble=intensity)",
                                       log_x=True, log_y=True)
            fig_scatter_d.update_layout(height=500, title_font_size=14)
            st.plotly_chart(fig_scatter_d, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>🌡️ District Heatmap – Establishments by Unit Type</div>", unsafe_allow_html=True)

        sel_unit_types_d = st.multiselect("Filter Unit Types for Heatmap",
            options=sorted(df_d['Unit_Type'].unique()),
            default=['Shop Retail','School','Hospital','Masjid','Factory','Bank','Hotel'],
            key="unit_hm")

        pivot_hm = df_d[df_d['Unit_Type'].isin(sel_unit_types_d)].pivot_table(
            index='District', columns='Unit_Type', values='Establishments', aggfunc='sum', fill_value=0)

        if len(pivot_hm) > 0:
            fig_hm_d = px.imshow(pivot_hm, aspect='auto', color_continuous_scale='Blues',
                                  title="District × Unit Type Heatmap (Establishments)",
                                  labels=dict(x='Unit Type', y='District', color='Establishments'))
            fig_hm_d.update_layout(height=max(400, len(pivot_hm)*18), title_font_size=14,
                                   xaxis_tickangle=-30)
            st.plotly_chart(fig_hm_d, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>🌡️ Workforce Heatmap – District × Unit Type</div>", unsafe_allow_html=True)
        pivot_wf_hm = df_d[df_d['Unit_Type'].isin(sel_unit_types_d)].pivot_table(
            index='District', columns='Unit_Type', values='Workforce', aggfunc='sum', fill_value=0)
        if len(pivot_wf_hm) > 0:
            fig_hm_wf = px.imshow(pivot_wf_hm, aspect='auto', color_continuous_scale='Greens',
                                   title="District × Unit Type Heatmap (Workforce)",
                                   labels=dict(x='Unit Type', y='District', color='Workforce'))
            fig_hm_wf.update_layout(height=max(400, len(pivot_wf_hm)*18), title_font_size=14,
                                    xaxis_tickangle=-30)
            st.plotly_chart(fig_hm_wf, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>🔍 Single District Deep-Dive</div>", unsafe_allow_html=True)
        all_districts_sorted = sorted(df_d['District'].unique())
        sel_district = st.selectbox("Select a District", all_districts_sorted, key="sel_dist")

        df_one = df_d[df_d['District'] == sel_district].copy()
        df_one = df_one[df_one['Establishments'] > 0].sort_values('Establishments', ascending=False)

        if len(df_one) > 0:
            d_est = df_one['Establishments'].sum()
            d_wf  = df_one['Workforce'].sum()
            d_prov = df_one['Province'].iloc[0]

            col1,col2,col3,col4 = st.columns(4)
            for col,val,lbl in [
                (col1, f"{d_est:,}", "Total Establishments"),
                (col2, f"{d_wf:,}", "Total Workforce"),
                (col3, f"{d_wf/d_est:.1f}" if d_est>0 else "N/A", "Workers / Est."),
                (col4, df_one.nlargest(1,'Establishments')['Unit_Type'].values[0], "Largest Unit Type"),
            ]:
                with col:
                    st.markdown(f"""<div style='background:white;border-radius:10px;padding:14px;
                    text-align:center;box-shadow:0 2px 10px rgba(0,0,0,0.08);
                    border-top:4px solid {PROVINCE_COLORS.get(d_prov,"#333")};'>
                    <div style='font-size:1.4rem;font-weight:800;color:{PROVINCE_COLORS.get(d_prov,"#333")};'>{val}</div>
                    <div style='font-size:0.75rem;color:#666;text-transform:uppercase;letter-spacing:0.8px;'>{lbl}</div>
                    </div>""", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            c1,c2 = st.columns(2)
            with c1:
                fig_one_est = px.bar(df_one, x='Unit_Type', y='Establishments',
                                     title=f"{sel_district} – Establishments by Unit Type",
                                     color='Establishments', color_continuous_scale='Blues',
                                     text_auto='.2s')
                fig_one_est.update_layout(xaxis_tickangle=-35, title_font_size=14,
                                          coloraxis_showscale=False, xaxis_title='')
                st.plotly_chart(fig_one_est, use_container_width=True)
            with c2:
                fig_one_wf = px.bar(df_one, x='Unit_Type', y='Workforce',
                                    title=f"{sel_district} – Workforce by Unit Type",
                                    color='Workforce', color_continuous_scale='Greens',
                                    text_auto='.2s')
                fig_one_wf.update_layout(xaxis_tickangle=-35, title_font_size=14,
                                         coloraxis_showscale=False, xaxis_title='')
                st.plotly_chart(fig_one_wf, use_container_width=True)

            c1,c2 = st.columns(2)
            with c1:
                fig_one_pie = px.pie(df_one, values='Establishments', names='Unit_Type',
                                     title=f"{sel_district} – Establishment Share by Type",
                                     hole=0.45)
                fig_one_pie.update_traces(textposition='inside', textinfo='percent+label')
                fig_one_pie.update_layout(title_font_size=14, showlegend=False)
                st.plotly_chart(fig_one_pie, use_container_width=True)
            with c2:
                fig_one_int = px.bar(df_one.assign(Intensity=df_one['Workforce']/df_one['Establishments'].replace(0,np.nan)).dropna().sort_values('Intensity'),
                                     x='Intensity', y='Unit_Type', orientation='h',
                                     title=f"{sel_district} – Workers per Establishment",
                                     color='Intensity', color_continuous_scale='RdYlGn',
                                     text_auto='.1f')
                fig_one_int.update_layout(title_font_size=14, coloraxis_showscale=False, yaxis_title='')
                st.plotly_chart(fig_one_int, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>🔄 Compare Two Districts</div>", unsafe_allow_html=True)
        cc1,cc2 = st.columns(2)
        with cc1:
            dist_a = st.selectbox("District A", all_districts_sorted, index=0, key="dist_a")
        with cc2:
            dist_b = st.selectbox("District B", all_districts_sorted, index=min(1,len(all_districts_sorted)-1), key="dist_b")

        df_a = df_d[df_d['District']==dist_a][['Unit_Type','Establishments','Workforce']].set_index('Unit_Type')
        df_b = df_d[df_d['District']==dist_b][['Unit_Type','Establishments','Workforce']].set_index('Unit_Type')
        compare_df = df_a.join(df_b, how='outer', lsuffix=f'_{dist_a}', rsuffix=f'_{dist_b}').fillna(0).reset_index()

        fig_cmp = go.Figure()
        fig_cmp.add_trace(go.Bar(name=f'{dist_a} Est.', x=compare_df['Unit_Type'],
                                  y=compare_df[f'Establishments_{dist_a}'],
                                  marker_color=PROVINCE_COLORS.get(
                                      df_d[df_d['District']==dist_a]['Province'].iloc[0] if len(df_d[df_d['District']==dist_a])>0 else 'Punjab','#2196F3')))
        fig_cmp.add_trace(go.Bar(name=f'{dist_b} Est.', x=compare_df['Unit_Type'],
                                  y=compare_df[f'Establishments_{dist_b}'],
                                  marker_color='#FF9800'))
        fig_cmp.update_layout(barmode='group', title=f"District Comparison: {dist_a} vs {dist_b}",
                              xaxis_tickangle=-35, title_font_size=14, height=450)
        st.plotly_chart(fig_cmp, use_container_width=True)

        # WF comparison
        fig_cmp2 = go.Figure()
        fig_cmp2.add_trace(go.Bar(name=f'{dist_a} WF', x=compare_df['Unit_Type'],
                                   y=compare_df[f'Workforce_{dist_a}'], marker_color='#1565c0'))
        fig_cmp2.add_trace(go.Bar(name=f'{dist_b} WF', x=compare_df['Unit_Type'],
                                   y=compare_df[f'Workforce_{dist_b}'], marker_color='#e53935'))
        fig_cmp2.update_layout(barmode='group', title=f"Workforce Comparison: {dist_a} vs {dist_b}",
                               xaxis_tickangle=-35, title_font_size=14, height=450)
        st.plotly_chart(fig_cmp2, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>📊 Unit Type Analysis Across All Districts</div>", unsafe_allow_html=True)
        sel_unit_bar = st.selectbox("Select Unit Type to Compare Across Districts",
                                     sorted(df_d['Unit_Type'].unique()), key="ut_bar")
        df_ut = df_d[df_d['Unit_Type']==sel_unit_bar].copy()
        df_ut = df_ut[df_ut['Establishments']>0].sort_values('Establishments', ascending=False)

        c1,c2 = st.columns(2)
        with c1:
            fig_ut_est = px.bar(df_ut, x='Establishments', y='District', orientation='h',
                                color='Province', color_discrete_map=PROVINCE_COLORS,
                                title=f"{sel_unit_bar} – Establishments by District",
                                text_auto='.2s')
            fig_ut_est.update_layout(height=max(400, len(df_ut)*22),
                                     yaxis={'categoryorder':'total ascending', 'automargin': True},
                                     yaxis_title='', title_font_size=14,
                                     margin=dict(l=160, r=20, t=40, b=40))
            st.plotly_chart(fig_ut_est, use_container_width=True)
        with c2:
            fig_ut_wf = px.bar(df_ut, x='Workforce', y='District', orientation='h',
                               color='Province', color_discrete_map=PROVINCE_COLORS,
                               title=f"{sel_unit_bar} – Workforce by District",
                               text_auto='.2s')
            fig_ut_wf.update_layout(height=max(400, len(df_ut)*22),
                                    yaxis={'categoryorder':'total ascending', 'automargin': True},
                                    yaxis_title='', title_font_size=14,
                                    margin=dict(l=160, r=20, t=40, b=40))
            st.plotly_chart(fig_ut_wf, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>🌳 Treemap – Province → District → Unit Type</div>", unsafe_allow_html=True)
        tree_prov = st.selectbox("Province for Treemap", ["Punjab","KPK","Sindh","Balochistan"], key="tree_prov")
        df_tree = df_dist[df_dist['Province']==tree_prov]
        df_tree = df_tree[df_tree['Establishments']>0]
        fig_tree_d = px.treemap(df_tree, path=['Province','District','Unit_Type'],
                                values='Establishments',
                                title=f"Treemap: {tree_prov} → District → Unit Type",
                                color='Establishments', color_continuous_scale='Blues')
        fig_tree_d.update_layout(title_font_size=14, height=600)
        st.plotly_chart(fig_tree_d, use_container_width=True)

        # Workforce treemap
        fig_tree_wf = px.treemap(df_tree, path=['Province','District','Unit_Type'],
                                  values='Workforce',
                                  title=f"Treemap: {tree_prov} → District → Unit Type (Workforce)",
                                  color='Workforce', color_continuous_scale='Greens')
        fig_tree_wf.update_layout(title_font_size=14, height=600)
        st.plotly_chart(fig_tree_wf, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>🍩 Sunburst – Province → District</div>", unsafe_allow_html=True)
        fig_sun_d = px.sunburst(dist_agg, path=['Province','District'], values='Establishments',
                                 title="Sunburst: Province → District (Establishments)",
                                 color='Province', color_discrete_map=PROVINCE_COLORS)
        fig_sun_d.update_layout(title_font_size=14, height=600)
        st.plotly_chart(fig_sun_d, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>📐 District Ranking Tables</div>", unsafe_allow_html=True)

        # Full summary table
        dist_full = dist_agg.sort_values('Establishments', ascending=False).reset_index(drop=True)
        dist_full.index = dist_full.index + 1
        dist_full['Est. Rank'] = dist_full['Establishments'].rank(ascending=False).astype(int)
        dist_full['WF Rank']   = dist_full['Workforce'].rank(ascending=False).astype(int)
        dist_full['WF/Est']    = dist_full['WF_per_Est'].round(2)
        st.markdown("**📋 All Districts – Full Rankings Table**")
        st.dataframe(
            dist_full[['Province','District','Establishments','Workforce','WF/Est','Est. Rank','WF Rank']]
            .style.background_gradient(subset=['Establishments','Workforce'], cmap='Blues')
                   .background_gradient(subset=['WF/Est'], cmap='RdYlGn'),
            use_container_width=True, height=500
        )

        # Per-province ranking tables
        st.markdown("<div class='section-header'>📋 District Rankings by Province</div>", unsafe_allow_html=True)
        for prov in ["Punjab","KPK","Sindh","Balochistan"]:
            prov_d = dist_agg[dist_agg['Province']==prov].sort_values('Establishments',ascending=False).reset_index(drop=True)
            if len(prov_d) == 0:
                continue
            prov_d.index = prov_d.index + 1
            prov_d['WF/Est'] = prov_d['WF_per_Est'].round(2)
            with st.expander(f"📍 {prov} – {len(prov_d)} Districts", expanded=(prov=="Punjab")):
                # KPI row
                k1,k2,k3 = st.columns(3)
                k1.metric("Total Establishments", f"{prov_d['Establishments'].sum():,}")
                k2.metric("Total Workforce", f"{prov_d['Workforce'].sum():,}")
                k3.metric("Top District", prov_d.iloc[0]['District'])
                st.dataframe(
                    prov_d[['District','Establishments','Workforce','WF/Est']]
                    .style.background_gradient(subset=['Establishments','Workforce'], cmap='Blues')
                           .background_gradient(subset=['WF/Est'], cmap='RdYlGn'),
                    use_container_width=True
                )

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>📊 Unit Type Pivot Table – Districts × Types</div>", unsafe_allow_html=True)
        ut_pivot_prov = st.selectbox("Province for Pivot Table", ["Punjab","KPK","Sindh","Balochistan"], key="piv_prov")
        pivot_full = df_dist[df_dist['Province']==ut_pivot_prov].pivot_table(
            index='District', columns='Unit_Type', values='Establishments', aggfunc='sum', fill_value=0)
        pivot_full['TOTAL'] = pivot_full.sum(axis=1)
        pivot_full = pivot_full.sort_values('TOTAL', ascending=False)
        st.markdown(f"**{ut_pivot_prov} – Establishments by District and Unit Type**")
        st.dataframe(
            pivot_full.style.background_gradient(cmap='Blues', axis=None)
                            .format("{:,.0f}"),
            use_container_width=True, height=450
        )

        # Workforce pivot
        pivot_wf_full = df_dist[df_dist['Province']==ut_pivot_prov].pivot_table(
            index='District', columns='Unit_Type', values='Workforce', aggfunc='sum', fill_value=0)
        pivot_wf_full['TOTAL'] = pivot_wf_full.sum(axis=1)
        pivot_wf_full = pivot_wf_full.sort_values('TOTAL', ascending=False)
        st.markdown(f"**{ut_pivot_prov} – Workforce by District and Unit Type**")
        st.dataframe(
            pivot_wf_full.style.background_gradient(cmap='Greens', axis=None)
                               .format("{:,.0f}"),
            use_container_width=True, height=450
        )

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>📦 Box Plot – District Distribution by Unit Type</div>", unsafe_allow_html=True)
        box_prov = st.selectbox("Province for Box Plot", ["Punjab","KPK","Sindh","Balochistan"], key="box_prov")
        df_box = df_dist[(df_dist['Province']==box_prov) & (df_dist['Establishments']>0)]
        fig_box_d = px.box(df_box, x='Unit_Type', y='Establishments',
                           color='Unit_Type', points='all',
                           hover_data=['District'],
                           title=f"{box_prov} – District Establishment Distribution by Unit Type",
                           log_y=True)
        fig_box_d.update_layout(height=500, xaxis_tickangle=-35, title_font_size=14,
                                showlegend=False, xaxis_title='')
        st.plotly_chart(fig_box_d, use_container_width=True)

        # Violin
        fig_viol = px.violin(df_box, x='Unit_Type', y='Establishments',
                             color='Unit_Type', box=True, points='all',
                             hover_data=['District'],
                             title=f"{box_prov} – Violin: District Distribution by Unit Type",
                             log_y=True)
        fig_viol.update_layout(height=500, xaxis_tickangle=-35, title_font_size=14,
                               showlegend=False, xaxis_title='')
        st.plotly_chart(fig_viol, use_container_width=True)

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>🧮 District Diversity Index (Shannon Entropy)</div>", unsafe_allow_html=True)
        entropy_rows = []
        for (prov, dist), grp in df_d.groupby(['Province','District']):
            total = grp['Establishments'].sum()
            if total > 0:
                shares = grp['Establishments'] / total
                shares = shares[shares > 0]
                entropy = -np.sum(shares * np.log2(shares))
                entropy_rows.append({'Province':prov,'District':dist,'Entropy':round(entropy,3),
                                     'Total_Est':int(total)})
        entropy_df_d = pd.DataFrame(entropy_rows).sort_values('Entropy',ascending=False)
        c1,c2 = st.columns(2)
        with c1:
            fig_ent = px.bar(entropy_df_d.head(25), x='Entropy', y='District',
                             orientation='h', color='Province',
                             color_discrete_map=PROVINCE_COLORS,
                             title="Top 25 Most Diversified Districts (Shannon Entropy)",
                             text_auto='.2f')
            fig_ent.update_layout(height=580, yaxis={'categoryorder':'total ascending', 'automargin': True},
                                  title_font_size=14, yaxis_title='',
                                  margin=dict(l=160, r=20, t=40, b=20))
            st.plotly_chart(fig_ent, use_container_width=True)
        with c2:
            fig_ent2 = px.scatter(entropy_df_d, x='Total_Est', y='Entropy',
                                   color='Province', hover_name='District',
                                   color_discrete_map=PROVINCE_COLORS,
                                   title="District Size vs. Economic Diversity",
                                   log_x=True)
            fig_ent2.update_layout(height=550, title_font_size=14)
            st.plotly_chart(fig_ent2, use_container_width=True)

        # Full entropy table
        st.markdown("**📋 District Diversity Index – Full Table**")
        st.dataframe(
            entropy_df_d.style.background_gradient(subset=['Entropy'], cmap='RdYlGn')
                              .background_gradient(subset=['Total_Est'], cmap='Blues')
                              .format({'Entropy':'{:.3f}','Total_Est':'{:,}'}),
            use_container_width=True, height=400
        )

        # ─────────────────────────────────
        st.markdown("<div class='section-header'>📥 Download District Data</div>", unsafe_allow_html=True)
        c1,c2,c3 = st.columns(3)
        with c1:
            csv_all = dist_agg.to_csv(index=False)
            st.download_button("⬇️ Download Summary CSV", csv_all,
                               "district_summary.csv", "text/csv")
        with c2:
            csv_detail = df_d.to_csv(index=False)
            st.download_button("⬇️ Download Full Detail CSV", csv_detail,
                               "district_detail.csv", "text/csv")
        with c3:
            csv_entropy = entropy_df_d.to_csv(index=False)
            st.download_button("⬇️ Download Diversity Index CSV", csv_entropy,
                               "district_diversity.csv", "text/csv")


# ═══════════════════════════════════════
# TAB 9: MAPS
# ═══════════════════════════════════════
with tabs[1]:
    st.markdown("<div class='section-header'>🗺️ Interactive Maps – Pakistan Economic Census 2023</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='insight-box' style='margin-bottom:12px;'>
    🏙️ <b>Karachi</b> is shown as a single merged district — ranking <b>#1 nationally</b>
    with 544,236 establishments and 2.84M workforce.
    </div>""", unsafe_allow_html=True)

    if not DIST_LOADED:
        st.error("⚠️ district_data.csv not found.")
    else:
        import os, json as _json

        # ── Load GeoJSON files ──
        @st.cache_data
        def load_geojsons():
            prov_gj = dist_gj = None
            for bp in [BASE_DIR + os.sep, ""]:
                try:
                    with open(bp + "pakistan_provinces.geojson") as f:
                        prov_gj = _json.load(f)
                    with open(bp + "pakistan_districts.geojson") as f:
                        dist_gj = _json.load(f)
                    break
                except (FileNotFoundError, NameError):
                    continue
            return prov_gj, dist_gj

        @st.cache_data
        def load_centroids():
            for path in [os.path.join(BASE_DIR, "district_centroids.csv"), "district_centroids.csv"]:
                if os.path.exists(path):
                    return pd.read_csv(path)
            return pd.DataFrame()

        prov_geojson, dist_geojson = load_geojsons()
        df_cent = load_centroids()

        # ── Shared constants ──
        # Maps are drawn from our own GeoJSON on a plain geo canvas (no Carto/Mapbox
        # tiles), so they never need an API key and show no watermarks.
        MAP_GEO = dict(
            fitbounds="locations", visible=False, projection_type="mercator",
            bgcolor='#0e1117',
        )
        PROV_CENTROIDS = {
            "Punjab": (73.10, 31.00), "KPK": (71.00, 34.00),
            "Sindh": (68.50, 26.00), "Balochistan": (66.50, 28.00), "ICT": (73.05, 33.72),
        }
        PROV_EST = {"Punjab": 4364293, "KPK": 1004235, "Sindh": 1385170, "Balochistan": 303089, "ICT": 86154}
        PROV_WF  = {"Punjab": 13645277, "KPK": 3981466, "Sindh": 5713319, "Balochistan": 1382545, "ICT": 621514}

        # ── Build data frames ──
        prov_map_df = pd.DataFrame([
            {"Province": p, "Lon": c[0], "Lat": c[1],
             "Establishments": PROV_EST[p], "Workforce": PROV_WF[p],
             "WpE": round(PROV_WF[p] / PROV_EST[p], 2)}
            for p, c in PROV_CENTROIDS.items()
        ])

        dist_agg_map = df_dist.groupby(['Province', 'District']).agg(
            Establishments=('Establishments', 'sum'),
            Workforce=('Workforce', 'sum')
        ).reset_index()
        dist_agg_map['WpE'] = (dist_agg_map['Workforce'] / dist_agg_map['Establishments'].replace(0, np.nan)).round(2)
        if len(df_cent) > 0:
            dist_agg_map = dist_agg_map.merge(df_cent, on='District', how='left')

        # ── Map controls ──
        st.markdown("<br>", unsafe_allow_html=True)
        ctrl1, ctrl2, ctrl3 = st.columns([2, 2, 2])
        with ctrl1:
            map_metric = st.radio(
                "📊 Metric", ["Establishments", "Workforce", "Workers per Establishment"],
                horizontal=False, key="map_metric"
            )
        with ctrl2:
            map_view = st.radio(
                "🗺️ Map Type",
                ["Choropleth – Province", "Choropleth – District", "Bubble Map"],
                horizontal=False, key="map_view"
            )
        with ctrl3:
            map_color = st.selectbox(
                "🎨 Color Scale",
                ["Reds", "Blues", "Greens", "Oranges", "Purples", "RdYlGn", "Viridis", "Plasma", "YlOrRd", "Hot"],
                index=0, key="map_color"
            )

        metric_col   = {"Establishments": "Establishments", "Workforce": "Workforce",
                        "Workers per Establishment": "WpE"}[map_metric]
        metric_label = map_metric

        # ═══════════════════════════════════════════════════════════════
        # MAP TYPE 1: CHOROPLETH – PROVINCE
        # ═══════════════════════════════════════════════════════════════
        if map_view == "Choropleth – Province":
            st.markdown("<div class='section-header'>🗺️ Pakistan – Province Choropleth Map</div>",
                        unsafe_allow_html=True)

            if prov_geojson is None:
                st.error("⚠️ pakistan_provinces.geojson not found. Keep it in the same folder as eco_census.py.")
            else:
                # Label positions come from the dissolved province polygons
                prov_centroids_real = {
                    f['id']: (f['properties'].get('label_lon'), f['properties'].get('label_lat'))
                    for f in prov_geojson['features']
                    if f['properties'].get('label_lon') is not None
                }

                fig_cp = go.Figure()

                # Choropleth fill — one z value per province, matched by feature id
                fig_cp.add_trace(go.Choropleth(
                    geojson=prov_geojson,
                    locations=prov_map_df['Province'],
                    z=prov_map_df[metric_col],
                    colorscale=map_color,
                    featureidkey="id",
                    marker_line_width=1.5,
                    marker_line_color='white',
                    colorbar=dict(title=dict(text=metric_label, font=dict(size=12)),
                                  thickness=16, len=0.65, tickformat=",", x=1.01),
                    text=prov_map_df['Province'],
                    customdata=np.stack([
                        prov_map_df['Establishments'],
                        prov_map_df['Workforce'],
                        prov_map_df['WpE']
                    ], axis=-1),
                    hovertemplate=(
                        "%{text}<br>"
                        "Establishments: %{customdata[0]:,.0f}<br>"
                        "Workforce: %{customdata[1]:,.0f}<br>"
                        "Workers/Est: %{customdata[2]:.2f}"
                        "<extra></extra>"
                    ),
                    showscale=True,
                ))

                # Plain text labels
                for _, row in prov_map_df.iterrows():
                    prov = row['Province']
                    val = row[metric_col]
                    val_str = f"{val/1e6:.1f}M" if val >= 1e6 else f"{val/1e3:.0f}K"
                    clon, clat = prov_centroids_real.get(prov, (row['Lon'], row['Lat']))
                    fig_cp.add_trace(go.Scattergeo(
                        lon=[clon], lat=[clat],
                        mode='markers+text',
                        marker=dict(size=6, color='white', opacity=0.9),
                        text=[f"{prov}: {val_str}"],
                        textposition='top right',
                        textfont=dict(size=11, color='white'),
                        hoverinfo='skip',
                        showlegend=False,
                    ))

                fig_cp.update_geos(**MAP_GEO)
                fig_cp.update_layout(
                    height=600,
                    margin=dict(l=0, r=0, t=5, b=0),
                    paper_bgcolor='#0e1117',
                )
                st.plotly_chart(fig_cp, use_container_width=True)

                # Province stat cards
                pcols = st.columns(5)
                for col_o, (_, row) in zip(pcols, prov_map_df.iterrows()):
                    prov  = row['Province']
                    val   = row[metric_col]
                    color = PROVINCE_COLORS.get(prov, '#333')
                    val_str = f"{val/1e6:.2f}M" if val >= 1e6 else f"{val:,.0f}"
                    share = val / prov_map_df[metric_col].sum() * 100
                    with col_o:
                        st.markdown(f"""
                        <div style='background:white;border-radius:10px;padding:12px 8px;
                        text-align:center;box-shadow:0 2px 12px rgba(0,0,0,0.08);
                        border-top:4px solid {color};'>
                        <div style='font-weight:800;font-size:0.9rem;color:{color};'>{prov}</div>
                        <div style='font-size:1.2rem;font-weight:900;color:#111;margin:4px 0;'>{val_str}</div>
                        <div style='font-size:0.68rem;color:#888;'>{metric_label}</div>
                        <div style='font-size:0.76rem;color:{color};font-weight:700;'>{share:.1f}% national</div>
                        </div>""", unsafe_allow_html=True)

        # ═══════════════════════════════════════════════════════════════
        # MAP TYPE 2: CHOROPLETH – DISTRICT
        # ═══════════════════════════════════════════════════════════════
        elif map_view == "Choropleth – District":
            st.markdown(f"<div class='section-header'>🗺️ Pakistan – District Choropleth Map ({df_dist['District'].nunique()} Districts)</div>",
                        unsafe_allow_html=True)

            choro_prov = st.selectbox(
                "Filter by Province", ["All Pakistan", "Punjab", "KPK", "Sindh", "Balochistan", "ICT"],
                key="choro_prov"
            )

            if dist_geojson is None:
                st.error("⚠️ pakistan_districts.geojson not found. Keep it in the same folder as eco_census.py.")
            elif len(df_cent) == 0:
                st.error("⚠️ district_centroids.csv not found.")
            else:
                if choro_prov == "All Pakistan":
                    plot_data = dist_agg_map.copy()
                    zoom_lvl, center = 4.2, dict(lon=68.5, lat=29.5)
                    map_ht = 660
                else:
                    plot_data = dist_agg_map[dist_agg_map['Province'] == choro_prov].copy()
                    _zoom = {"ICT": 8.0, "Punjab": 5.8, "KPK": 5.8, "Sindh": 5.5, "Balochistan": 5.0}
                    _ctr  = {"Punjab": dict(lon=72.5, lat=31.0), "KPK": dict(lon=71.8, lat=34.2),
                             "Sindh": dict(lon=68.8, lat=26.2), "Balochistan": dict(lon=65.5, lat=28.0)}
                    zoom_lvl = _zoom.get(choro_prov, 5.5)
                    center   = _ctr.get(choro_prov, dict(lon=68.5, lat=29.5))
                    map_ht   = 580

                plot_data = plot_data.dropna(subset=[metric_col])

                fig_cd = go.Figure()
                fig_cd.add_trace(go.Choropleth(
                    geojson=dist_geojson,
                    locations=plot_data['District'],
                    z=plot_data[metric_col],
                    colorscale=map_color,
                    featureidkey="id",
                    marker_line_width=1,
                    marker_line_color='rgba(255,255,255,0.5)',
                    colorbar=dict(title=dict(text=metric_label, font=dict(size=12)),
                                  thickness=16, len=0.7, tickformat=",", x=1.01),
                    text=plot_data['District'],
                    customdata=np.stack([
                        plot_data['Province'],
                        plot_data['Establishments'],
                        plot_data['Workforce'],
                        plot_data['WpE'].fillna(0)
                    ], axis=-1),
                    hovertemplate=(
                        "%{text} (%{customdata[0]})<br>"
                        "Establishments: %{customdata[1]:,.0f}<br>"
                        "Workforce: %{customdata[2]:,.0f}<br>"
                        "Workers/Est: %{customdata[3]:.2f}"
                        "<extra></extra>"
                    ),
                ))

                fig_cd.update_geos(**MAP_GEO)
                fig_cd.update_layout(
                    height=map_ht,
                    margin=dict(l=0, r=0, t=5, b=0),
                    paper_bgcolor='#0e1117',
                )
                st.plotly_chart(fig_cd, use_container_width=True)

                # Ranking table
                st.markdown(f"**🏆 Top 15 Districts – {metric_label}** ({choro_prov})")
                top15 = plot_data.nlargest(15, metric_col)[['Province', 'District', metric_col]].reset_index(drop=True)
                top15.index += 1
                top15[metric_col] = top15[metric_col].apply(
                    lambda x: f"{x:,.0f}" if metric_label != "Workers per Establishment" else f"{x:.2f}")
                top15.columns = ['Province', 'District', metric_label]
                st.dataframe(
                    top15.style.apply(
                        lambda col: [f'background-color: {"#dbeafe" if i % 2 == 0 else "white"}' for i in range(len(col))],
                        axis=0),
                    use_container_width=True
                )

        # ═══════════════════════════════════════════════════════════════
        # MAP TYPE 3: BUBBLE MAP
        # ═══════════════════════════════════════════════════════════════
        else:  # Bubble Map
            color_scale = {"Establishments": "Blues", "Workforce": "Greens",
                           "Workers per Establishment": "RdYlGn"}[map_metric]

            # ── Province bubble map ──
            st.markdown("<div class='section-header'>🗺️ Pakistan – Province Bubble Map</div>",
                        unsafe_allow_html=True)

            fig_pb = go.Figure()
            fig_pb.add_trace(go.Scattergeo(
                lon=[61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,75,74,73,72,71,70,70,
                     71,72,73,74,74,73,72,71,70,69,68,67,66,65,64,63,62,61,61],
                lat=[25,24,25,26,27,28,29,30,31,32,33,34,35,36,37,37,36,35,36,36,35,35,
                     36,35,34,33,32,31,30,29,28,27,26,25,24,24,25,26,27,28,29,25],
                mode='lines', line=dict(color='#999', width=0.5),
                showlegend=False, hoverinfo='none',
            ))
            for _, row in prov_map_df.iterrows():
                max_val = prov_map_df[metric_col].max()
                bsz = max(8, (row[metric_col] / max_val) * 60)
                fig_pb.add_trace(go.Scattergeo(
                    lon=[row['Lon']], lat=[row['Lat']],
                    text=[f"<b>{row['Province']}</b><br>Establishments: {row['Establishments']:,}<br>"
                          f"Workforce: {row['Workforce']:,}<br>Workers/Est: {row['WpE']:.2f}"],
                    hovertemplate='%{text}<extra></extra>',
                    mode='markers+text', textposition='top center',
                    textfont=dict(size=11, color='#111'),
                    marker=dict(size=bsz, color=PROVINCE_COLORS.get(row['Province'], '#333'),
                                opacity=0.85, line=dict(color='white', width=2), sizemode='diameter'),
                    name=row['Province'], showlegend=True,
                ))
            fig_pb.update_layout(
                title=f"Pakistan – Province Bubble Map ({metric_label})",
                title_font_size=14, height=580,
                geo=dict(visible=True, resolution=50, showcountries=True, countrycolor='#888',
                         showland=True, landcolor='#eef2e6', showocean=True, oceancolor='#cde8f5',
                         lonaxis=dict(range=[60.5, 77.5]), lataxis=dict(range=[23.0, 37.5])),
                legend=dict(orientation='h', yanchor='bottom', y=-0.08, xanchor='center', x=0.5),
                margin=dict(l=0, r=0, t=45, b=40), paper_bgcolor='#f8fafc',
            )
            st.plotly_chart(fig_pb, use_container_width=True)

            # ── District bubble map ──
            st.markdown(f"<div class='section-header'>🗺️ Pakistan – District Bubble Map ({df_dist['District'].nunique()} Districts)</div>",
                        unsafe_allow_html=True)

            map_unit_filter = st.selectbox(
                "Filter by Unit Type", ["All Types"] + sorted(df_dist['Unit_Type'].unique()),
                key="map_unit_bubble"
            )

            if map_unit_filter == "All Types":
                dist_map_data = dist_agg_map.copy()
            else:
                dist_map_data = df_dist[df_dist['Unit_Type'] == map_unit_filter].groupby(
                    ['Province', 'District']).agg(
                    Establishments=('Establishments', 'sum'),
                    Workforce=('Workforce', 'sum')
                ).reset_index()
                dist_map_data['WpE'] = (dist_map_data['Workforce'] / dist_map_data['Establishments'].replace(0, np.nan)).round(2)
                if len(df_cent) > 0:
                    dist_map_data = dist_map_data.merge(df_cent, on='District', how='left')

            dist_map_data = dist_map_data.dropna(subset=['Lat', 'Lon'])
            max_v = dist_map_data[metric_col].max() if len(dist_map_data) > 0 else 1
            dist_map_data['bsz'] = dist_map_data[metric_col].apply(
                lambda x: max(4, (x / max_v) * 45) if max_v > 0 else 4)

            fig_db = go.Figure()
            for prov in ["Punjab", "KPK", "Sindh", "Balochistan", "ICT"]:
                sub = dist_map_data[dist_map_data['Province'] == prov]
                if len(sub) == 0:
                    continue
                fig_db.add_trace(go.Scattergeo(
                    lon=sub['Lon'].tolist(), lat=sub['Lat'].tolist(),
                    text=[
                        f"<b>{r['District']}</b> ({r['Province']})<br>"
                        f"🏪 Est: {int(r['Establishments']):,}<br>"
                        f"👷 WF: {int(r['Workforce']):,}<br>"
                        f"⚡ WpE: {r['WpE']:.2f}"
                        for _, r in sub.iterrows()
                    ],
                    hovertemplate='%{text}<extra></extra>',
                    mode='markers',
                    marker=dict(size=sub['bsz'].tolist(), color=PROVINCE_COLORS.get(prov, '#333'),
                                opacity=0.75, line=dict(color='white', width=1), sizemode='diameter'),
                    name=prov, showlegend=True,
                ))
            fig_db.update_layout(
                title=f"{df_dist['District'].nunique()} Districts – {metric_label} ({map_unit_filter})",
                title_font_size=14, height=640,
                geo=dict(visible=True, resolution=50, showcountries=True, countrycolor='#888',
                         showland=True, landcolor='#eef2e6', showocean=True, oceancolor='#cde8f5',
                         lonaxis=dict(range=[60.5, 77.5]), lataxis=dict(range=[23.0, 37.5])),
                legend=dict(orientation='h', yanchor='bottom', y=-0.08, xanchor='center', x=0.5),
                margin=dict(l=0, r=0, t=45, b=40), paper_bgcolor='#f8fafc',
            )
            st.plotly_chart(fig_db, use_container_width=True)

            # ── Province zoom map ──
            st.markdown("<div class='section-header'>🔍 Province Zoom Map</div>", unsafe_allow_html=True)
            zoom_prov = st.selectbox("Select Province", ["Punjab", "KPK", "Sindh", "Balochistan"],
                                     key="zoom_prov")
            PROV_BOUNDS = {
                "Punjab":      dict(lon=[69.8, 75.5], lat=[27.5, 34.0]),
                "KPK":         dict(lon=[69.0, 74.5], lat=[31.5, 37.5]),
                "Sindh":       dict(lon=[66.5, 72.0], lat=[23.5, 29.0]),
                "Balochistan": dict(lon=[60.5, 71.0], lat=[24.0, 32.5]),
            }
            zoom_data = dist_agg_map[dist_agg_map['Province'] == zoom_prov].dropna(subset=['Lat', 'Lon']).copy()
            max_z = zoom_data[metric_col].max() if len(zoom_data) > 0 else 1
            zoom_data['bsz'] = zoom_data[metric_col].apply(lambda x: max(6, (x / max_z) * 55) if max_z > 0 else 6)

            col1, col2 = st.columns([2, 1])
            with col1:
                bounds = PROV_BOUNDS[zoom_prov]
                fig_zoom = go.Figure()
                fig_zoom.add_trace(go.Scattergeo(
                    lon=zoom_data['Lon'].tolist(), lat=zoom_data['Lat'].tolist(),
                    text=[f"<b>{r['District']}</b><br>📦 {int(r['Establishments']):,} Est<br>"
                          f"👷 {int(r['Workforce']):,} WF<br>⚡ {r['WpE']:.2f} WpE"
                          for _, r in zoom_data.iterrows()],
                    hovertemplate='%{text}<extra></extra>',
                    mode='markers+text', textposition='top center',
                    textfont=dict(size=8, color='#222'),
                    marker=dict(size=zoom_data['bsz'].tolist(),
                                color=zoom_data[metric_col].tolist(),
                                colorscale=color_scale, showscale=True,
                                colorbar=dict(title=metric_label, thickness=12, len=0.7),
                                opacity=0.85, line=dict(color='white', width=1.5),
                                sizemode='diameter'),
                    showlegend=False,
                ))
                fig_zoom.update_layout(
                    title=f"{zoom_prov} Districts – {metric_label}", title_font_size=13, height=520,
                    geo=dict(visible=True, resolution=50, showcountries=True, countrycolor='#888',
                             showland=True, landcolor='#eef2e6', showocean=True, oceancolor='#cde8f5',
                             lonaxis=dict(range=bounds['lon']), lataxis=dict(range=bounds['lat'])),
                    margin=dict(l=0, r=0, t=40, b=10), paper_bgcolor='#f8fafc',
                )
                st.plotly_chart(fig_zoom, use_container_width=True)
            with col2:
                st.markdown(f"**📋 {zoom_prov} Ranked**")
                ranked = zoom_data[['District', metric_col]].sort_values(metric_col, ascending=False).reset_index(drop=True)
                ranked.index += 1
                ranked.columns = ['District', metric_label]
                ranked[metric_label] = ranked[metric_label].apply(
                    lambda x: f"{x:,.0f}" if metric_label != "Workers per Establishment" else f"{x:.2f}")
                st.dataframe(ranked.style.apply(
                    lambda col: [f'background-color: {"#dbeafe" if i % 2 == 0 else "white"}' for i in range(len(col))],
                    axis=0), use_container_width=True, height=500)

            # ── Hotspot unit type map ──
            st.markdown("<div class='section-header'>🌡️ Unit Type Hotspot Map</div>", unsafe_allow_html=True)
            unit_types_sorted = sorted(df_dist['Unit_Type'].unique())
            default_idx = unit_types_sorted.index('Shop Retail') if 'Shop Retail' in unit_types_sorted else 0
            hotspot_unit   = st.selectbox("Select Unit Type", unit_types_sorted, index=default_idx, key="hotspot_unit")
            hotspot_metric = st.radio("Metric", ["Establishments", "Workforce"], horizontal=True, key="hotspot_met")

            hs_data = df_dist[df_dist['Unit_Type'] == hotspot_unit].groupby(
                ['Province', 'District']).agg(
                Establishments=('Establishments', 'sum'),
                Workforce=('Workforce', 'sum')
            ).reset_index()
            if len(df_cent) > 0:
                hs_data = hs_data.merge(df_cent, on='District', how='left').dropna(subset=['Lat', 'Lon'])

            hs_max = hs_data[hotspot_metric].max() if len(hs_data) > 0 else 1
            hs_data['bsz'] = hs_data[hotspot_metric].apply(lambda x: max(5, (x / hs_max) * 55) if hs_max > 0 else 5)

            fig_hs = go.Figure()
            for prov in ["Punjab", "KPK", "Sindh", "Balochistan", "ICT"]:
                sub = hs_data[hs_data['Province'] == prov]
                if len(sub) == 0:
                    continue
                fig_hs.add_trace(go.Scattergeo(
                    lon=sub['Lon'].tolist(), lat=sub['Lat'].tolist(),
                    text=[f"<b>{r['District']}</b> ({r['Province']})<br>{hotspot_unit}: {int(r[hotspot_metric]):,}"
                          for _, r in sub.iterrows()],
                    hovertemplate='%{text}<extra></extra>',
                    mode='markers',
                    marker=dict(size=sub['bsz'].tolist(), color=PROVINCE_COLORS.get(prov, '#333'),
                                opacity=0.8, line=dict(color='white', width=1), sizemode='diameter'),
                    name=prov, showlegend=True,
                ))
            fig_hs.update_layout(
                title=f"Hotspot: {hotspot_unit} – {hotspot_metric}", title_font_size=14, height=580,
                geo=dict(visible=True, resolution=50, showcountries=True, countrycolor='#888',
                         showland=True, landcolor='#eef2e6', showocean=True, oceancolor='#cde8f5',
                         lonaxis=dict(range=[60.5, 77.5]), lataxis=dict(range=[23.0, 37.5])),
                legend=dict(orientation='h', yanchor='bottom', y=-0.08, xanchor='center', x=0.5),
                margin=dict(l=0, r=0, t=45, b=40), paper_bgcolor='#f8fafc',
            )
            st.plotly_chart(fig_hs, use_container_width=True)

            # Top 20 hotspot table
            st.markdown(f"**🏆 Top 20 Districts – {hotspot_unit} ({hotspot_metric})**")
            top_hs = hs_data[['Province', 'District', hotspot_metric]].nlargest(20, hotspot_metric).reset_index(drop=True)
            top_hs.index += 1
            top_hs[hotspot_metric] = top_hs[hotspot_metric].apply(lambda x: f"{int(x):,}")
            st.dataframe(top_hs.style.apply(
                lambda col: [f'background-color: {"#dbeafe" if i % 2 == 0 else "white"}' for i in range(len(col))],
                axis=0), use_container_width=True)

            # Summary stat cards
            st.markdown("<div class='section-header'>📊 Province Summary</div>", unsafe_allow_html=True)
            c1, c2, c3, c4 = st.columns(4)
            for col_o, prov in zip([c1, c2, c3, c4], ["Punjab", "KPK", "Sindh", "Balochistan"]):
                sub = dist_agg_map[dist_agg_map['Province'] == prov]
                top_d = sub.nlargest(1, 'Establishments')['District'].values[0] if len(sub) > 0 else 'N/A'
                with col_o:
                    st.markdown(f"""
                    <div style='background:white;border-radius:10px;padding:14px;
                    box-shadow:0 2px 10px rgba(0,0,0,0.07);
                    border-top:5px solid {PROVINCE_COLORS[prov]};'>
                    <div style='font-weight:800;color:{PROVINCE_COLORS[prov]};font-size:1rem;'>{prov}</div>
                    <div style='font-size:0.78rem;color:#555;margin-top:6px;line-height:1.8;'>
                    🏙️ <b>{sub['District'].nunique()}</b> Districts<br>
                    🏪 <b>{int(sub['Establishments'].sum()):,}</b> Est.<br>
                    👷 <b>{int(sub['Workforce'].sum()):,}</b> WF<br>
                    🏆 <b>{top_d}</b>
                    </div></div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='insight-box' style='margin-top:16px;'>
        💡 <b>Map Tips:</b> Select <b>Choropleth – Province</b> or <b>Choropleth – District</b> for filled colour maps on a dark basemap.
        Switch to <b>Bubble Map</b> for proportional bubbles. Change <b>Metric</b> and <b>Color Scale</b> to explore different dimensions.
        Hover any region or bubble for full stats.
        </div>""", unsafe_allow_html=True)

with tabs[9]:
    st.markdown("<div class='section-header'>📋 Raw Data Explorer</div>", unsafe_allow_html=True)

    data_choice = st.selectbox("Select Dataset", [
        "National Sector Summary (Table 1)",
        "Punjab Sector Data (Table 2)",
        "KPK Sector Data (Table 3)",
        "Sindh Sector Data (Table 4)",
        "Balochistan Sector Data (Table 5)",
        "ICT Sector Data (Table 6)",
        "Establishment Types (Table 7)",
        "Employment Size by Sector (Table 8)",
        "Employment Size by Type (Table 9)",
        "Combined Province × Sector – Establishments",
        "Combined Province × Sector – Workforce",
    ])

    def show_df(df_):
        st.dataframe(df_.style.background_gradient(cmap="Blues", axis=None), use_container_width=True)

    if data_choice == "National Sector Summary (Table 1)":
        t1 = pd.DataFrame({"Sector": SECTOR_SHORT,
                            "Establishments": df_sectors["Pakistan"].values,
                            "Workforce": df_workforce["Pakistan"].values})
        t1["Workers/Est"] = (t1["Workforce"]/t1["Establishments"]).round(2)
        t1["Est Share %"] = (t1["Establishments"]/t1["Establishments"].sum()*100).round(2)
        t1["WF Share %"] = (t1["Workforce"]/t1["Workforce"].sum()*100).round(2)
        show_df(t1.set_index("Sector"))

    elif data_choice == "Establishment Types (Table 7)":
        show_df(df_types.set_index("Type"))

    elif data_choice == "Employment Size by Sector (Table 8)":
        show_df(df_emp_sector.set_index("Sector"))

    elif data_choice == "Employment Size by Type (Table 9)":
        show_df(df_emp_type.set_index("Type"))

    elif data_choice == "Combined Province × Sector – Establishments":
        show_df(df_sectors)

    elif data_choice == "Combined Province × Sector – Workforce":
        show_df(df_workforce)

    else:
        prov_map = {
            "Punjab Sector Data (Table 2)": "Punjab",
            "KPK Sector Data (Table 3)": "KPK",
            "Sindh Sector Data (Table 4)": "Sindh",
            "Balochistan Sector Data (Table 5)": "Balochistan",
            "ICT Sector Data (Table 6)": "ICT",
        }
        if data_choice in prov_map:
            prov = prov_map[data_choice]
            t = pd.DataFrame({
                "Sector": SECTOR_SHORT,
                "Establishments": df_sectors[prov].values,
                "Workforce": df_workforce[prov].values
            })
            t["Workers/Est"] = (t["Workforce"]/t["Establishments"].replace(0,np.nan)).round(2)
            show_df(t.set_index("Sector"))

    st.markdown("---")
    st.markdown("""
    <div class="gallup-footer">
        <img src="https://www.gallup.com.pk/Logo.png" alt="Gallup Pakistan">
        <div class="gf-text">
            <b>Pakistan Economic Census 2023</b> &nbsp;·&nbsp; Pakistan Bureau of Statistics (PBS)<br>
            Data covers 7.1M+ establishments · 21 PSIC sectors · 5 Provinces + ICT<br>
            Dashboard built with Streamlit &amp; Plotly
        </div>
        <div class="gf-right">
            Analysed &amp; Visualised by<br>
            <b style="color:white;font-size:0.8rem;">Gallup Pakistan</b><br>
            <a href="https://www.gallup.com.pk" target="_blank"
               style="color:#ffd700;text-decoration:none;">www.gallup.com.pk</a>
        </div>
    </div>
    """, unsafe_allow_html=True)