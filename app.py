"""Public UI preview. No live business data."""
import json
from pathlib import Path
import streamlit as st
st.set_page_config(page_title="VCE | Business Hub", layout="wide", initial_sidebar_state="expanded")
profile=json.loads(Path(__file__).with_name("company_profile.json").read_text())
pages=["Overview","Projects","Deal Calculator","Cost Center","Finance","Banking","Investors","Vendor Bank","Bidding","Invoices","Communications","Tasks","Calendar","Documents","Partners","AI Assistant","Automations","Settings"]
with st.sidebar:
    st.markdown("## VCE")
    st.caption("BUSINESS HUB")
    page=st.radio("Workspace",pages,label_visibility="collapsed")
    st.divider()
    dark=st.toggle("Dark appearance")
    st.link_button("Company website",profile["website"])
bg,fg,panel,line=("#101827","#eaf0fa","#192638","#34455c") if dark else ("#f1f5f9","#142b46","#ffffff","#dce5ef")
st.markdown(f"""<style>
.stApp {{background:{bg};color:{fg};}}
[data-testid="stSidebar"] {{background:#10233f;}}
[data-testid="stSidebar"] * {{color:#e1ebf8!important;}}
[data-testid="stSidebar"] [role="radiogroup"] {{gap:0.45rem;}}
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] {{display:none;}}
[data-testid="stHeader"] {{background:transparent;}}
.block-container {{max-width:1440px;padding-top:2rem;}}
h1,h2,h3,p,label {{color:{fg};}}
[data-testid="stVerticalBlockBorderWrapper"] {{background:{panel};border-radius:14px;}}
.hero {{background:linear-gradient(120deg,#10233f,#24517c);border-radius:18px;padding:28px;color:white;}}
.hero p,.hero h2 {{color:white;margin:0;}}
.hero-grid {{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;border-top:1px solid #ffffff40;margin-top:22px;padding-top:18px;}}
.hero-grid small {{color:#c6d8ef;display:block;}}
.hero-grid strong {{font-size:25px;}}
@media(max-width:800px) {{.hero-grid {{grid-template-columns:repeat(2,1fr);}}}}
</style>""",unsafe_allow_html=True)
top,tools=st.columns([3,2])
with top:
    st.caption("VISION CORE ENTERPRISE  /  "+page.upper())
with tools:
    search=st.text_input("Search workspaces",placeholder="Search modules…",label_visibility="collapsed")
    if search:
        st.write(" · ".join(p for p in pages if search.lower() in p.lower()) or "No matching workspace")
if page=="Overview":
    st.title("Business overview")
    st.caption("Executive command center • Public preview • No live data")
    a,b=st.columns([3,2])
    with a:
        period=st.selectbox("Reporting period",["This month","This quarter","This year","All time"])
    with b:
        with st.popover("Customize dashboard"):
            widgets=st.multiselect("Visible sections",["Financial performance","Action center","Project portfolio","Investor overview","Cash flow","AI briefing"],default=["Financial performance","Action center","Project portfolio","Investor overview","Cash flow","AI briefing"])
    st.markdown("""<div class="hero"><p>BUSINESS POSITION</p><h2>Executive financial overview</h2><div class="hero-grid"><div><small>Available cash</small><strong>—</strong></div><div><small>Net business profit</small><strong>—</strong></div><div><small>Capital invested</small><strong>—</strong></div><div><small>Projected returns</small><strong>—</strong></div></div></div>""",unsafe_allow_html=True)
    left,right=st.columns([2,1])
    with left:
        if "Financial performance" in widgets:
            with st.container(border=True):
                st.subheader("Financial performance")
                st.caption(period+" • Awaiting verified financial records")
                st.markdown("""<svg viewBox="0 0 600 155" width="100%" xmlns="http://www.w3.org/2000/svg"><g stroke="#94a3b8" stroke-opacity=".35"><path d="M15 20H585 M15 60H585 M15 100H585 M15 140H585"/></g><text x="300" y="85" text-anchor="middle" fill="#8495ab" font-size="15">No financial series connected</text></svg>""",unsafe_allow_html=True)
        if "Project portfolio" in widgets:
            with st.container(border=True):
                st.subheader("Project portfolio")
                for col,name in zip(st.columns(3),["Acquisition","Renovation","Sale"]):
                    col.metric(name,sum(p["Stage"]==name for p in st.session_state.get("demo_projects",[])))
                st.caption("Demo project counts • Session only")
        if "Cash flow" in widgets:
            with st.container(border=True):
                st.subheader("Cash flow")
                c,d=st.columns(2)
                c.metric("Incoming","—")
                d.metric("Outgoing","—")
    with right:
        if "Action center" in widgets:
            with st.container(border=True):
                st.subheader("Action center")
                for label in ["Approvals","Upcoming deadlines","Outstanding invoices"]:
                    st.write(label+"  ·  —")
                st.caption("Live alerts not connected.")
        if "Investor overview" in widgets:
            with st.container(border=True):
                st.subheader("Investor overview")
                st.metric("Contributed capital","—")
                st.metric("Distributions","—")
        if "AI briefing" in widgets:
            with st.container(border=True):
                st.subheader("Executive briefing")
                st.caption("Business insights will appear when authorized data and AI are connected.")
