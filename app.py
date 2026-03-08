import json
import math

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="Pile Spiral Rebar Calculator",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');

html, body { background:#1C1C1E !important; }
*, [class*="css"] { font-family:'IBM Plex Sans KR',sans-serif !important; }
.stApp,[data-testid="stAppViewContainer"],.main { background:#1C1C1E !important; }
.block-container { padding:1rem 1.25rem 2rem !important; max-width:100% !important; }

section[data-testid="stSidebar"] {
    background:#141416 !important;
    border-right:1px solid #2C2C2E !important;
    min-width:270px !important;
    max-width:500px !important;
    resize:horizontal !important;
    overflow:auto !important;
}
section[data-testid="stSidebar"] > div { padding:0.75rem 0.85rem !important; }
section[data-testid="stSidebar"] label { color:#8E8E93 !important; font-size:11px !important; font-weight:500 !important; }
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span { color:#AEAEB2 !important; }

section[data-testid="stSidebar"] .stTabs [data-baseweb="tab-list"] {
    background:#1C1C1E !important; border:1px solid #2C2C2E !important;
    border-radius:7px !important; padding:3px !important; gap:2px !important;
    margin-bottom:0.75rem !important;
}
section[data-testid="stSidebar"] .stTabs [data-baseweb="tab"] {
    background:transparent !important; border:none !important;
    border-radius:5px !important; color:#48484A !important;
    font-size:11px !important; font-weight:500 !important;
    padding:0.3rem 0.6rem !important;
}
section[data-testid="stSidebar"] .stTabs [aria-selected="true"] {
    background:#2C2C2E !important; color:#FFFFFF !important;
}
section[data-testid="stSidebar"] .stTabs [data-baseweb="tab-panel"] {
    padding-top:0 !important; background:transparent !important;
}

.sb-sec {
    font-size:9px; font-weight:700; letter-spacing:0.12em;
    text-transform:uppercase; color:#48484A;
    margin:1rem 0 0.4rem; padding-bottom:0.3rem;
    border-bottom:1px solid #2C2C2E;
}
.sb-sec:first-child { margin-top:0.2rem; }

section[data-testid="stSidebar"] input[type="number"],
section[data-testid="stSidebar"] input[type="text"] {
    background:#242426 !important; border:1px solid #3A3A3C !important;
    border-radius:5px !important; color:#E5E5EA !important;
    font-family:'IBM Plex Mono',monospace !important; font-size:12px !important;
}
section[data-testid="stSidebar"] input:focus {
    border-color:#0A84FF !important;
    box-shadow:0 0 0 2px rgba(10,132,255,0.12) !important;
    outline:none !important;
}
section[data-testid="stSidebar"] button {
    background:#242426 !important; border:1px solid #3A3A3C !important;
    color:#AEAEB2 !important; border-radius:5px !important;
}
section[data-testid="stSidebar"] [data-baseweb="select"] > div:first-child {
    background:#242426 !important; border:1px solid #3A3A3C !important; border-radius:5px !important;
}
section[data-testid="stSidebar"] [data-baseweb="select"] span { color:#E5E5EA !important; }
section[data-testid="stSidebar"] [data-baseweb="select"] svg { fill:#636366 !important; }
div[data-baseweb="popover"] { background:#242426 !important; border:1px solid #3A3A3C !important; z-index:9999 !important; }
div[data-baseweb="menu"] { background:#242426 !important; }
div[data-baseweb="option"] { color:#E5E5EA !important; background:#242426 !important; }
div[data-baseweb="option"]:hover { background:#3A3A3C !important; }
[data-testid="stSlider"] [role="slider"] { background:#0A84FF !important; border:2px solid #FFF !important; }

[data-testid="stDataEditor"] {
    background:#1C1C1E !important; border:1px solid #2C2C2E !important;
    border-radius:6px !important; overflow:hidden !important;
}
[data-testid="stDataEditor"] .rdg { background:#1C1C1E !important; color:#E5E5EA !important; border:none !important; }
[data-testid="stDataEditor"] [role="columnheader"] {
    background:#141416 !important; color:#636366 !important;
    font-size:9px !important; letter-spacing:0.04em !important;
    border-bottom:1px solid #2C2C2E !important; border-right:1px solid #2C2C2E !important;
}
[data-testid="stDataEditor"] [role="row"] { background:#1C1C1E !important; }
[data-testid="stDataEditor"] [role="row"]:hover { background:#242426 !important; }
[data-testid="stDataEditor"] [role="gridcell"] {
    background:#1C1C1E !important; color:#E5E5EA !important;
    border-right:1px solid #2C2C2E !important; border-bottom:1px solid #2C2C2E !important;
    font-size:11px !important; font-family:'IBM Plex Mono',monospace !important;
}
[data-testid="stDataEditor"] [aria-selected="true"][role="gridcell"] {
    outline:2px solid #0A84FF !important; background:#0A1A2E !important;
}
[data-testid="stDataEditor"] input,
[data-testid="stDataEditor"] select {
    background:#2C2C2E !important; color:#FFF !important;
    border:1px solid #0A84FF !important; border-radius:3px !important;
    font-family:'IBM Plex Mono',monospace !important; font-size:11px !important;
}

section[data-testid="stSidebar"] textarea {
    background:#1C1C1E !important; border:1px solid #2C2C2E !important;
    border-radius:6px !important; color:#E5E5EA !important;
    font-family:'IBM Plex Mono',monospace !important; font-size:11px !important;
    resize:vertical !important;
}
section[data-testid="stSidebar"] textarea:focus {
    border-color:#0A84FF !important; box-shadow:0 0 0 2px rgba(10,132,255,0.12) !important;
}

section[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background:#1C1C1E !important; border:1px dashed #3A3A3C !important;
    border-radius:6px !important;
}
section[data-testid="stSidebar"] [data-testid="stFileUploader"] * { color:#8E8E93 !important; font-size:11px !important; }

.stButton > button {
    background:#242426 !important; border:1px solid #3A3A3C !important;
    color:#AEAEB2 !important; border-radius:6px !important;
    font-size:11px !important; font-weight:500 !important;
    padding:0.35rem 0.8rem !important; transition:all 0.15s !important;
}
.stButton > button:hover { background:#3A3A3C !important; color:#E5E5EA !important; }

[data-testid="stDownloadButton"] button {
    background:#0A84FF !important; border:none !important; color:#FFF !important;
    border-radius:6px !important; font-size:11px !important; font-weight:500 !important;
    padding:0.35rem 0.8rem !important; width:100% !important;
}
[data-testid="stDownloadButton"] button:hover { background:#0071E3 !important; }

.json-card { background:#1C1C1E; border:1px solid #2C2C2E; border-radius:6px; padding:0.5rem 0.65rem; margin-bottom:0.4rem; }
.json-card-title { font-size:9px; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; color:#48484A; margin-bottom:0.4rem; }
.json-ok { font-size:10px; color:#30D158; background:#001A0A; border:1px solid #1A3A20; border-radius:4px; padding:0.25rem 0.5rem; margin-top:0.35rem; }
.json-err { font-size:10px; color:#FF375F; background:#1A000A; border:1px solid #3A0015; border-radius:4px; padding:0.25rem 0.5rem; margin-top:0.35rem; }

.pg-title { font-size:15px; font-weight:600; color:#FFF; letter-spacing:-0.01em; margin-bottom:1px; }
.pg-sub   { font-size:11px; color:#3A3A3C; margin-bottom:0.85rem; }

.panel-hd {
    display:flex; align-items:center; justify-content:space-between;
    padding:0.4rem 0.75rem; background:#141416;
    border:1px solid #2C2C2E; border-bottom:none;
    border-radius:8px 8px 0 0;
}
.panel-hd-title {
    font-size:10px; font-weight:600; letter-spacing:0.08em; text-transform:uppercase;
    color:#636366; display:flex; align-items:center; gap:5px;
}
.panel-hd-title::before {
    content:''; display:inline-block; width:2px; height:10px;
    background:#0A84FF; border-radius:2px;
}
.expand-btn {
    background:none; border:1px solid #3A3A3C; border-radius:4px;
    color:#636366; font-size:10px; padding:2px 8px; cursor:pointer;
    font-family:'IBM Plex Sans KR',sans-serif; transition:all 0.12s;
}
.expand-btn:hover { background:#2C2C2E; color:#E5E5EA; border-color:#636366; }

.metric-box {
    background:#242426; border:1px solid #2C2C2E;
    border-radius:7px; padding:0.6rem 0.8rem; margin-bottom:0.3rem;
}
.metric-lbl { font-size:9px; font-weight:600; color:#48484A; letter-spacing:0.07em; text-transform:uppercase; margin-bottom:2px; }
.metric-val { font-family:'IBM Plex Mono',monospace; font-size:18px; font-weight:500; color:#FFF; line-height:1.1; }
.metric-unit { font-size:9px; color:#3A3A3C; margin-top:1px; }
.stat-row { display:flex; gap:0.8rem; padding:0.3rem 0; border-top:1px solid #2C2C2E; margin-bottom:0.45rem; flex-wrap:wrap; }
.stat-item { font-size:9px; color:#48484A; }
.stat-item strong { color:#8E8E93; font-family:'IBM Plex Mono',monospace; font-weight:500; }

.seg-card { background:#1C1C1E; border:1px solid #2C2C2E; border-radius:6px; padding:0.4rem 0.55rem; margin-bottom:0.25rem; }
.seg-title { font-size:10px; font-weight:600; color:#E5E5EA; margin-bottom:0.2rem; display:flex; align-items:center; gap:4px; }
.seg-dot { display:inline-block; width:5px; height:5px; border-radius:50%; }
.seg-grid { display:grid; grid-template-columns:1fr 1fr; gap:0.08rem 0.35rem; }
.sg-l { font-size:9px; color:#48484A; }
.sg-v { font-size:9px; font-family:'IBM Plex Mono',monospace; color:#AEAEB2; }
.sg-h { font-size:9px; font-family:'IBM Plex Mono',monospace; color:#E5E5EA; font-weight:600; }

[data-testid="stDataFrame"] { border:1px solid #2C2C2E !important; border-radius:6px !important; overflow:hidden !important; }
[data-testid="stDataFrame"] th { background:#141416 !important; color:#48484A !important; font-size:9px !important; border-bottom:1px solid #2C2C2E !important; }
[data-testid="stDataFrame"] td { background:#1C1C1E !important; color:#AEAEB2 !important; font-size:10px !important; font-family:'IBM Plex Mono',monospace !important; border-bottom:1px solid #2C2C2E !important; }

.modal-overlay {
    display:none; position:fixed; top:0; left:0; width:100vw; height:100vh;
    background:rgba(0,0,0,0.88); z-index:999999;
    align-items:center; justify-content:center;
}
.modal-overlay.active { display:flex; }
.modal-box {
    background:#1C1C1E; border:1px solid #2C2C2E; border-radius:12px;
    width:92vw; max-width:1440px; height:86vh;
    display:flex; flex-direction:column; overflow:hidden;
    box-shadow:0 24px 80px rgba(0,0,0,0.7);
}
.modal-header {
    display:flex; align-items:center; justify-content:space-between;
    padding:0.55rem 1rem; border-bottom:1px solid #2C2C2E; background:#141416;
    flex-shrink:0;
}
.modal-title { font-size:12px; font-weight:600; color:#E5E5EA; display:flex; align-items:center; gap:6px; }
.modal-title::before { content:''; display:inline-block; width:2px; height:12px; background:#0A84FF; border-radius:2px; }
.modal-close {
    background:none; border:1px solid #3A3A3C; border-radius:5px;
    color:#AEAEB2; font-size:11px; padding:2px 10px; cursor:pointer;
    font-family:'IBM Plex Sans KR',sans-serif;
}
.modal-close:hover { background:#3A3A3C; }
.modal-body { flex:1; overflow:hidden; padding:0.35rem; min-height:0; }

/* 계산서 전용 모달: 스크롤 허용 */
.modal-body-rpt { flex:1; overflow-y:auto; padding:0; min-height:0; }

.info-tip { font-size:10px; color:#48484A; background:#1C1C1E; border:1px solid #2C2C2E; border-radius:4px; padding:0.25rem 0.5rem; margin-bottom:0.4rem; }
.warn-tip { font-size:10px; color:#FF9F0A; background:#1A1200; border:1px solid #3A2800; border-radius:4px; padding:0.25rem 0.5rem; margin-top:0.3rem; }

hr { border:none !important; border-top:1px solid #2C2C2E !important; margin:0.55rem 0 !important; }
#MainMenu,footer,header { visibility:hidden; }
[data-testid="stDecoration"] { display:none; }
::-webkit-scrollbar { width:4px; height:4px; }
::-webkit-scrollbar-track { background:#1C1C1E; }
::-webkit-scrollbar-thumb { background:#2C2C2E; border-radius:2px; }
::-webkit-scrollbar-thumb:hover { background:#3A3A3C; }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
#  CONSTANTS
# ═══════════════════════════════════════════════════════════════════════════════
REBAR_UW   = {10:0.617,12:0.888,16:1.578,20:2.466,25:3.853,28:4.834,32:6.313,36:7.990,40:9.865,50:15.413}
SEG_COLORS = ['#0A84FF','#30D158','#FF9F0A','#FF375F','#BF5AF2','#64D2FF','#FFD60A','#FF6B35']
LYR_COLORS = ['#0A84FF','#30D158','#BF5AF2','#FF375F','#64D2FF','#FF9F0A']
PB = dict(paper_bgcolor='#1C1C1E', plot_bgcolor='#1C1C1E',
          font=dict(family='IBM Plex Mono', size=10, color='#636366'))

def fmt(v, d=2): return f"{v:,.{d}f}"

def spiral_length_m(h, pit, r):
    return (h / pit * math.sqrt((2 * math.pi * r) ** 2 + pit ** 2)) / 1000

def spiral_radius(D, c, dm, ds):
    return D / 2 - c + dm / 2 + ds / 2

def process_segments(seg_df, D, c, dm, std_mm, lap_mm):
    std_m, lap_m = std_mm / 1000, lap_mm / 1000
    eff_m = std_m - lap_m
    rows = []
    for _, r in seg_df.iterrows():
        h, pit, sd = float(r['높이(mm)']), float(r['피치(mm)']), int(r['나선근D'])
        rad = spiral_radius(D, c, dm, sd)
        req = spiral_length_m(h, pit, rad)
        qty = 1 if req <= std_m else math.ceil((req - lap_m) / eff_m)
        tot = req if req <= std_m else req + (qty - 1) * lap_m
        uw      = REBAR_UW.get(sd, 0)
        std_cnt = math.ceil(tot / std_m)
        splice_total = lap_m * (qty - 1)
        rows.append({
            '구간명':         r['구간명'],
            '나선철근직경(mm)': sd,
            '피치(mm)':       pit,
            '유효반경(mm)':    round(rad, 1),
            '나선철근R*2(mm)': round(rad * 2, 1),
            '권수':           round(h / pit, 1),
            '소요길이(m)':     round(req, 3),
            '기준철근수(본)':   std_cnt,
            '기준철근길이(m)':  round(std_m, 3),
            '이음수':         qty - 1,
            '이음길이합(m)':   round(splice_total, 3),
            '총길이(m)':      round(tot, 3),
            '단위중량':       round(uw, 3),
            '총중량(kg)':     round(tot * uw, 3),
        })
    return pd.DataFrame(rows)

# ── 다중 말뚝 헬퍼 ───────────────────────────────────────────────────────────
def _default_seg_list():
    return [
        {'구간명': 'SEC-1', '높이(mm)': 15750, '피치(mm)': 100, '나선근D': 20},
        {'구간명': 'SEC-2', '높이(mm)': 61900, '피치(mm)': 100, '나선근D': 20},
    ]

def _default_mr_list():
    return [{'직경(mm)': 36, '개수': 24, '피복(mm)': 150}]

def _default_pile(name="P-1"):
    return {
        "name": name,
        "col_dia": 3000, "pile_len": 77650, "cover": 150,
        "main_dia": 36, "std_length": 12000, "lap_splice": 300, "aspect_z": 4,
        "seg_data": _default_seg_list(),
        "mr_data":  _default_mr_list(),
        "calc_result": None, "calc_vol": None,
        "calc_fig3j": None,  "calc_fig2j": None,
        "calc_error": None,
    }

def _get_df(data):
    """데이터를 안전하게 DataFrame으로 변환.
    st.data_editor의 session_state delta dict는 무시."""
    if isinstance(data, pd.DataFrame):
        return data
    elif isinstance(data, list):
        if not data:
            return pd.DataFrame()
        return pd.DataFrame(data)
    elif isinstance(data, dict):
        if not data:
            return pd.DataFrame()
        # ── FIX: st.data_editor delta dict 감지 및 무시 ──
        # data_editor는 session_state[key]에 {"edited_rows":..., "added_rows":..., "deleted_rows":...} 저장
        # 이것은 유효한 데이터가 아니므로 빈 DataFrame 반환
        if 'edited_rows' in data or 'added_rows' in data or 'deleted_rows' in data:
            return pd.DataFrame()
        all_lists = all(isinstance(v, (list, pd.Series, np.ndarray)) for v in data.values())
        if all_lists:
            try:
                return pd.DataFrame(data)
            except Exception:
                return pd.DataFrame()
        else:
            try:
                return pd.DataFrame([data])
            except Exception:
                return pd.DataFrame()
    else:
        return pd.DataFrame()

def _clear_pile_keys():
    kill = [k for k in st.session_state
            if any(k.startswith(p) for p in ("pile_", "seg_ed_", "mr_ed_"))]
    for k in kill:
        del st.session_state[k]

# ── JSON helpers (v2, v1 하위 호환) ──────────────────────────────────────────
def state_to_json():
    out = []
    for p in st.session_state.piles:
        seg = _get_df(p["seg_data"]).to_dict(orient="records")
        mr  = _get_df(p["mr_data"]).to_dict(orient="records")
        out.append({
            "name": p["name"],
            "pile": {k: p[k] for k in
                     ["col_dia","pile_len","cover","main_dia","std_length","lap_splice","aspect_z"]},
            "segments": seg, "main_rebars": mr,
        })
    return json.dumps({
        "version": "2.0",
        "active_pile_idx": st.session_state.active_pile_idx,
        "piles": out,
    }, ensure_ascii=False, indent=2)

def json_to_state(text):
    data = json.loads(text)
    ver  = data.get("version", "1.0")

    _clear_pile_keys()

    if ver.startswith("1"):
        p    = data.get("pile", {})
        pile = _default_pile("P-1")
        for k, dv in [("col_dia",3000),("pile_len",77650),("cover",150),
                       ("main_dia",36),("std_length",12000),("lap_splice",300),("aspect_z",4)]:
            pile[k] = p.get(k, dv)
        segs = data.get("segments", [])
        mrs  = data.get("main_rebars", [])
        pile["seg_data"] = segs if segs else _default_seg_list()
        pile["mr_data"]  = mrs  if mrs  else _default_mr_list()
        pile["calc_result"] = None
        pile["calc_vol"] = None
        pile["calc_fig3j"] = None
        pile["calc_fig2j"] = None
        pile["calc_error"] = None
        st.session_state.piles = [pile]
        st.session_state.active_pile_idx = 0
    else:
        piles = []
        for i, pd_ in enumerate(data.get("piles", [])):
            pile = _default_pile(pd_.get("name", f"P-{i+1}"))
            pp   = pd_.get("pile", {})
            for k in ["col_dia","pile_len","cover","main_dia","std_length","lap_splice","aspect_z"]:
                pile[k] = pp.get(k, pile[k])
            segs = pd_.get("segments", [])
            mrs  = pd_.get("main_rebars", [])
            pile["seg_data"] = segs if segs else _default_seg_list()
            pile["mr_data"]  = mrs  if mrs  else _default_mr_list()
            pile["calc_result"] = None
            pile["calc_vol"] = None
            pile["calc_fig3j"] = None
            pile["calc_fig2j"] = None
            pile["calc_error"] = None
            piles.append(pile)
        st.session_state.piles = piles or [_default_pile()]
        st.session_state.active_pile_idx = min(
            data.get("active_pile_idx", 0), len(st.session_state.piles) - 1)

def _default_seg(): return _get_df(_default_seg_list())
def _default_mr():  return _get_df(_default_mr_list())

# ═══════════════════════════════════════════════════════════════════════════════
#  SESSION STATE INIT  (다중 말뚝)
# ═══════════════════════════════════════════════════════════════════════════════
if 'piles' not in st.session_state:
    st.session_state.piles = [_default_pile("P-1")]
if 'active_pile_idx' not in st.session_state:
    st.session_state.active_pile_idx = 0
# ── FIX: JSON 불러오기 중복 실행 방지 플래그 ──
if 'json_loaded' not in st.session_state:
    st.session_state.json_loaded = False

st.session_state.active_pile_idx = min(
    st.session_state.active_pile_idx, max(0, len(st.session_state.piles) - 1))
_ai = st.session_state.active_pile_idx

# ═══════════════════════════════════════════════════════════════════════════════
#  3D FIGURE
# ═══════════════════════════════════════════════════════════════════════════════
def make_3d(result_df, input_df, D, mr_df, c, dm, az, h_px=390):
    fig = go.Figure()
    cz = 0
    for i, row in result_df.iterrows():
        seg   = input_df[input_df['구간명'] == row['구간명']].iloc[0]
        h, pit = float(seg['높이(mm)']), float(seg['피치(mm)'])
        rad    = row['유효반경(mm)']
        col    = SEG_COLORS[i % len(SEG_COLORS)]
        zt, zb = cz, cz - h
        theta  = np.linspace(0, 2 * math.pi, 60)
        tg, zg = np.meshgrid(theta, np.array([zt, zb]))
        fig.add_trace(go.Surface(
            x=(D / 2) * np.cos(tg), y=(D / 2) * np.sin(tg), z=zg,
            colorscale=[[0, '#3A3A3C'], [1, '#3A3A3C']],
            opacity=0.10, showscale=False, hoverinfo='skip', name=f'{row["구간명"]} 콘크리트'
        ))
        pts  = max(int((h / pit) * 28), 30)
        z_sp = np.linspace(zt, zb, pts)
        fig.add_trace(go.Scatter3d(
            x=rad * np.cos(2 * math.pi * (zt - z_sp) / pit),
            y=rad * np.sin(2 * math.pi * (zt - z_sp) / pit),
            z=z_sp, mode='lines', line=dict(width=3, color=col), opacity=0.85,
            name=f'{row["구간명"]} 나선근',
        ))
        cz = zb

    if not mr_df.empty:
        for li, lr in mr_df.iterrows():
            ld, ln, lc = int(lr['직경(mm)']), int(lr['개수']), float(lr['피복(mm)'])
            rm     = D / 2 - lc - ld / 2
            lcolor = LYR_COLORS[li % len(LYR_COLORS)]
            for k in range(ln):
                ang = 2 * math.pi * k / ln
                cx, cy = rm * math.cos(ang), rm * math.sin(ang)
                fig.add_trace(go.Scatter3d(
                    x=[cx, cx], y=[cy, cy], z=[0, cz],
                    mode='lines', line=dict(width=2, color=lcolor), opacity=0.38,
                    showlegend=(k == 0), name=f'주철근 D{ld}×{ln}',
                ))

    fig.update_layout(
        **PB,
        scene=dict(
            xaxis=dict(title='X', gridcolor='#2C2C2E', color='#48484A', showbackground=False),
            yaxis=dict(title='Y', gridcolor='#2C2C2E', color='#48484A', showbackground=False),
            zaxis=dict(title='깊이(mm)', gridcolor='#2C2C2E', color='#48484A', showbackground=False,
                       range=[cz * 1.04, D * 0.06]),
            bgcolor='#1C1C1E', aspectratio=dict(x=1, y=1, z=az),
        ),
        margin=dict(l=0, r=0, t=0, b=0), height=h_px,
        legend=dict(bgcolor='rgba(20,20,22,0.92)', bordercolor='#2C2C2E', borderwidth=1,
                    font=dict(size=9, color='#8E8E93'), x=0.01, y=0.99)
    )
    return fig

# ═══════════════════════════════════════════════════════════════════════════════
#  2D FIGURE
# ═══════════════════════════════════════════════════════════════════════════════
def make_2d(result_df, input_df, D, c, dm, mr_df, h_px=390):
    fig   = make_subplots(rows=1, cols=2, column_widths=[0.36, 0.64], horizontal_spacing=0.025)
    theta = np.linspace(0, 2 * math.pi, 300)

    fig.add_trace(go.Scatter(
        x=(D / 2) * np.cos(theta), y=(D / 2) * np.sin(theta),
        fill='toself', fillcolor='rgba(80,80,84,0.45)',
        line=dict(color='#636366', width=1.5), name='콘크리트',
    ), row=1, col=1)
    r_cov = D / 2 - c
    fig.add_trace(go.Scatter(
        x=r_cov * np.cos(theta), y=r_cov * np.sin(theta),
        fill='toself', fillcolor='rgba(36,36,38,0.80)',
        line=dict(color='#3A3A3C', width=0.8, dash='dot'), name='피복 경계',
    ), row=1, col=1)
    sd0  = int(input_df['나선근D'].iloc[0])
    r_sp = spiral_radius(D, c, dm, sd0)
    fig.add_trace(go.Scatter(
        x=r_sp * np.cos(theta), y=r_sp * np.sin(theta),
        line=dict(color='#FF9F0A', width=1.5, dash='dash'), name=f'나선근 D{sd0}',
    ), row=1, col=1)

    if not mr_df.empty:
        t2 = np.linspace(0, 2 * math.pi, 36)
        for li, lr in mr_df.iterrows():
            ld, ln, lc = int(lr['직경(mm)']), int(lr['개수']), float(lr['피복(mm)'])
            rm     = D / 2 - lc - ld / 2
            lcolor = LYR_COLORS[li % len(LYR_COLORS)]
            vis_r  = ld/2
            for k in range(ln):
                ang = 2 * math.pi * k / ln
                cx, cy = rm * math.cos(ang), rm * math.sin(ang)
                fig.add_trace(go.Scatter(
                    x=cx + (vis_r * 1.25) * np.cos(t2), y=cy + (vis_r * 1.25) * np.sin(t2),
                    fill='toself', fillcolor='rgba(28,28,30,0.9)',
                    line=dict(color='rgba(28,28,30,0)', width=0),
                    showlegend=False, hoverinfo='skip',
                ), row=1, col=1)
                fig.add_trace(go.Scatter(
                    x=cx + vis_r * np.cos(t2), y=cy + vis_r * np.sin(t2),
                    fill='toself', fillcolor=lcolor,
                    line=dict(color=lcolor, width=0.5), opacity=0.95,
                    showlegend=(k == 0), name=f'주철근 D{ld}×{ln}',
                ), row=1, col=1)

    fig.add_annotation(x=0, y=D / 2 * 1.13, text=f"Ø{fmt(D, 0)} mm",
                       font=dict(size=9, family='IBM Plex Mono', color='#636366'),
                       showarrow=False, row=1, col=1)
    fig.update_xaxes(range=[-D * 0.66, D * 0.66], scaleanchor='y', scaleratio=1,
                     showgrid=False, zeroline=False, showticklabels=False, row=1, col=1)
    fig.update_yaxes(range=[-D * 0.66, D * 0.66],
                     showgrid=False, zeroline=False, showticklabels=False, row=1, col=1)

    total_h = sum(float(r['높이(mm)']) for _, r in input_df.iterrows())
    disp_h  = D / max(D / total_h, 0.04)
    cz = 0
    for i, row in result_df.iterrows():
        seg   = input_df[input_df['구간명'] == row['구간명']].iloc[0]
        h_mm  = float(seg['높이(mm)'])
        pitch = float(seg['피치(mm)'])
        rad   = row['유효반경(mm)']
        color = SEG_COLORS[i % len(SEG_COLORS)]
        zt = -cz * disp_h / total_h
        zb = -(cz + h_mm) * disp_h / total_h

        fig.add_trace(go.Scatter(
            x=[-D / 2, D / 2, D / 2, -D / 2, -D / 2], y=[zt, zt, zb, zb, zt],
            fill='toself', fillcolor='rgba(58,58,60,0.25)',
            line=dict(color='#4A4A4C', width=1), showlegend=False,
        ), row=1, col=2)

        n_lines = max(6, min(int(h_mm / pitch), 60))
        for zl in np.linspace(zt + 0.001, zb - 0.001, n_lines):
            fig.add_trace(go.Scatter(
                x=[-rad, rad], y=[zl, zl], mode='lines',
                line=dict(color=color, width=0.85), opacity=0.50, showlegend=False,
            ), row=1, col=2)

        if not mr_df.empty:
            for li, lr in mr_df.iterrows():
                ld, ln, lc2 = int(lr['직경(mm)']), int(lr['개수']), float(lr['피복(mm)'])
                rm     = D / 2 - lc2 - ld / 2
                lcolor = LYR_COLORS[li % len(LYR_COLORS)]
                for k in range(ln):
                    xp = rm * math.cos(2 * math.pi * k / ln)
                    if abs(xp) > D * 0.04:
                        fig.add_trace(go.Scatter(
                            x=[xp, xp], y=[zt, zb], mode='lines',
                            line=dict(color=lcolor, width=1.5), opacity=0.42, showlegend=False,
                        ), row=1, col=2)

        fig.add_annotation(
            x=D * 0.54, y=(zt + zb) / 2,
            text=f"<b>{row['구간명']}</b>  {h_mm / 1000:.3f}m",
            font=dict(size=9, family='IBM Plex Mono', color='#8E8E93'),
            showarrow=False, xanchor='left', row=1, col=2,
        )
        if i > 0:
            fig.add_hline(y=zt, line=dict(color='#3A3A3C', width=0.8, dash='dot'), row=1, col=2)
        cz += h_mm

    fig.add_trace(go.Scatter(x=[0, 0], y=[0, -disp_h * 1.01], mode='lines',
                             line=dict(color='#3A3A3C', width=0.8, dash='dot'), showlegend=False), row=1, col=2)
    fig.update_xaxes(range=[-D * 0.62, D * 0.74], showgrid=False, zeroline=False, showticklabels=False, row=1, col=2)
    fig.update_yaxes(range=[-disp_h * 1.07, disp_h * 0.04],
                     showgrid=True, gridcolor='#2C2C2E', zeroline=False, showticklabels=False, row=1, col=2)
    fig.update_layout(
        **PB,
        margin=dict(l=0, r=0, t=10, b=0), height=h_px,
        legend=dict(orientation='h', x=0, y=1.04, bgcolor='rgba(0,0,0,0)',
                    borderwidth=0, font=dict(size=9, color='#636366'))
    )
    return fig

# ═══════════════════════════════════════════════════════════════════════════════
#  SIDEBAR
# ═══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown('<div style="font-size:13px;font-weight:600;color:#FFF;margin-bottom:0.6rem;letter-spacing:-0.01em;">입력 패널</div>', unsafe_allow_html=True)

    # ── 말뚝 선택 / 관리 ─────────────────────────────────────────────────────
    st.markdown('<div class="sb-sec" style="margin-top:0;">말뚝 관리</div>', unsafe_allow_html=True)
    pile_names = [p['name'] for p in st.session_state.piles]
    _ai = st.session_state.active_pile_idx

    # 말뚝 선택
    sel = st.radio("말뚝 선택", pile_names, index=_ai, horizontal=True, label_visibility="visible")
    _new_ai = pile_names.index(sel)
    if _new_ai != _ai:
        st.session_state.active_pile_idx = _new_ai
        st.rerun()

    # 현재 말뚝 이름 편집
    _nm = st.text_input("현재 말뚝 이름 편집", value=st.session_state.piles[_ai]['name'],
                         key=f"pile_{_ai}_name", label_visibility="visible")
    st.session_state.piles[_ai]['name'] = _nm

    # 말뚝 추가/삭제
    _c2, _c3 = st.columns(2)
    with _c2:
        if st.button("＋ 말뚝 추가", use_container_width=True, key="btn_add_pile"):
            st.session_state.piles.append(_default_pile(f"P-{len(st.session_state.piles)+1}"))
            st.session_state.active_pile_idx = len(st.session_state.piles) - 1
            st.rerun()
    with _c3:
        if st.button("✕ 말뚝 삭제", use_container_width=True, key="btn_del_pile",
                     disabled=(len(st.session_state.piles) <= 1)):
            st.session_state.piles.pop(_ai)
            st.session_state.active_pile_idx = max(0, _ai - 1)
            st.rerun()

    _pile = st.session_state.piles[st.session_state.active_pile_idx]

    # ── 계산 실행 버튼 ──────────────────────────────────────────────────────
    st.markdown("<hr>", unsafe_allow_html=True)
    _btn_col1, _btn_col2 = st.columns(2)
    with _btn_col1:
        run_clicked = st.button("▶ 현재 말뚝 계산", use_container_width=True, key="btn_run", type="primary")
    with _btn_col2:
        run_all_clicked = st.button("▶▶ 모든 말뚝 계산", use_container_width=True, key="btn_run_all", type="secondary")
    st.markdown('<div class="info-tip">입력 완료 후 실행 버튼을 누르세요.</div>', unsafe_allow_html=True)

    if 'calc_msg' in st.session_state and st.session_state.calc_msg:
        for msg_type, msg_text in st.session_state.calc_msg:
            if msg_type == 'success':
                st.markdown(f'<div style="background:#0A2A1A;border:1px solid #155A2A;border-radius:6px;padding:0.5rem;color:#30D158;font-size:10px;margin:0.3rem 0;">{msg_text}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div style="background:#2A0A0A;border:1px solid #5A1515;border-radius:6px;padding:0.5rem;color:#FF453A;font-size:10px;margin:0.3rem 0;">{msg_text}</div>', unsafe_allow_html=True)
        if st.button("✕ 닫기", key="btn_close_msg", use_container_width=True):
            st.session_state.calc_msg = []
            st.rerun()

    st.markdown("<hr>", unsafe_allow_html=True)

    tab_save, tab_seg, tab_mr, tab_cfg = st.tabs(["저장/불러오기", "구간", "주철근", "설정"])

    with tab_save:
        st.markdown('<div class="sb-sec">JSON 저장</div>', unsafe_allow_html=True)
        json_str = state_to_json()

        if 'json_filename' not in st.session_state:
            st.session_state.json_filename = "pile_rebar_data"

        json_filename = st.text_input(
            "파일명 (확장자 제외)",
            value=st.session_state.json_filename,
            key="json_filename_input",
            placeholder="pile_rebar_data"
        )
        st.session_state.json_filename = json_filename if json_filename.strip() else "pile_rebar_data"

        st.download_button(
            label="모든 말뚝 JSON으로 저장",
            data=json_str,
            file_name=f"{st.session_state.json_filename}.json",
            mime="application/json",
            use_container_width=True,
        )
        st.markdown('<div class="info-tip" style="margin-top:0.35rem;">모든 말뚝 데이터를 JSON으로 다운로드합니다.</div>', unsafe_allow_html=True)

        # ══════════════════════════════════════════════════════════════════════
        #  FIX: JSON 불러오기 — 중복 실행 방지
        # ══════════════════════════════════════════════════════════════════════
        st.markdown('<div class="sb-sec">JSON 불러오기 — 파일 업로드</div>', unsafe_allow_html=True)
        uploaded = st.file_uploader("JSON 파일 선택", type=["json"], key="json_upload", label_visibility="collapsed")
        if uploaded is not None:
            # FIX: json_loaded 플래그로 중복 실행 방지
            # file_uploader에 파일이 남아있는 동안 매 rerun마다 이 블록이 실행되므로
            # 한 번 처리한 뒤에는 건너뛰어야 함
            if not st.session_state.get('json_loaded'):
                try:
                    json_to_state(uploaded.read().decode("utf-8"))
                    st.session_state.json_loaded = True  # 처리 완료 표시
                    st.markdown('<div class="json-ok">✓ 불러오기 완료</div>', unsafe_allow_html=True)
                    st.rerun()
                except Exception as e:
                    st.markdown(f'<div class="json-err">✕ 오류: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="json-ok">✓ 불러오기 완료 — 계산을 실행하세요</div>', unsafe_allow_html=True)
        else:
            # 파일이 제거되면 플래그 리셋 (다음 업로드를 위해)
            st.session_state.json_loaded = False

        st.markdown('<div class="sb-sec">JSON 붙여넣기</div>', unsafe_allow_html=True)
        paste_json = st.text_area("JSON 텍스트 직접 입력", height=120,
                                  placeholder='{"version":"2.0","piles":[...]}',
                                  label_visibility="collapsed", key="json_paste")
        _ca, _cb = st.columns(2)
        with _ca:
            if st.button("적용", use_container_width=True, key="btn_apply_json"):
                if paste_json.strip():
                    try:
                        json_to_state(paste_json)
                        st.markdown('<div class="json-ok">✓ 적용 완료</div>', unsafe_allow_html=True)
                        st.rerun()
                    except Exception as e:
                        st.markdown(f'<div class="json-err">✕ {str(e)}</div>', unsafe_allow_html=True)
        with _cb:
            if st.button("초기화", use_container_width=True, key="btn_reset"):
                st.session_state.piles = [_default_pile("P-1")]
                st.session_state.active_pile_idx = 0
                st.session_state.json_loaded = False
                _clear_pile_keys()
                st.rerun()

        st.markdown('<div class="sb-sec">현재 JSON 미리보기</div>', unsafe_allow_html=True)
        st.code(json_str[:400] + ("\n..." if len(json_str) > 400 else ""), language="json")

    with tab_seg:
        st.markdown('<div class="sb-sec">말뚝 제원</div>', unsafe_allow_html=True)
        _pile['col_dia']  = st.number_input("직경 D (mm)", value=int(_pile['col_dia']),
                                             step=100, min_value=300, key=f"pile_{_ai}_col_dia")
        _pile['pile_len'] = st.number_input("콘크리트 길이 H (mm)", value=int(_pile['pile_len']),
                                             step=100, min_value=1000, key=f"pile_{_ai}_pile_len")
        st.markdown('<div class="sb-sec">구간 입력</div>', unsafe_allow_html=True)
        st.markdown('<div class="info-tip">각 구간의 나선근 높이·피치·직경을 입력</div>', unsafe_allow_html=True)

        _seg_key = f"seg_ed_{_ai}"
        _seg_df = _get_df(_pile['seg_data'])

        _edited_seg = st.data_editor(
            _seg_df, num_rows="dynamic", use_container_width=True, hide_index=True,
            column_config={
                '구간명':   st.column_config.TextColumn('구간명', width=55),
                '높이(mm)': st.column_config.NumberColumn('높이(mm)', min_value=0, format="%d"),
                '피치(mm)': st.column_config.NumberColumn('피치(mm)', min_value=5, format="%d"),
                '나선근D':  st.column_config.SelectboxColumn('나선근D', options=list(REBAR_UW.keys())),
            }, key=_seg_key
        )
        # FIX: data_editor 리턴값(완전한 DataFrame)만 사용
        # st.session_state[_seg_key]는 delta dict이므로 절대 사용하지 않음
        _pile['seg_data'] = _edited_seg.to_dict(orient="records")

    with tab_mr:
        st.markdown('<div class="sb-sec">주철근 배치</div>', unsafe_allow_html=True)
        st.markdown('<div class="info-tip">레이어별 직경·개수·피복 → 단면 자동 반영</div>', unsafe_allow_html=True)

        _mr_key = f"mr_ed_{_ai}"
        _mr_df = _get_df(_pile['mr_data'])

        _edited_mr = st.data_editor(
            _mr_df, num_rows="dynamic", use_container_width=True, hide_index=True,
            column_config={
                '직경(mm)': st.column_config.SelectboxColumn('직경D', options=list(REBAR_UW.keys())),
                '개수':     st.column_config.NumberColumn('개수', min_value=4, step=1, format="%d"),
                '피복(mm)': st.column_config.NumberColumn('피복', min_value=20, format="%d"),
            }, key=_mr_key
        )
        # FIX: data_editor 리턴값(완전한 DataFrame)만 사용
        _pile['mr_data'] = _edited_mr.to_dict(orient="records")

    with tab_cfg:
        _dia_keys = list(REBAR_UW.keys())
        _cur_main = _pile['main_dia'] if _pile['main_dia'] in _dia_keys else _dia_keys[5]
        st.markdown('<div class="sb-sec">나선근 유효반경 기준</div>', unsafe_allow_html=True)
        _pile['main_dia'] = st.selectbox("기준 주철근 직경 (mm)", options=_dia_keys,
                                          index=_dia_keys.index(_cur_main),
                                          key=f"pile_{_ai}_main_dia")
        st.markdown('<div class="sb-sec">철근 규격</div>', unsafe_allow_html=True)
        _pile['cover']      = st.number_input("피복 두께 c (mm)", value=int(_pile['cover']),
                                               step=10, min_value=20, key=f"pile_{_ai}_cover")
        _pile['std_length'] = st.number_input("단선 길이 (mm)", value=int(_pile['std_length']),
                                               step=1000, key=f"pile_{_ai}_std_length")
        _pile['lap_splice'] = st.number_input("이음장 길이 (mm)", value=int(_pile['lap_splice']),
                                               step=50, key=f"pile_{_ai}_lap_splice")
        st.markdown('<div class="sb-sec">3D 시각화</div>', unsafe_allow_html=True)
        _pile['aspect_z'] = st.slider("Z축 압축 비율", 1, 10, int(_pile['aspect_z']),
                                       key=f"pile_{_ai}_aspect_z")
        st.markdown('<div class="info-tip" style="margin-top:0.3rem;">사이드바 오른쪽 테두리를 드래그해 너비 조절.</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
#  계산 함수 (단일 말뚝)
# ═══════════════════════════════════════════════════════════════════════════════
def calculate_pile(pile_obj):
    """단일 말뚝 계산을 수행하고 결과를 pile_obj에 저장"""
    _seg = _get_df(pile_obj['seg_data'])
    _mr  = _get_df(pile_obj['mr_data'])
    if not _seg.empty and float(_seg['높이(mm)'].sum()) > 0:
        try:
            _res = process_segments(_seg, pile_obj['col_dia'], pile_obj['cover'], pile_obj['main_dia'],
                                    pile_obj['std_length'], pile_obj['lap_splice'])
            _vol = math.pi * pile_obj['col_dia'] ** 2 / 4 * pile_obj['pile_len'] / 1e9
            _f3  = make_3d(_res, _seg, pile_obj['col_dia'], _mr, pile_obj['cover'], pile_obj['main_dia'], pile_obj['aspect_z'])
            _f2  = make_2d(_res, _seg, pile_obj['col_dia'], pile_obj['cover'], pile_obj['main_dia'], _mr)
            pile_obj['calc_result'] = _res
            pile_obj['calc_vol']    = _vol
            pile_obj['calc_fig3j']  = _f3.to_json()
            pile_obj['calc_fig2j']  = _f2.to_json()
            pile_obj['calc_error']  = None
            return True
        except Exception as _e:
            pile_obj['calc_error'] = str(_e)
            return False
    else:
        pile_obj['calc_error'] = '구간 데이터를 먼저 입력하세요.'
        return False

# ═══════════════════════════════════════════════════════════════════════════════
#  실행 버튼 → 계산 결과 저장
# ═══════════════════════════════════════════════════════════════════════════════
if run_clicked:
    _p = st.session_state.piles[st.session_state.active_pile_idx]
    success = calculate_pile(_p)
    if 'calc_msg' not in st.session_state:
        st.session_state.calc_msg = []
    if success:
        st.session_state.calc_msg = [('success', f"✓ {_p['name']} 계산 완료")]
    else:
        st.session_state.calc_msg = [('error', f"✕ {_p['name']}: {_p.get('calc_error', '오류')}")]
    st.rerun()

if run_all_clicked:
    results = []
    for _p in st.session_state.piles:
        success = calculate_pile(_p)
        if success:
            results.append(('success', f"✓ {_p['name']} 완료"))
        else:
            results.append(('error', f"✕ {_p['name']}: {_p.get('calc_error', '오류')}"))
    st.session_state.calc_msg = results
    st.rerun()

# ═══════════════════════════════════════════════════════════════════════════════
#  REPORT BUILDER (HTML + plain text)
# ═══════════════════════════════════════════════════════════════════════════════
def build_report(result_df, edited_seg, edited_mr, col_dia, pile_len, cover, main_dia,
                 std_length, lap_splice, concrete_vol):
    from datetime import datetime
    now   = datetime.now().strftime("%Y-%m-%d %H:%M")
    std_m = std_length / 1000
    lap_m = lap_splice / 1000
    eff_m = std_m - lap_m

    def V(val, unit="", color="#0A84FF"):
        u = f" {unit}" if unit else ""
        return f'<span style="color:{color};font-weight:600;">{val}{u}</span>'
    def VG(val, unit=""): return V(val, unit, "#30D158")
    def VY(val, unit=""): return V(val, unit, "#FFD60A")

    rows = []

    rows.append("""
<style>
body,html{margin:0;padding:0;background:#141416;}
.rw{font-family:'IBM Plex Mono',monospace;background:#141416;color:#8E8E93;
    padding:1.2rem 1.6rem;min-height:100%;box-sizing:border-box;}
.rw h1{font-size:15px;font-weight:700;color:#FFF;letter-spacing:-0.01em;margin:0 0 2px;}
.rw h2{font-size:10px;color:#48484A;margin:0 0 4px;font-weight:400;}
.meta{font-size:9px;color:#3A3A3C;margin-bottom:1rem;}
.sec{font-size:9px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;
     color:#636366;margin:1.1rem 0 0.4rem;padding-bottom:0.25rem;border-bottom:1px solid #2C2C2E;}
.ln{font-size:11px;color:#8E8E93;padding:1px 0;line-height:1.65;}
.sh{background:#1C1C1E;border-left:3px solid #0A84FF;padding:0.3rem 0.7rem;
    margin:0.8rem 0 0.35rem;border-radius:0 5px 5px 0;
    display:flex;align-items:center;gap:0.5rem;}
.sh-nm{font-size:11px;font-weight:700;}
.sh-sub{font-size:9px;color:#48484A;}
.ind{padding-left:1rem;}
.sub{font-size:9px;font-weight:700;letter-spacing:0.07em;text-transform:uppercase;
     color:#3A3A3C;margin:0.55rem 0 0.1rem;}
.final-val{font-size:12px;font-weight:700;color:#FFD60A;
           background:rgba(255,214,10,0.08);padding:1px 5px;border-radius:3px;}
table.sum{width:100%;border-collapse:collapse;font-size:11px;margin-top:0.5rem;}
table.sum th{background:#1C1C1E;color:#48484A;font-size:9px;font-weight:600;
             letter-spacing:0.06em;text-transform:uppercase;
             padding:0.3rem 0.6rem;border-bottom:1px solid #2C2C2E;text-align:left;}
table.sum td{padding:0.25rem 0.6rem;border-bottom:1px solid #242426;color:#8E8E93;}
table.sum .tv{text-align:right;font-weight:600;color:#E5E5EA;}
table.sum .tr-hi td{background:rgba(10,132,255,0.06);}
table.sum .tr-hi .tv{color:#0A84FF;font-size:13px;font-weight:700;}
table.sum .tr-fin td{background:rgba(255,214,10,0.07);}
table.sum .tr-fin .tv{color:#FFD60A;font-size:13px;font-weight:700;}
</style>
<div class="rw">
""")

    rows.append(f"""
<h1>나선철근 물량 산출 계산서</h1>
<h2>Pile Spiral Rebar Quantity Calculation</h2>
<div class="meta">작성일시 {now}</div>
""")

    rows.append(f"""
<div class="sec">1. 기본 제원</div>
<div class="ln">∙ 말뚝 직경      D  = {V(fmt(col_dia,0), "mm")}</div>
<div class="ln">∙ 콘크리트 길이  H  = {V(fmt(pile_len,0), "mm")} = {VG(fmt(pile_len/1000,3), "m")}</div>
<div class="ln">∙ 피복 두께      c  = {V(fmt(cover,0), "mm")}</div>
<div class="ln">∙ 기준 주철근    Dm = {V(f"D{main_dia}")}</div>
<div class="ln">∙ 단선 길이      Ls = {V(fmt(std_length,0), "mm")} = {VG(fmt(std_m,3), "m")}</div>
<div class="ln">∙ 이음장 길이    Ll = {V(fmt(lap_splice,0), "mm")} = {VG(fmt(lap_m,3), "m")}</div>
<div class="ln">∙ 유효 단선 길이 Le = Ls − Ll = {VG(fmt(std_m,3))} − {VG(fmt(lap_m,3))} = {VY(fmt(eff_m,3), "m")}</div>
""")

    rows.append(f"""
<div class="sec">2. 콘크리트 체적 (말뚝 전체)</div>
<div class="ln">V = π/4 × D² × H</div>
<div class="ln">  = π/4 × {V(fmt(col_dia,0),'mm')}² × {V(fmt(pile_len,0),'mm')}</div>
<div class="ln">  = <span class="final-val">{fmt(concrete_vol,3)} m³</span></div>
""")

    if not edited_mr.empty:
        rows.append('<div class="sec">3. 주철근 배치</div>')
        for li, lr in edited_mr.iterrows():
            ld, ln, lc = int(lr['직경(mm)']), int(lr['개수']), float(lr['피복(mm)'])
            rm = col_dia / 2 - lc - ld / 2
            rows.append(
                f'<div class="ln">∙ Layer {li+1}: {V(f"D{ld}")} × {V(str(ln), "본")} — '
                f'피복 {V(fmt(lc,0), "mm")}, 배치반경 = D/2 − c − d/2 = '
                f'{VG(fmt(col_dia/2,0))} − {VG(fmt(lc,0))} − {VG(fmt(ld/2,1))} = {VY(fmt(rm,1), "mm")}</div>'
            )

    rows.append('<div class="sec">4. 구간별 나선철근 산출</div>')
    total_req = 0

    for i, row in result_df.iterrows():
        seg   = edited_seg[edited_seg['구간명'] == row['구간명']].iloc[0]
        h_mm  = float(seg['높이(mm)'])
        pitch = float(seg['피치(mm)'])
        sd    = int(seg['나선근D'])
        rad      = row['유효반경(mm)']
        req      = row['소요길이(m)']
        std_cnt  = int(row['기준철근수(본)'])
        splc     = row['이음수']
        tot      = row['총길이(m)']
        uw       = row['단위중량']
        wt       = row['총중량(kg)']
        dot_c = SEG_COLORS[i % len(SEG_COLORS)]

        one_turn_m = math.sqrt((2 * math.pi * rad) ** 2 + pitch ** 2) / 1000
        turns      = h_mm / pitch

        rows.append(f"""
<div class="sh" style="border-left-color:{dot_c};">
  <span class="sh-nm" style="color:{dot_c};">{row['구간명']}</span>
  <span class="sh-sub">D{sd} 나선근 · 피치 {fmt(pitch,0)} mm · 높이 {fmt(h_mm,0)} mm</span>
</div>
<div class="ind">
  <div class="sub">[ 유효반경 ]</div>
  <div class="ln">r = D/2 − c + Dm/2 + Ds/2</div>
  <div class="ln">  = {V(fmt(col_dia/2,1))} − {V(fmt(cover,0))} + {V(fmt(main_dia/2,1))} + {V(fmt(sd/2,1))}</div>
  <div class="ln">  = {VY(fmt(rad,1), "mm")}</div>

  <div class="sub">[ 1회권 길이 ]</div>
  <div class="ln">ℓ₁ = √[ (2π·r)² + p² ]</div>
  <div class="ln">   = √[ (2π × {V(fmt(rad,1))})² + {V(fmt(pitch,0))}² ]</div>
  <div class="ln">   = {VY(fmt(one_turn_m,5), "m/회")}</div>

  <div class="sub">[ 권수 ]</div>
  <div class="ln">N = H_seg / p = {V(fmt(h_mm,0))} / {V(fmt(pitch,0))} = {VY(fmt(turns,1), "회")}</div>

  <div class="sub">[ 소요 나선근 길이 ]</div>
  <div class="ln">L_req = N × ℓ₁ = {V(fmt(turns,1))} × {V(fmt(one_turn_m,5))} = {VY(fmt(req,3), "m")}</div>

  <div class="sub">[ 이음 처리 ]</div>""")

        if splc == 0:
            rows.append(f"""
  <div class="ln">L_req = {VG(fmt(req,3))} m ≤ Ls = {VG(fmt(std_m,3))} m → 이음 불필요, 수량 {VY("1", "본")}</div>""")
        else:
            rows.append(f"""
  <div class="ln">L_req = {VG(fmt(req,3))} m &gt; Ls = {VG(fmt(std_m,3))} m → 이음 필요</div>
  <div class="ln">n = ⌈(L_req − Ll) / Le⌉ = ⌈({VG(fmt(req,3))} − {VG(fmt(lap_m,3))}) / {VG(fmt(eff_m,3))}⌉ = {VY(str(splc+1), "본")}</div>
  <div class="ln">이음 추가길이 = (n−1) × Ll = {V(str(splc))} × {V(fmt(lap_m,3))} = {VG(fmt(splc*lap_m,3))} m</div>""")

        rows.append(f"""
  <div class="sub">[ 구간 결과 ]</div>
  <div class="ln">기준철근수 = ⌈L_tot / Ls⌉ = ⌈{VG(fmt(tot,3))} / {VG(fmt(std_m,3))}⌉ = {VY(str(std_cnt), "본")}</div>
  <div class="ln">총 길이 = {VG(fmt(req,3))} + {VG(fmt(splc*lap_m,3))} = {VY(fmt(tot,3), "m")}</div>
  <div class="ln">단위중량 D{sd} = {V(fmt(uw,3))} kg/m</div>
  <div class="ln">총 중량 = {VG(fmt(tot,3))} × {VG(fmt(uw,3))} = <span class="final-val">{fmt(wt,3)} kg</span></div>
</div>""")

        total_req += req

    tl      = result_df['총길이(m)'].sum()
    tw      = result_df['총중량(kg)'].sum()
    tt      = result_df['권수'].sum()
    ts      = result_df['이음수'].sum()
    t_std   = int(result_df['기준철근수(본)'].sum())

    rows.append(f"""
<div class="sec">5. 최종 집계</div>
<table class="sum">
  <thead><tr><th>항목</th><th>수량</th><th>단위</th></tr></thead>
  <tbody>
    <tr><td>콘크리트 체적</td><td class="tv">{fmt(concrete_vol,3)}</td><td>m³</td></tr>
    <tr><td>나선근 총 권수</td><td class="tv">{fmt(tt,1)}</td><td>회</td></tr>
    <tr><td>나선근 소요 길이</td><td class="tv">{fmt(total_req,3)}</td><td>m</td></tr>
    <tr><td>기준철근 수량</td><td class="tv">{t_std}</td><td>본</td></tr>
    <tr><td>이음 추가 길이</td><td class="tv">{fmt(tl-total_req,3)}</td><td>m</td></tr>
    <tr class="tr-hi"><td>나선근 총 길이</td><td class="tv">{fmt(tl,3)}</td><td>m</td></tr>
    <tr class="tr-fin"><td>나선근 총 중량</td><td class="tv">{fmt(tw,3)}</td><td>kg</td></tr>
  </tbody>
</table>
</div></div>""")

    return "\n".join(rows)


def build_report_text(result_df, edited_seg, edited_mr, col_dia, pile_len, cover, main_dia,
                      std_length, lap_splice, concrete_vol):
    from datetime import datetime
    now   = datetime.now().strftime("%Y-%m-%d %H:%M")
    std_m = std_length / 1000
    lap_m = lap_splice / 1000
    eff_m = std_m - lap_m
    W = 62
    lines = []
    lines.append("=" * W)
    lines.append("  나선철근 물량 산출 계산서")
    lines.append("  Pile Spiral Rebar Quantity Calculation")
    lines.append(f"  작성일시: {now}")
    lines.append("=" * W)

    lines.append("\n1. 기본 제원")
    lines.append("-" * W)
    lines.append(f"  말뚝 직경      D  = {fmt(col_dia,0)} mm")
    lines.append(f"  콘크리트 길이  H  = {fmt(pile_len,0)} mm  =  {fmt(pile_len/1000,3)} m")
    lines.append(f"  피복 두께      c  = {fmt(cover,0)} mm")
    lines.append(f"  기준 주철근    Dm = D{main_dia}")
    lines.append(f"  단선 길이      Ls = {fmt(std_length,0)} mm  =  {fmt(std_m,3)} m")
    lines.append(f"  이음장 길이    Ll = {fmt(lap_splice,0)} mm  =  {fmt(lap_m,3)} m")
    lines.append(f"  유효 단선 길이 Le = Ls - Ll = {fmt(std_m,3)} - {fmt(lap_m,3)} = {fmt(eff_m,3)} m")

    lines.append("\n2. 콘크리트 체적 (말뚝 전체)")
    lines.append("-" * W)
    lines.append(f"  V = π/4 × D² × H")
    lines.append(f"    = π/4 × {fmt(col_dia,0)}² × {fmt(pile_len,0)}")
    lines.append(f"    = {fmt(concrete_vol,3)} m³")

    if not edited_mr.empty:
        lines.append("\n3. 주철근 배치")
        lines.append("-" * W)
        for li, lr in edited_mr.iterrows():
            ld, ln, lc = int(lr['직경(mm)']), int(lr['개수']), float(lr['피복(mm)'])
            rm = col_dia / 2 - lc - ld / 2
            lines.append(f"  Layer {li+1}: D{ld} × {ln}본  피복 {fmt(lc,0)} mm")
            lines.append(f"    배치반경 = D/2 - c - d/2")
            lines.append(f"            = {fmt(col_dia/2,0)} - {fmt(lc,0)} - {fmt(ld/2,1)} = {fmt(rm,1)} mm")

    lines.append("\n4. 구간별 나선철근 산출")
    lines.append("-" * W)
    total_req = 0
    for i, row in result_df.iterrows():
        seg      = edited_seg[edited_seg['구간명'] == row['구간명']].iloc[0]
        h_mm     = float(seg['높이(mm)'])
        pitch    = float(seg['피치(mm)'])
        sd       = int(seg['나선근D'])
        rad      = row['유효반경(mm)']
        req      = row['소요길이(m)']
        std_cnt  = int(row['기준철근수(본)'])
        splc     = row['이음수']
        tot      = row['총길이(m)']
        uw       = row['단위중량']
        wt       = row['총중량(kg)']
        one_turn = math.sqrt((2 * math.pi * rad) ** 2 + pitch ** 2) / 1000
        turns    = h_mm / pitch

        lines.append(f"\n  ▶ {row['구간명']}  —  D{sd} 나선근 · 피치 {fmt(pitch,0)} mm · 높이 {fmt(h_mm,0)} mm")
        lines.append(f"    [ 유효반경 ]")
        lines.append(f"    r = D/2 - c + Dm/2 + Ds/2")
        lines.append(f"      = {fmt(col_dia/2,1)} - {fmt(cover,0)} + {fmt(main_dia/2,1)} + {fmt(sd/2,1)}")
        lines.append(f"      = {fmt(rad,1)} mm")
        lines.append(f"    [ 1회권 길이 ]")
        lines.append(f"    l1 = sqrt[(2*pi*r)^2 + p^2]")
        lines.append(f"       = sqrt[(2*pi*{fmt(rad,1)})^2 + {fmt(pitch,0)}^2]")
        lines.append(f"       = {fmt(one_turn,5)} m/회")
        lines.append(f"    [ 권수 ]")
        lines.append(f"    N = H_seg / p = {fmt(h_mm,0)} / {fmt(pitch,0)} = {fmt(turns,1)} 회")
        lines.append(f"    [ 소요 나선근 길이 ]")
        lines.append(f"    L_req = N x l1 = {fmt(turns,1)} x {fmt(one_turn,5)} = {fmt(req,3)} m")
        lines.append(f"    [ 이음 처리 ]")
        if splc == 0:
            lines.append(f"    L_req={fmt(req,3)} m <= Ls={fmt(std_m,3)} m  ->  이음 불필요, 수량 1본")
        else:
            lines.append(f"    L_req={fmt(req,3)} m > Ls={fmt(std_m,3)} m  ->  이음 필요")
            lines.append(f"    n = ceil[(L_req - Ll) / Le]")
            lines.append(f"      = ceil[({fmt(req,3)} - {fmt(lap_m,3)}) / {fmt(eff_m,3)}]  =  {splc+1} 본")
            lines.append(f"    이음 추가길이 = (n-1) x Ll = {splc} x {fmt(lap_m,3)} = {fmt(splc*lap_m,3)} m")
        lines.append(f"    [ 구간 결과 ]")
        lines.append(f"    기준철근수 = ceil[L_tot / Ls] = ceil[{fmt(tot,3)}/{fmt(std_m,3)}] = {std_cnt} 본")
        lines.append(f"    총 길이   = {fmt(req,3)} + {fmt(splc*lap_m,3)} = {fmt(tot,3)} m")
        lines.append(f"    단위중량   D{sd} = {fmt(uw,3)} kg/m")
        lines.append(f"    총 중량   = {fmt(tot,3)} x {fmt(uw,3)} = {fmt(wt,3)} kg")
        total_req += req

    tl    = result_df['총길이(m)'].sum()
    tw    = result_df['총중량(kg)'].sum()
    tt    = result_df['권수'].sum()
    t_std = int(result_df['기준철근수(본)'].sum())
    ts    = result_df['이음수'].sum()
    lines.append(f"\n5. 최종 집계")
    lines.append("=" * W)
    lines.append(f"  콘크리트 체적   : {fmt(concrete_vol,3)} m³")
    lines.append(f"  나선근 총 권수  : {fmt(tt,1)} 회")
    lines.append(f"  나선근 소요길이 : {fmt(total_req,3)} m")
    lines.append(f"  기준철근 수량   : {t_std} 본")
    lines.append(f"  이음 추가 길이  : {fmt(tl-total_req,3)} m")
    lines.append(f"  나선근 총 길이  : {fmt(tl,3)} m")
    lines.append(f"  나선근 총 중량  : {fmt(tw,3)} kg")
    lines.append("=" * W)
    return "\n".join(lines)


# ─── RESULT SECTION CSS ───────────────────────────────────────────────────────
st.markdown("""
<style>
.res-tabs [data-baseweb="tab-list"] {
    background:#1C1C1E !important; border:1px solid #2C2C2E !important;
    border-radius:7px !important; padding:3px !important; gap:2px !important;
    margin-bottom:0.6rem !important;
}
.res-tabs [data-baseweb="tab"] {
    background:transparent !important; border:none !important;
    border-radius:5px !important; color:#48484A !important;
    font-size:10px !important; font-weight:500 !important;
    padding:0.28rem 0.55rem !important;
}
.res-tabs [aria-selected="true"] { background:#2C2C2E !important; color:#FFFFFF !important; }
.res-tabs [data-baseweb="tab-panel"] { padding-top:0 !important; background:transparent !important; }
.vis-tabs [data-baseweb="tab-list"] {
    background:#141416 !important; border:1px solid #2C2C2E !important;
    border-radius:7px !important; padding:3px !important; gap:2px !important;
    margin-bottom:0.5rem !important;
}
.vis-tabs [data-baseweb="tab"] {
    background:transparent !important; border:none !important;
    border-radius:5px !important; color:#48484A !important;
    font-size:11px !important; font-weight:500 !important;
    padding:0.3rem 0.85rem !important;
}
.vis-tabs [aria-selected="true"] { background:#2C2C2E !important; color:#FFFFFF !important; }
.vis-tabs [data-baseweb="tab-panel"] { padding-top:0.35rem !important; background:transparent !important; }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
#  MAIN LAYOUT — 말뚝별 탭 + 비교 탭
# ═══════════════════════════════════════════════════════════════════════════════
_pile_tab_labels = [f"  {p['name']}  " for p in st.session_state.piles] + ["  비교  "]
st.markdown('<div class="vis-tabs">', unsafe_allow_html=True)
_all_tabs = st.tabs(_pile_tab_labels)
st.markdown('</div>', unsafe_allow_html=True)

def _render_pile_tab(pi, pile_obj):
    result_df    = pile_obj.get('calc_result')
    concrete_vol = pile_obj.get('calc_vol') or 0.0
    can_p        = result_df is not None and not result_df.empty
    err_p        = pile_obj.get('calc_error')
    seg_df_p     = _get_df(pile_obj['seg_data'])
    mr_df_p      = _get_df(pile_obj['mr_data'])

    col_vis, col_res = st.columns([1.72, 0.95], gap="medium")

    with col_vis:
        st.markdown(f'<div class="pg-title">{pile_obj["name"]} — Pile Spiral Rebar Calculator</div>', unsafe_allow_html=True)
        st.markdown('<div class="pg-sub">현장타설 말뚝 — 나선철근 물량 산출 및 단면 시각화</div>', unsafe_allow_html=True)

        if can_p:
            st.markdown('<div class="vis-tabs">', unsafe_allow_html=True)
            vt1, vt2, vt3 = st.tabs(["  3D 형상  ", "  2D 단면도  ", "  계산서  "])
            st.markdown('</div>', unsafe_allow_html=True)

            with vt1:
                st.markdown('<div class="panel-hd"><div class="panel-hd-title">3D 형상</div></div>', unsafe_allow_html=True)
                f3 = go.Figure(json.loads(pile_obj['calc_fig3j']))
                f3.update_layout(height=440)
                st.plotly_chart(f3, use_container_width=True,
                                config={'displayModeBar': True, 'displaylogo': False,
                                        'modeBarButtonsToRemove': ['select2d', 'lasso2d']},
                                key=f"chart3d_{pi}")
            with vt2:
                st.markdown('<div class="panel-hd"><div class="panel-hd-title">2D 단면도 &nbsp;<span style="font-weight:400;color:#3A3A3C;">좌: 횡단면 · 우: 종단면</span></div></div>', unsafe_allow_html=True)
                f2 = go.Figure(json.loads(pile_obj['calc_fig2j']))
                f2.update_layout(height=640)
                st.plotly_chart(f2, use_container_width=True,
                                config={'displayModeBar': True, 'displaylogo': False,
                                        'modeBarButtonsToRemove': ['select2d', 'lasso2d']},
                                key=f"chart2d_{pi}")
            with vt3:
                _rh = build_report(result_df, seg_df_p, mr_df_p,
                                   pile_obj['col_dia'], pile_obj['pile_len'], pile_obj['cover'],
                                   pile_obj['main_dia'], pile_obj['std_length'], pile_obj['lap_splice'],
                                   concrete_vol)
                components.html(_rh, height=860, scrolling=True)
        else:
            if err_p:
                st.markdown(f'<div style="background:#1A000A;border:1px solid #3A0015;border-radius:8px;padding:0.75rem 1rem;color:#FF375F;font-size:11px;margin-bottom:0.5rem;">계산 오류: {err_p}</div>', unsafe_allow_html=True)
            st.markdown('<div style="height:760px;display:flex;align-items:center;justify-content:center;background:#1C1C1E;border:1px solid #2C2C2E;border-radius:10px;"><div style="color:#2C2C2E;font-size:12px;">← 사이드바에서 이 말뚝을 선택하고 ▶ 계산 실행을 누르세요</div></div>', unsafe_allow_html=True)

    with col_res:
        st.markdown('<div style="height:2.1rem;"></div>', unsafe_allow_html=True)
        if can_p:
            st.markdown('<div class="res-tabs">', unsafe_allow_html=True)
            rt1, rt2 = st.tabs(["  요약  ", "  계산서  "])
            st.markdown('</div>', unsafe_allow_html=True)

            with rt1:
                st.markdown(f"""
                <div class="metric-box">
                    <div class="metric-lbl">콘크리트 체적 (전체 원기둥)</div>
                    <div class="metric-val">{fmt(concrete_vol,2)}</div>
                    <div class="metric-unit">m³ &nbsp;·&nbsp; D{fmt(pile_obj['col_dia'],0)} × H{fmt(pile_obj['pile_len'],0)} mm</div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown('<div style="font-size:9px;color:#48484A;letter-spacing:0.07em;text-transform:uppercase;margin:1rem 0 0.28rem;">구간별 나선철근 상세</div>', unsafe_allow_html=True)

                has_new_cols = '나선철근직경(mm)' in result_df.columns

                if has_new_cols:
                    for si, srow in result_df.iterrows():
                        dot = SEG_COLORS[si % len(SEG_COLORS)]
                        st.markdown(f"""
                        <div class="seg-card">
                            <div class="seg-title"><span class="seg-dot" style="background:{dot};"></span>{srow['구간명']}</div>
                            <div class="seg-grid">
                                <span class="sg-l">나선철근 직경</span><span class="sg-v">D{int(srow['나선철근직경(mm)'])}</span>
                                <span class="sg-l">피치</span><span class="sg-v">{fmt(srow['피치(mm)'],0)} mm</span>
                                <span class="sg-l">기준철근 개수</span><span class="sg-v">{int(srow['기준철근수(본)'])} 본</span>
                                <span class="sg-l">이음길이 (devlength)</span><span class="sg-v">{fmt(pile_obj['lap_splice'],0)} mm</span>
                                <span class="sg-l">나선철근 R×2</span><span class="sg-v">{fmt(srow['나선철근R*2(mm)'],1)} mm</span>
                                <span class="sg-l">기준철근 길이</span><span class="sg-v">{fmt(srow['기준철근길이(m)'],3)} m</span>
                                <span class="sg-l">나선철근 소요길이</span><span class="sg-v">{fmt(srow['소요길이(m)'],3)} m</span>
                                <span class="sg-l">이음길이 합</span><span class="sg-v">{fmt(srow['이음길이합(m)'],3)} m</span>
                                <span class="sg-l">총 나선철근 길이</span><span class="sg-v">{fmt(srow['총길이(m)'],3)} m</span>
                                <span class="sg-l">철근 단위중량</span><span class="sg-v">{fmt(srow['단위중량'],3)} kg/m</span>
                                <span class="sg-l">총 철근량</span><span class="sg-h">{fmt(srow['총중량(kg)'],2)} kg</span>
                            </div>
                        </div>""", unsafe_allow_html=True)
                    st.markdown('<hr>', unsafe_allow_html=True)
                    st.dataframe(result_df[['구간명','나선철근직경(mm)','피치(mm)','기준철근수(본)','기준철근길이(m)','나선철근R*2(mm)','소요길이(m)','이음길이합(m)','총길이(m)','단위중량','총중량(kg)']],
                                 use_container_width=True, hide_index=True)
                else:
                    st.markdown('<div style="background:#1A0A00;border:1px solid #3A1500;border-radius:8px;padding:0.75rem 1rem;color:#FF8C00;font-size:11px;margin-bottom:0.5rem;">⚠️ 새로운 형식으로 보려면 계산을 다시 실행해주세요.</div>', unsafe_allow_html=True)
                    for si, srow in result_df.iterrows():
                        dot = SEG_COLORS[si % len(SEG_COLORS)]
                        st.markdown(f"""
                        <div class="seg-card">
                            <div class="seg-title"><span class="seg-dot" style="background:{dot};"></span>{srow['구간명']}</div>
                            <div class="seg-grid">
                                <span class="sg-l">유효반경</span><span class="sg-v">{fmt(srow['유효반경(mm)'],1)} mm</span>
                                <span class="sg-l">권수</span><span class="sg-v">{fmt(srow['권수'],1)} 회</span>
                                <span class="sg-l">소요길이</span><span class="sg-v">{fmt(srow['소요길이(m)'],3)} m</span>
                                <span class="sg-l">기준철근수</span><span class="sg-v">{int(srow['기준철근수(본)'])} 본</span>
                                <span class="sg-l">이음수</span><span class="sg-v">{int(srow['이음수'])} 개소</span>
                                <span class="sg-l">총길이</span><span class="sg-v">{fmt(srow['총길이(m)'],3)} m</span>
                                <span class="sg-l">총중량</span><span class="sg-h">{fmt(srow['총중량(kg)'],2)} kg</span>
                            </div>
                        </div>""", unsafe_allow_html=True)
                    st.markdown('<hr>', unsafe_allow_html=True)
                    st.dataframe(result_df[['구간명','소요길이(m)','기준철근수(본)','이음수','총길이(m)','총중량(kg)']],
                                 use_container_width=True, hide_index=True)

            with rt2:
                _rt = build_report_text(result_df, seg_df_p, mr_df_p,
                                        pile_obj['col_dia'], pile_obj['pile_len'], pile_obj['cover'],
                                        pile_obj['main_dia'], pile_obj['std_length'], pile_obj['lap_splice'],
                                        concrete_vol)
                st.markdown('<div style="font-size:9px;color:#48484A;margin-bottom:0.3rem;">우측 상단 아이콘으로 전체 복사 가능</div>', unsafe_allow_html=True)
                st.code(_rt, language=None)

                _html_filename_key = f"html_filename_{pi}"
                if _html_filename_key not in st.session_state:
                    st.session_state[_html_filename_key] = f"rebar_report_{pile_obj['name']}"

                _html_filename = st.text_input(
                    "HTML 파일명 (확장자 제외)",
                    value=st.session_state[_html_filename_key],
                    key=f"{_html_filename_key}_input",
                    placeholder=f"rebar_report_{pile_obj['name']}"
                )
                st.session_state[_html_filename_key] = _html_filename if _html_filename.strip() else f"rebar_report_{pile_obj['name']}"

                st.download_button(
                    label="계산서 HTML 저장",
                    data=build_report(result_df, seg_df_p, mr_df_p,
                                      pile_obj['col_dia'], pile_obj['pile_len'], pile_obj['cover'],
                                      pile_obj['main_dia'], pile_obj['std_length'], pile_obj['lap_splice'],
                                      concrete_vol).encode("utf-8"),
                    file_name=f"{st.session_state[_html_filename_key]}.html",
                    mime="text/html", use_container_width=True,
                )
        else:
            st.markdown('<div style="color:#2C2C2E;font-size:11px;padding:0.5rem 0;">계산 후 표시</div>', unsafe_allow_html=True)

for _pi, _pile_obj in enumerate(st.session_state.piles):
    with _all_tabs[_pi]:
        _render_pile_tab(_pi, _pile_obj)

# ─── 비교 탭 ────────────────────────────────────────────────────────────────
with _all_tabs[-1]:
    _computed = [(i, p) for i, p in enumerate(st.session_state.piles) if p.get('calc_result') is not None]
    if len(_computed) < 2:
        st.markdown('<div style="height:300px;display:flex;align-items:center;justify-content:center;background:#1C1C1E;border:1px solid #2C2C2E;border-radius:10px;"><div style="color:#48484A;font-size:12px;">2개 이상의 말뚝을 계산하면 비교 결과가 표시됩니다.</div></div>', unsafe_allow_html=True)
    else:
        _comp_rows = []
        for _ci, _cp in _computed:
            _r = _cp['calc_result']
            _comp_rows.append({
                '말뚝':           _cp['name'],
                '직경 D (mm)':    _cp['col_dia'],
                '길이 H (mm)':    _cp['pile_len'],
                '피복 c (mm)':    _cp['cover'],
                '콘크리트 (m³)':  round(_cp['calc_vol'], 3),
                '총 권수 (회)':   round(_r['권수'].sum(), 1),
                '총길이 (m)':     round(_r['총길이(m)'].sum(), 3),
                '총중량 (kg)':    round(_r['총중량(kg)'].sum(), 3),
                '기준철근 (본)':  int(_r['기준철근수(본)'].sum()),
                '이음 (개소)':    int(_r['이음수'].sum()),
            })
        _cdf = pd.DataFrame(_comp_rows).set_index('말뚝')
        st.markdown('<div style="font-size:10px;font-weight:600;color:#636366;letter-spacing:0.08em;text-transform:uppercase;margin-bottom:0.5rem;">종합 비교표</div>', unsafe_allow_html=True)
        st.dataframe(_cdf.T, use_container_width=True)

        _pnames = [p['name'] for _, p in _computed]
        _colors = SEG_COLORS[:len(_pnames)]
        _weights = [p['calc_result']['총중량(kg)'].sum() for _, p in _computed]
        _lengths = [p['calc_result']['총길이(m)'].sum()  for _, p in _computed]
        _vols    = [p['calc_vol'] for _, p in _computed]

        _cc1, _cc2, _cc3 = st.columns(3)
        for _ccol, _vals, _title, _unit in [
            (_cc1, _weights, '나선근 총중량', 'kg'),
            (_cc2, _lengths, '나선근 총길이', 'm'),
            (_cc3, _vols,    '콘크리트 체적', 'm³'),
        ]:
            with _ccol:
                _fig = go.Figure(go.Bar(
                    x=_pnames, y=_vals,
                    marker_color=_colors,
                    text=[f"{v:,.1f}" for v in _vals], textposition='outside',
                    textfont=dict(size=10, color='#AEAEB2'),
                ))
                _fig.update_layout(
                    **PB, title=dict(text=f"{_title} ({_unit})", font=dict(size=10, color='#636366')),
                    height=300, margin=dict(l=10, r=10, t=35, b=10),
                    xaxis=dict(showgrid=False, color='#48484A'),
                    yaxis=dict(showgrid=True, gridcolor='#2C2C2E', color='#48484A'),
                )
                st.plotly_chart(_fig, use_container_width=True, key=f"comp_{_title}")

        st.markdown('<div style="font-size:10px;font-weight:600;color:#636366;letter-spacing:0.08em;text-transform:uppercase;margin:1rem 0 0.5rem;">구간별 총중량 비교</div>', unsafe_allow_html=True)
        _seg_fig = go.Figure()
        for _ci2, _cp2 in _computed:
            _r2 = _cp2['calc_result']
            _seg_fig.add_trace(go.Bar(
                name=_cp2['name'],
                x=_r2['구간명'].tolist(),
                y=_r2['총중량(kg)'].tolist(),
                text=[f"{v:,.1f}" for v in _r2['총중량(kg)'].tolist()],
                textposition='outside', textfont=dict(size=9),
            ))
        _seg_fig.update_layout(
            **PB, barmode='group', height=320,
            margin=dict(l=10, r=10, t=15, b=30),
            xaxis=dict(showgrid=False, color='#48484A'),
            yaxis=dict(title='kg', showgrid=True, gridcolor='#2C2C2E', color='#48484A'),
            legend=dict(bgcolor='rgba(20,20,22,0.9)', bordercolor='#2C2C2E', borderwidth=1,
                        font=dict(size=9, color='#8E8E93')),
        )
        st.plotly_chart(_seg_fig, use_container_width=True, key="comp_seg")

        # ── 구간별 상세 비교 ──────────────────────────────────────────────
        st.markdown('<hr style="border-color:#2C2C2E;margin:1.5rem 0;">', unsafe_allow_html=True)
        st.markdown('<div style="font-size:10px;font-weight:600;color:#636366;letter-spacing:0.08em;text-transform:uppercase;margin-bottom:0.5rem;">구간별 상세 비교</div>', unsafe_allow_html=True)

        # 모든 구간명 수집
        _all_sec_names = []
        for _, _cp3 in _computed:
            for sn in _cp3['calc_result']['구간명'].tolist():
                if sn not in _all_sec_names:
                    _all_sec_names.append(sn)

        _sec_sel = st.selectbox("비교 구간 선택", _all_sec_names, key="comp_sec_sel")

        # 선택 구간에 해당하는 데이터 수집
        _sec_comp_rows = []
        _sec_piles = []
        for _ci3, _cp3 in _computed:
            _r3 = _cp3['calc_result']
            _match = _r3[_r3['구간명'] == _sec_sel]
            if not _match.empty:
                _srow = _match.iloc[0]
                _sec_piles.append(_cp3['name'])
                _sec_comp_rows.append({
                    '말뚝':            _cp3['name'],
                    '나선철근직경(mm)': int(_srow['나선철근직경(mm)']),
                    '피치(mm)':        _srow['피치(mm)'],
                    '유효반경(mm)':     _srow['유효반경(mm)'],
                    '권수':            _srow['권수'],
                    '소요길이(m)':      _srow['소요길이(m)'],
                    '기준철근수(본)':    int(_srow['기준철근수(본)']),
                    '이음수':          int(_srow['이음수']),
                    '이음길이합(m)':    _srow['이음길이합(m)'],
                    '총길이(m)':       _srow['총길이(m)'],
                    '단위중량':        _srow['단위중량'],
                    '총중량(kg)':      _srow['총중량(kg)'],
                })

        if len(_sec_comp_rows) < 2:
            st.markdown('<div style="color:#48484A;font-size:11px;padding:1rem;">해당 구간이 2개 이상의 말뚝에 존재해야 비교할 수 있습니다.</div>', unsafe_allow_html=True)
        else:
            _sec_df = pd.DataFrame(_sec_comp_rows).set_index('말뚝')
            st.dataframe(_sec_df.T, use_container_width=True)

            _sec_colors = SEG_COLORS[:len(_sec_piles)]

            _sc1, _sc2, _sc3 = st.columns(3)
            for _scol, _skey, _stitle, _sunit in [
                (_sc1, '총중량(kg)',    '총중량',    'kg'),
                (_sc2, '총길이(m)',     '총길이',    'm'),
                (_sc3, '소요길이(m)',   '소요길이',  'm'),
            ]:
                with _scol:
                    _svals = [r[_skey] for r in _sec_comp_rows]
                    _sfig = go.Figure(go.Bar(
                        x=_sec_piles, y=_svals,
                        marker_color=_sec_colors,
                        text=[f"{v:,.3f}" for v in _svals], textposition='outside',
                        textfont=dict(size=10, color='#AEAEB2'),
                    ))
                    _sfig.update_layout(
                        **PB, title=dict(text=f"{_sec_sel} — {_stitle} ({_sunit})", font=dict(size=10, color='#636366')),
                        height=300, margin=dict(l=10, r=10, t=35, b=10),
                        xaxis=dict(showgrid=False, color='#48484A'),
                        yaxis=dict(showgrid=True, gridcolor='#2C2C2E', color='#48484A'),
                    )
                    st.plotly_chart(_sfig, use_container_width=True, key=f"comp_sec_{_skey}")

            _sc4, _sc5 = st.columns(2)
            for _scol2, _skey2, _stitle2 in [
                (_sc4, '기준철근수(본)', '기준철근수 (본)'),
                (_sc5, '이음수',        '이음수 (개소)'),
            ]:
                with _scol2:
                    _svals2 = [r[_skey2] for r in _sec_comp_rows]
                    _sfig2 = go.Figure(go.Bar(
                        x=_sec_piles, y=_svals2,
                        marker_color=_sec_colors,
                        text=[str(int(v)) for v in _svals2], textposition='outside',
                        textfont=dict(size=10, color='#AEAEB2'),
                    ))
                    _sfig2.update_layout(
                        **PB, title=dict(text=f"{_sec_sel} — {_stitle2}", font=dict(size=10, color='#636366')),
                        height=280, margin=dict(l=10, r=10, t=35, b=10),
                        xaxis=dict(showgrid=False, color='#48484A'),
                        yaxis=dict(showgrid=True, gridcolor='#2C2C2E', color='#48484A', dtick=1),
                    )
                    st.plotly_chart(_sfig2, use_container_width=True, key=f"comp_sec_{_skey2}")