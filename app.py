"""UI prototype only. No production data or authentication integration."""
import json
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="VCE Business Hub", page_icon="🏢", layout="wide")
profile = json.loads(Path(__file__).with_name("company_profile.json").read_text())
modules = {
    "Overview": ["Executive Dashboard"],
    "Real Estate": ["Deal Calculator", "Projects", "Cost Center"],
    "Finance": ["Accounting", "Banking", "Investors"],
    "Operations": ["Vendor Bank", "Bidding", "Invoices", "Communications", "Tasks", "Calendar"],
    "Resources": ["Documents", "Partners"],
    "Administration": ["AI Assistant", "Automations", "Settings"],
}
with st.sidebar:
    st.title("VCE")
    st.caption("BUSINESS HUB · Development preview")
    group = st.selectbox("Workspace", list(modules))
    page = st.radio("Navigation", modules[group], label_visibility="collapsed")
    theme = st.radio("Appearance", ["Light", "Dark"], horizontal=True)
    st.divider()
    st.link_button("Company website", profile["website"])
    st.caption(profile["phone"])
    st.caption(profile["email"])
dark = theme == "Dark"
bg, fg, panel, border = ("#101827","#f1f5f9","#192538","#334155") if dark else ("#f5f7fb","#172b46","#ffffff","#dce3ed")
st.markdown(f"""<style>
.stApp {{background:{bg};color:{fg};}}
[data-testid="stSidebar"] {{background:{panel};}}
[data-testid="stMetric"] {{background:{panel};border:1px solid {border};padding:20px;border-radius:14px;}}
h1,h2,h3,p,label,[data-testid="stMetricValue"] {{color:{fg};}}
.block-container {{padding-top:2rem;max-width:1440px;}}
</style>""", unsafe_allow_html=True)
st.caption("VISION CORE ENTERPRISE / " + group.upper())
st.title(page)
st.info("Development preview · Not connected to live financial or property data.")
if page == "Executive Dashboard":
    st.write("Your business, projects and finances in one place.")
    widgets = ["Company cash", "Business profit", "Active projects", "Projected profit", "Investor capital", "Outstanding invoices", "Portfolio ROI", "Available capital"]
    selected = st.multiselect("Dashboard widgets", widgets, default=widgets)
    for i in range(0, len(selected), 4):
        cols = st.columns(4)
        for col, label in zip(cols, selected[i:i+4]):
            col.metric(label, "—", help="Live data connection pending")
    left, right = st.columns(2)
    with left:
        st.subheader("Project overview")
        st.caption("Project integration pending.")
    with right:
        st.subheader("Requires attention")
        st.caption("Task and approval integrations pending.")
elif page == "Partners":
    st.subheader("Company contacts")
    st.write(profile["company"])
    st.link_button("Official website", profile["website"])
    st.write("Phone: " + profile["phone"])
    st.write("Email: " + profile["email"])
    st.subheader("Partner directory")
    st.caption("Directory entries require confirmation before external publication.")
    for partner in profile["partners"]:
        with st.container(border=True):
            st.subheader(partner["name"])
            st.link_button("Visit partner website", partner["website"])
else:
    st.subheader("Module planned")
    st.write("This workspace is reserved for the next implementation phase. No live actions are enabled.")