elif page=="Projects":
    st.title("Project portfolio")
    st.info("Demo workspace: use fictional information only. Records last for this browser session.")
    records=st.session_state.setdefault("demo_projects",[])
    with st.form("new_demo_project",clear_on_submit=True):
        name=st.text_input("Demo project name")
        stage=st.selectbox("Stage",["Acquisition","Renovation","Sale","Closed"])
        budget=st.number_input("Renovation budget ($)",min_value=0.0,step=1000.0)
        if st.form_submit_button("Add demo project"):
            if name.strip():
                records.append({"Project":name.strip(),"Stage":stage,"Budget":budget})
            else:
                st.warning("Enter a project name.")
    if records:
        st.dataframe(records,use_container_width=True,hide_index=True)
        index=st.selectbox("Update project",range(len(records)),format_func=lambda i:records[i]["Project"])
        stage=st.selectbox("New stage",["Acquisition","Renovation","Sale","Closed"],key="update_stage")
        if st.button("Update stage"):
            records[index]["Stage"]=stage
            st.rerun()
elif page=="Cost Center":
    st.title("Renovation cost estimator")
    st.caption("Demo estimate • Not connected to the private Cost Center.")
    rows=st.data_editor([{"Item":"Flooring","Quantity":0.0,"Unit cost":0.0},{"Item":"Painting","Quantity":0.0,"Unit cost":0.0}],num_rows="dynamic",hide_index=True,key="demo_cost_rows",column_config={"Quantity":st.column_config.NumberColumn(min_value=0.0),"Unit cost":st.column_config.NumberColumn(min_value=0.0)})
    subtotal=sum(max(0,float(row.get("Quantity") or 0))*max(0,float(row.get("Unit cost") or 0)) for row in rows)
    contingency=st.number_input("Contingency (%)",0.0,100.0,10.0)
    st.metric("Estimated renovation total",f"${subtotal*(1+contingency/100):,.2f}")
elif page=="Tasks":
    st.title("Task center")
    st.info("Demo tasks only; no persistent storage or external notifications.")
    tasks=st.session_state.setdefault("demo_tasks",[])
    with st.form("demo_task",clear_on_submit=True):
        name=st.text_input("Task")
        due=st.date_input("Due date")
        if st.form_submit_button("Add task") and name.strip():
            tasks.append({"name":name.strip(),"due":str(due),"done":False})
    for i,task in enumerate(tasks):
        task["done"]=st.checkbox(task["name"]+" · "+task["due"],value=task["done"],key=f"demo_task_{i}")
    st.caption(f"{sum(not t['done'] for t in tasks)} open tasks")
elif page=="Partners":
    st.title("Partners & company contacts")
    st.write(profile["company"])
    st.link_button("Website",profile["website"])
    st.write(profile["phone"],profile["email"])
    for partner in profile["partners"]:
        with st.container(border=True):
            st.subheader(partner["name"])
            st.link_button("Visit website",partner["website"])
else:
    st.title(page)
    st.caption("Workspace preview • Functionality not yet connected")
