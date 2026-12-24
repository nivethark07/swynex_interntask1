import json
from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "practice-data.json"
MATRIX = ROOT / "outputs" / "intent-matrix.csv"
VALIDATION = ROOT / "outputs" / "validation-results.csv"

st.set_page_config(page_title="IntentIQ | Support Analytics", page_icon="✦", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background: radial-gradient(circle at 75% 0%, #24104c 0%, #0b0b18 42%, #080811 100%); color:#f5f2ff;}
section[data-testid="stSidebar"] {background:linear-gradient(180deg,#17102d,#0d0c19); border-right:1px solid #30204e;}
.block-container {padding-top:1.7rem; max-width:1500px;}
h1,h2,h3 {color:#fbf9ff !important; letter-spacing:-.4px;}
p, label, span {color:#c9c3dc;}
[data-testid="stMetric"] {background:linear-gradient(145deg,#21143a,#151225); border:1px solid #39265b; padding:17px 18px; border-radius:17px; box-shadow:0 8px 26px #0005;}
[data-testid="stMetricLabel"] {color:#aaa0c7 !important;}
[data-testid="stMetricValue"] {color:#fff !important;}
div[data-testid="stDataFrame"] {border:1px solid #35264f; border-radius:14px; overflow:hidden;}
.stSelectbox div[data-baseweb="select"] > div, .stTextInput input {background:#171329;color:white;border-color:#463064;}
div.stButton > button {background:linear-gradient(90deg,#7545e8,#b13be7);color:white;border:0;border-radius:10px;font-weight:700;}
.panel {background:linear-gradient(145deg,#1a1430,#11101f); border:1px solid #33244f; padding:18px 20px; border-radius:17px; margin-bottom:12px;}
.small-muted {color:#a99fbd;font-size:13px;}
.pill {display:inline-block;background:#2c1d49;color:#d7baff;border:1px solid #6540a0;border-radius:30px;padding:5px 11px;font-size:12px;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    with open(DATA, encoding="utf-8") as f:
        records = json.load(f)
    return pd.DataFrame(records)

df = load_data()
matrix = pd.read_csv(MATRIX)
validation = pd.read_csv(VALIDATION)

with st.sidebar:
    st.markdown("## ✦ IntentIQ")
    st.caption("SUPPORT KNOWLEDGE ANALYTICS")
    page = st.radio("WORKSPACE", ["Overview", "Intent Explorer", "Validation Lab", "Dataset"])
    st.markdown("---")
    st.markdown("### Data source")
    st.markdown('<span class="pill">24 fictional cases</span>', unsafe_allow_html=True)
    st.caption("Local practice dataset · Task 01")
    st.markdown("---")
    st.caption("Built for AI Internship · Curriculum V2")

st.markdown("# Support Intelligence Dashboard")
st.markdown('<div class="small-muted">Intent mapping · Verified responses · Safe abstention · Validation evidence</div>', unsafe_allow_html=True)
st.write("")

if page == "Overview":
    counts = df["intent"].value_counts()
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total test records", f"{len(df):,}", "Practice dataset")
    c2.metric("Intent groups", f"{df.intent.nunique()}", "Mapped categories")
    c3.metric("Answerable / routed", f"{(df.expected_action != 'abstain').sum()}", "Verified guidance")
    c4.metric("Safe abstentions", f"{(df.expected_action == 'abstain').sum()}", "Privacy-aware")
    st.write("")
    left,right = st.columns([1.55,1])
    with left:
        st.markdown("### Intent distribution")
        fig = px.bar(counts.rename_axis("Intent").reset_index(name="Cases"), x="Intent", y="Cases",
                     color="Intent", color_discrete_sequence=["#9b5de5","#27c2b8","#f5b942"])
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                          showlegend=False, margin=dict(l=10,r=10,t=20,b=10), height=330,
                          xaxis_title="", yaxis_title="Number of cases")
        fig.update_traces(marker_line_width=0, marker_cornerradius=8)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("### Expected action mix")
        action_counts = df["expected_action"].value_counts()
        fig2 = go.Figure(data=[go.Pie(labels=action_counts.index, values=action_counts.values, hole=.68,
            marker=dict(colors=["#8b5cf6","#24c6b7","#f4b942"], line=dict(color="#171329",width=3)),
            textinfo="percent", textfont=dict(color="white",size=13))])
        fig2.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                           showlegend=True, legend=dict(font=dict(color="#cfc7e4")), margin=dict(l=5,r=5,t=20,b=5), height=330)
        st.plotly_chart(fig2, use_container_width=True)
    st.markdown("### Intent coverage")
    for _,r in matrix.iterrows():
        with st.container():
            st.markdown(f'<div class="panel"><b>{r["intent"].title()}</b><br><span class="small-muted">{r["answer_policy"]}</span><br><br><span class="pill">Action: {r["expected_action"]}</span></div>', unsafe_allow_html=True)
    st.markdown("### Validation health")
    passed = int((validation.pass_fail == "PASS").sum())
    st.progress(passed / max(len(validation),1), text=f"{passed} of {len(validation)} validation cases passed")

elif page == "Intent Explorer":
    st.markdown("### Explore intent definitions")
    selected = st.selectbox("Choose an intent", matrix.intent.tolist())
    row = matrix[matrix.intent == selected].iloc[0]
    count = int((df.intent == selected).sum())
    a,b = st.columns(2)
    with a:
        st.markdown(f'<div class="panel"><div class="small-muted">INTENT GROUP</div><h2>{selected.title()}</h2><span class="pill">{count} source records</span><hr><b>Example question</b><p>{row.sample_question}</p><b>Expected answer</b><p>{row.expected_answer}</p><b>Expected action</b><p>{row.expected_action}</p></div>', unsafe_allow_html=True)
    with b:
        st.markdown(f'<div class="panel"><b>Answer policy</b><p>{row.answer_policy}</p><hr><b>Abstention rule</b><p>{row.abstention_rule}</p></div>', unsafe_allow_html=True)
    st.markdown("#### Matching source cases")
    st.dataframe(df[df.intent == selected], use_container_width=True, hide_index=True)

elif page == "Validation Lab":
    st.markdown("### Validation evidence")
    st.caption("Normal input · Missing input · Constraint violation")
    passed = int((validation.pass_fail == "PASS").sum())
    x,y,z = st.columns(3)
    x.metric("Checks executed", len(validation))
    y.metric("Passed", passed)
    z.metric("Failed", len(validation)-passed)
    st.dataframe(validation, use_container_width=True, hide_index=True)
    st.markdown("#### Try a safe response check")
    question = st.text_input("Enter a sample question", placeholder="e.g. How do I reset access?")
    intent = st.selectbox("Select mapped intent", matrix.intent.tolist())
    if st.button("Evaluate sample"):
        from src.intent_engine import handle_question
        record = df[df.intent == intent].iloc[0].to_dict()
        result = handle_question(question, record)
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.write("**Decision:**", result["action"])
        st.write("**Response:**", result["answer"] or "No response generated.")
        st.caption(result["reason"])
        st.markdown('</div>', unsafe_allow_html=True)

else:
    st.markdown("### Practice dataset")
    f1,f2 = st.columns(2)
    with f1:
        intent_filter = st.multiselect("Filter by intent", sorted(df.intent.unique()), default=sorted(df.intent.unique()))
    with f2:
        action_filter = st.multiselect("Filter by expected action", sorted(df.expected_action.unique()), default=sorted(df.expected_action.unique()))
    filtered = df[df.intent.isin(intent_filter) & df.expected_action.isin(action_filter)]
    st.caption(f"Showing {len(filtered)} of {len(df)} records")
    st.dataframe(filtered, use_container_width=True, hide_index=True)
    st.download_button("Download filtered CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered-practice-data.csv", "text/csv")
