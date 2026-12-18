"""Public UI preview. No live business data."""
import json
from html import escape
from pathlib import Path
import streamlit as st
st.set_page_config(page_title="VCE | Business Hub", layout="wide", initial_sidebar_state="expanded")
profile=json.loads(Path(__file__).with_name("company_profile.json").read_text())
pages=["Overview","Projects","Deal Calculator","Cost Center","Finance","Banking","Investors","Vendor Bank","Bidding","Invoices","Communications","Tasks","Calendar","Documents","Partners","AI Assistant","Automations","Settings"]
requested_page=st.query_params.get("page","Overview")
if requested_page not in pages:
    requested_page="Overview"
def remember_page():
    st.query_params["page"]=st.session_state["workspace_nav"]
if st.session_state.pop("overview_go_projects",False):
    st.session_state["workspace_nav"]="Projects"
with st.sidebar:
    st.markdown("## VCE")
    st.caption("BUSINESS HUB")
    icons=dict(zip(pages,["▦","🏠","🧮","🛠","💵","🏦","👥","🚚","⚖","🧾","✉","☑","📅","📁","🤝","✦","⚙","⚙"]))
    page=st.radio("Workspace",pages,index=pages.index(requested_page),key="workspace_nav",on_change=remember_page,format_func=lambda p:icons[p]+"  "+p,label_visibility="collapsed")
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
h1,h2,h3 {{color:{fg};}}
[data-testid="stMain"] [data-baseweb="input"],[data-testid="stMain"] [data-baseweb="select"] > div,[data-testid="stMain"] textarea {{background:{panel}!important;color:{fg}!important;border-color:{line}!important;}}
[data-testid="stMain"] input,[data-testid="stMain"] textarea,[data-testid="stMain"] [data-baseweb="select"] span {{color:{fg}!important;}}
[data-testid="stMain"] input::placeholder {{color:#8495ab!important;}}
[data-testid="stMain"] button[kind="secondary"],[data-testid="stMain"] button[kind="secondaryFormSubmit"] {{background:{panel};color:{fg};border:1px solid {line};}}
[data-testid="stMain"] button[kind="primary"],[data-testid="stMain"] button[kind="primaryFormSubmit"] {{background:#24517c;color:white;}}
[data-testid="stAlert"] p,[data-testid="stAlert"] span {{color:inherit!important;}}
[data-testid="stMain"] [data-testid="stWidgetLabel"] p {{color:{fg};}}
[data-testid="stMain"] [data-testid="stMarkdownContainer"] > p {{color:{fg};}}
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] > p {{color:inherit!important;}}
[data-testid="stSidebar"] [role="radio"] > div:first-child {{display:none;}}

[data-testid="stVerticalBlockBorderWrapper"] {{background:{panel};border-radius:14px;}}
.hero {{background:linear-gradient(120deg,#10233f,#24517c);border-radius:18px;padding:28px;color:white;}}
.hero p,.hero h2 {{color:white;margin:0;}}
.hero-grid {{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;border-top:1px solid #ffffff40;margin-top:22px;padding-top:18px;}}
.hero-grid small {{color:#c6d8ef;display:block;}}
.hero-grid strong {{font-size:25px;}}
@media(max-width:800px) {{.hero-grid {{grid-template-columns:repeat(2,1fr);}}}}

/* Explicit foreground colors override inherited markdown colors inside controls. */
[data-testid="stMain"] button[kind="primary"],[data-testid="stMain"] button[kind="primaryFormSubmit"],
[data-testid="stMain"] button[kind="primary"] *,[data-testid="stMain"] button[kind="primaryFormSubmit"] * {{color:#ffffff!important;}}
[data-testid="stMain"] button[kind="secondary"],[data-testid="stMain"] button[kind="secondaryFormSubmit"],
[data-testid="stMain"] button[kind="secondary"] *,[data-testid="stMain"] button[kind="secondaryFormSubmit"] * {{color:{fg}!important;}}
[data-testid="stMain"] [data-testid="stCaptionContainer"] p {{color:{"#b8c8dc" if dark else "#526477"}!important;}}
[data-testid="stMain"] [data-testid="stMetricLabel"] *,[data-testid="stMain"] [data-testid="stMetricValue"] *,[data-testid="stMain"] [data-testid="stExpander"] summary * {{color:{fg}!important;}}
[data-testid="stMain"] [data-baseweb="input"] input::placeholder,[data-testid="stMain"] textarea::placeholder {{color:{"#aebed0" if dark else "#596b80"}!important;opacity:1;}}
[data-testid="stMain"] a:not([role="button"]) {{color:{"#93c5fd" if dark else "#174e82"};}}
</style>""",unsafe_allow_html=True)
top,tools=st.columns([3,2])
with top:
    st.caption("VISION CORE ENTERPRISE  /  "+page.upper())
with tools:
    search=st.text_input("Search workspaces",placeholder="Search modules…",label_visibility="collapsed")
    if search:
        st.write(" · ".join(p for p in pages if search.lower() in p.lower()) or "No matching workspace")
if page=="Overview":
    st.title("Project overview")
    records=st.session_state.get("demo_projects",[])
    current=[p for p in records if p.get("Stage")!="Closed"]
    left,right=st.columns([2,1])
    with left:
        with st.container(border=True):
            st.subheader("Current project progress")
            if current:
                idx=st.selectbox("Current project",range(len(current)),format_func=lambda i:current[i]["Project"])
                p=current[idx]
                progress=p.get("Progress")
                if progress is None:
                    st.info("Set the actual completion percentage in Projects to display progress.")
                else:
                    progress=max(0,min(100,float(progress)))
                    st.markdown(f'<div style="display:flex;align-items:center;justify-content:center;gap:28px;flex-wrap:wrap;padding:16px"><svg width="230" height="230" viewBox="0 0 120 120"><circle cx="60" cy="60" r="45" fill="none" stroke="#e6a23c" stroke-width="18"/><circle cx="60" cy="60" r="45" fill="none" stroke="#15966b" stroke-width="18" pathLength="100" stroke-dasharray="{progress} 100" transform="rotate(-90 60 60)"/><text x="60" y="59" text-anchor="middle" fill="{fg}" font-size="20" font-weight="700">{progress:g}%</text><text x="60" y="73" text-anchor="middle" fill="{fg}" font-size="7">COMPLETE</text></svg><div><div style="color:#15966b;font-weight:700">● Completed · {progress:g}%</div><div style="color:#b77913;font-weight:700;margin-top:12px">● Remaining · {100-progress:g}%</div></div></div>',unsafe_allow_html=True)
                st.caption("Current stage: "+p.get("Stage","Not recorded"))
            else:
                st.info("No active projects recorded in this preview. Add a project in Projects to display its progress.")
            if st.button("Manage projects",key="overview_projects"):
                st.query_params["page"]="Projects"
                st.session_state["overview_go_projects"]=True
                st.rerun()
        with st.container(border=True):
            st.subheader("Project portfolio")
            stage_names=list(dict.fromkeys(p.get("Stage","Unassigned") for p in current))
            for offset in range(0,len(stage_names),3):
                for col,name in zip(st.columns(3),stage_names[offset:offset+3]):
                    col.metric(name,sum(p.get("Stage")==name for p in current))
            if not stage_names:
                st.caption("No active project stages yet.")
    with right:
        with st.container(border=True):
            st.subheader("Action center")
            st.metric("Open tasks",sum(not t.get("done") for t in st.session_state.get("demo_tasks",[])))
            st.metric("Outstanding invoices",sum(i["Outstanding"]>0 for i in st.session_state.get("demo_invoices",[])))
    st.caption("Preview project records are session-based; no private project data is connected.")
elif page=="Projects":
    st.title("Project portfolio")
    st.info("Demo workspace: use fictional information only. Records last for this browser session.")
    records=st.session_state.setdefault("demo_projects",[])
    stages=list(dict.fromkeys(["Acquisition","Renovation","Sale","Closed"]+[p["Stage"] for p in records]))
    with st.form("new_demo_project",clear_on_submit=True):
        name=st.text_input("Demo project name")
        stage=st.selectbox("Stage",stages,accept_new_options=True,help="Select an existing stage or type your own and press Enter.")
        budget=st.number_input("Renovation budget ($)",min_value=0.0,step=1000.0)
        progress=st.slider("Actual project completion (%)",0,100,0)
        if st.form_submit_button("Add demo project"):
            if name.strip() and stage and stage.strip():
                records.append({"Project":name.strip(),"Stage":stage.strip(),"Budget":budget,"Progress":progress})
            else:
                st.warning("Enter a project name.")
    if records:
        st.dataframe(records,use_container_width=True,hide_index=True)
        index=st.selectbox("Update project",range(len(records)),format_func=lambda i:records[i]["Project"])
        stage=st.selectbox("New stage",stages,index=stages.index(records[index]["Stage"]),accept_new_options=True,key="update_stage_"+str(index),help="Type any custom stage and press Enter.")
        progress=st.slider("Actual completion (%)",0,100,int(records[index].get("Progress") or 0),key="progress_"+str(index))
        if st.button("Update project") and stage and stage.strip():
            records[index]["Stage"]=stage.strip()
            records[index]["Progress"]=100 if stage=="Closed" else progress
            st.rerun()
elif page=="Deal Calculator":
    st.title("Deal Calculator")
    st.caption("The original calculator is integrated into the authenticated Business Hub. Sign in there to access saved properties and reports.")
    st.link_button("Open integrated Business Hub", "https://vce-deal-calculator.streamlit.app/",type="primary")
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
elif page=="Vendor Bank":
    vendors=st.session_state.setdefault("demo_vendors",json.loads(Path(__file__).with_name("demo_vendors.json").read_text()))
    sections=["Vendors","Add vendor","Vendor profile","Compliance","Invoices & payments"]
    requested_section=st.query_params.get("vendor_section","Vendors")
    if requested_section not in sections:
        requested_section="Vendors"
    def remember_vendor_section():
        st.query_params["vendor_section"]=st.session_state["vendor_section_nav"] or "Vendors"
    active=sum(v["Status"]=="Active" for v in vendors)
    preferred=sum(v["Status"]=="Preferred" for v in vendors)
    outstanding=sum(i["Outstanding"]>0 for i in st.session_state.get("demo_invoices",[]))
    st.markdown(f'<div style="background:linear-gradient(110deg,#10233f,#285b83);border-radius:12px;padding:14px 20px;color:white;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px"><div><div style="font-size:11px;letter-spacing:1.4px;color:#bcd5ed">SUPPLIER MANAGEMENT</div><div style="font-size:24px;font-weight:750">Vendor Bank</div></div><div style="display:flex;flex-wrap:wrap;gap:22px"><div><b style="font-size:20px">{len(vendors)}</b><div style="font-size:11px;color:#d5e4f3">Vendors</div></div><div><b style="font-size:20px">{active}</b><div style="font-size:11px;color:#d5e4f3">Active</div></div><div><b style="font-size:20px">{preferred}</b><div style="font-size:11px;color:#d5e4f3">Preferred</div></div><div><b style="font-size:20px">{outstanding}</b><div style="font-size:11px;color:#d5e4f3">Open invoices</div></div></div></div>',unsafe_allow_html=True)
    section=requested_section
    menu_icons={"Vendors":":material/groups:","Add vendor":":material/person_add:","Vendor profile":":material/contact_page:","Compliance":":material/verified_user:","Invoices & payments":":material/receipt_long:"}
    if "vendor_section" not in st.query_params:
        section=None
    if section is None:
        descriptions={"Vendors":"32 trade categories","Add vendor":"Register new vendors","Vendor profile":"Manage vendor details","Compliance":"Licenses & documents","Invoices & payments":"Financial management"}
        st.markdown('<style>.st-key-vendor_home [data-testid="stVerticalBlockBorderWrapper"]{background:linear-gradient(145deg,#ffffff,#edf4fc)!important;border:1px solid #d4e1ef!important;border-radius:16px!important;box-shadow:0 3px 12px #10233f0c}.st-key-vendor_home button{min-height:36px!important;border:0!important;background:transparent!important}.st-key-vendor_home button *{color:#17385e!important;font-weight:750!important;font-size:17px!important}.st-key-vendor_home [data-testid="stVerticalBlock"]{gap:.2rem}</style>',unsafe_allow_html=True)
        with st.container(key="vendor_home"):
            for offset in range(0,len(sections),3):
                for col,label in zip(st.columns(3),sections[offset:offset+3]):
                    with col:
                        with st.container(border=True):
                            glyph=menu_icons[label].replace(":material/","").rstrip(":")
                            paths={"groups":"<circle cx=\"12\" cy=\"7\" r=\"3\"/><path d=\"M5 21v-3a7 7 0 0 1 14 0v3M3 9a3 3 0 0 0 0 6m18-6a3 3 0 0 1 0 6\"/>","person_add":"<circle cx=\"9\" cy=\"7\" r=\"4\"/><path d=\"M2 21v-3a7 7 0 0 1 14 0v3m4-14v8m-4-4h8\"/>","contact_page":"<rect x=\"4\" y=\"2\" width=\"16\" height=\"20\" rx=\"2\"/><circle cx=\"12\" cy=\"9\" r=\"3\"/><path d=\"M7 18a5 5 0 0 1 10 0\"/>","verified_user":"<path d=\"M12 2 3 6v6c0 5 5 9 9 10 4-1 9-5 9-10V6zM8 12l3 3 5-6\"/>","receipt_long":"<path d=\"M5 3h14v18l-3-2-4 2-4-2-3 2zM8 7h8M8 11h8M8 15h5\"/>"}
                            art=paths[glyph]
                            st.markdown(f'<div style="display:flex;justify-content:center;padding:14px 0 4px"><div style="background:#dceafa;border-radius:16px;width:64px;height:64px;display:grid;place-items:center"><svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#3978b6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{art}</svg></div></div>',unsafe_allow_html=True)
                            if st.button(label,key="vendor_home_"+label,use_container_width=True):
                                st.query_params["vendor_section"]=label
                                st.query_params.pop("trade",None)
                                st.rerun()
                            st.markdown(f'<div style="text-align:center;color:#526477;font-size:13px;padding:0 0 14px">{descriptions[label]}</div>',unsafe_allow_html=True)
    else:
        if st.button("← Vendor Bank",key="vendor_home_back"):
            st.query_params.pop("vendor_section",None)
            st.query_params.pop("trade",None)
            st.rerun()

    if section=="Add vendor":
        with st.form("demo_vendor",clear_on_submit=True):
            a,b=st.columns(2)
            with a:
                name=st.text_input("Company name (fictional)")
                trade=st.selectbox("Trade",["Electrician","Plumber","Roofer","Flooring","Drywall","Painter","Demolition","Kitchen","Home Inspector","Title & Settlement","General Contractor","Insurance","Cleaning","Appliances","Landscaping","Windows & Doors","HVAC","Bathroom","Archetictural Designer","Carpenter","Handyman","Waterproofing","Gutters","Deck & Fence","Structural Engineer","Junk Removal","Attorney","Oil Tank","Mold","Pest Control","Photography","Staging","Other"])
                contact=st.text_input("Demo contact name")
                specialty=st.text_input("Specialty")
                phone=st.text_input("Demo phone")
                kind=st.selectbox("Company / Individual",["","Company","Individual"])
                email=st.text_input("Demo email")
                website=st.text_input("Website")
            with b:
                status=st.selectbox("Status",["Active","Preferred","Inactive","Blacklisted"])
                area=st.text_input("Service area")
                notes=st.text_area("Internal notes")
                estimate=st.selectbox("Free Estimate?",["","Yes","No"])
                licensed=st.text_input("Licensed In")
                quote=st.text_input("Quoted Price ($) — blank if unverified")
                source=st.text_input("Source")
                contacted=st.text_input("Who Contacted?")
            if st.form_submit_button("Add vendor",type="primary"):
                if not name.strip():
                    st.warning("Enter a company name.")
                elif any(v["Vendor"].casefold()==name.strip().casefold() for v in vendors):
                    st.warning("Vendor already exists.")
                else:
                    vendors.append({"Vendor":name.strip(),"Trade":trade,"Status":status,"Contact":contact,"Service area":area,"Notes":notes,"Specialty":specialty,"Phone":phone,"Company / Individual":kind,"Email Address":email,"Website":website,"Free Estimate?":estimate,"Licensed In":licensed,"Quoted Price ($)":quote,"Source":source,"Who Contacted?":contacted})
                    st.rerun()
    if section=="Vendor profile":
        if vendors:
            idx=st.selectbox("Select vendor",range(len(vendors)),format_func=lambda i:vendors[i]["Vendor"])
            v=vendors[idx]
            st.subheader(v["Vendor"])
            with st.form("edit_vendor"):
                statuses=list(dict.fromkeys([v["Status"],"Active","Preferred","Inactive","Blacklisted"]))
                new_status=st.selectbox("Status",statuses)
                new_notes=st.text_area("Internal notes",v.get("Notes",""))
                rating=st.slider("Internal rating",0,5,v.get("Rating",0))
                if st.form_submit_button("Save profile"):
                    v.update({"Status":new_status,"Notes":new_notes,"Rating":rating})
                    st.rerun()
            st.write("Trade:",v["Trade"])
            st.write("Service area:",v.get("Service area",""))
        else:
            st.caption("Add a vendor to view its profile.")
    if section=="Compliance":
        if vendors:
            idx=st.selectbox("Vendor",range(len(vendors)),format_func=lambda i:vendors[i]["Vendor"]+" · "+vendors[i]["Trade"],key="compliance_vendor")
            v=vendors[idx]
            vid=str(v.get("No.") or v["Trade"]+"_"+v["Vendor"])
            docs=v.setdefault("Compliance documents",{})
            kinds=["General liability insurance","Workers compensation insurance","W-9","Contractor license","Business license","Other documents"]
            st.warning("Demo only: upload fictional or redacted documents. Do not upload real W-9s, tax IDs or confidential records. Files are session-only.")
            st.caption(f"{sum(bool(docs.get(k,{}).get('files')) for k in kinds)} of {len(kinds)} document categories uploaded")
            for offset in range(0,len(kinds),2):
                for col,kind in zip(st.columns(2),kinds[offset:offset+2]):
                    with col:
                        with st.container(border=True):
                            record=docs.get(kind,{})
                            st.markdown("**"+kind+"**")
                            st.caption(f"{len(record.get('files',[]))} files · "+record.get("status","Not verified"))
                            with st.expander("Upload / manage documents"):
                                with st.form("compliance_"+vid+"_"+kind):
                                    uploads=st.file_uploader("Upload files",type=["pdf","png","jpg","jpeg","docx"],accept_multiple_files=True,key="upload_"+vid+"_"+kind)
                                    statuses=["Not verified","Verified","Expired","Not applicable"]
                                    status=st.selectbox("Status",statuses,index=statuses.index(record.get("status","Not verified")))
                                    expiry=st.date_input("Expiration date",value=record.get("expiry"),key="expiry_"+vid+"_"+kind) if kind not in ["W-9","Other documents"] else None
                                    if st.form_submit_button("Save documents",type="primary"):
                                        files=list(record.get("files",[]))
                                        for f in uploads:
                                            data=f.getvalue()
                                            if len(data)>10*1024*1024:
                                                st.warning(f.name+" exceeds 10 MB and was skipped.")
                                                continue
                                            if not any(old["name"]==f.name and old["data"]==data for old in files):
                                                files.append({"name":f.name,"data":data,"mime":f.type})
                                        docs[kind]={"files":files,"status":status,"expiry":expiry}
                                        if kind=="General liability insurance":
                                            v["Insurance"]=status
                                        elif kind=="Contractor license":
                                            v["License"]=status
                                        elif kind=="W-9":
                                            v["W9"]=bool(files)
                                        st.rerun()
                                for n,f in enumerate(record.get("files",[])):
                                    download,remove=st.columns([4,1])
                                    download.download_button(f["name"],f["data"],file_name=f["name"],mime=f["mime"],key=f"dl_{vid}_{kind}_{n}")
                                    if remove.button("Remove",key=f"rm_{vid}_{kind}_{n}"):
                                        record["files"].pop(n)
                                        if kind=="W-9":
                                            v["W9"]=bool(record["files"])
                                        st.rerun()
        else:
            st.caption("Add a vendor to track compliance.")
    if section=="Invoices & payments":
        from datetime import date
        invoices=st.session_state.setdefault("demo_invoices",[])
        st.caption("Demo ledger · Record invoices and payments; no money transfers. Use fictional or redacted documents only.")
        def invoice_status(i):
            if i["Outstanding"]<=0:
                return "Paid"
            if i.get("Due date") and i["Due date"]<date.today().isoformat():
                return "Overdue"
            return "Partially paid" if i["Paid"]>0 else "Unpaid"
        totals=st.columns(4)
        for col,label,value in zip(totals,["Invoiced","Paid","Outstanding","Overdue"],[sum(i["Amount"] for i in invoices),sum(i["Paid"] for i in invoices),sum(i["Outstanding"] for i in invoices),sum(i["Outstanding"] for i in invoices if invoice_status(i)=="Overdue")]):
            metric_color={"Invoiced":"#3978b6","Paid":"#16803c","Outstanding":"#b77913","Overdue":"#c0392b"}[label]
            if dark:
                metric_color={"Invoiced":"#93c5fd","Paid":"#86efac","Outstanding":"#fcd34d","Overdue":"#fca5a5"}[label]
            col.markdown(f'<div style="border:1px solid {line};border-top:3px solid {metric_color};background:{panel};border-radius:9px;padding:10px 14px"><div style="font-size:12px;color:{fg}">{label}</div><div style="font-size:24px;font-weight:750;color:{metric_color};margin-top:3px">${value:,.2f}</div></div>',unsafe_allow_html=True)
        with st.expander("＋ Register invoice"):
            with st.form("vendor_invoice_create",clear_on_submit=True):
                left,right=st.columns(2)
                vendor=left.selectbox("Vendor",sorted({v["Vendor"] for v in vendors}))
                reference=right.text_input("Invoice number")
                project=left.text_input("Project / property")
                category=right.text_input("Expense category")
                issued=left.date_input("Invoice date",value=date.today())
                due=right.date_input("Due date",value=date.today())
                amount=left.number_input("Invoice amount ($)",min_value=0.0,step=0.01)
                attachment=right.file_uploader("Invoice document",type=["pdf","png","jpg","jpeg"])
                description=st.text_input("Description")
                if st.form_submit_button("Save invoice",type="primary"):
                    if not reference.strip() or amount<=0 or due<issued:
                        st.warning("Enter an invoice number, positive amount and valid dates.")
                    elif any(i["Vendor"].casefold()==vendor.casefold() and i["Reference"].strip().casefold()==reference.strip().casefold() for i in invoices):
                        st.warning("Duplicate invoice number for this vendor.")
                    elif attachment and attachment.size>10*1024*1024:
                        st.warning("Maximum document size is 10 MB.")
                    else:
                        invoices.append({"Vendor":vendor,"Reference":reference.strip(),"Project":project,"Category":category,"Invoice date":issued.isoformat(),"Due date":due.isoformat(),"Description":description,"Amount":round(amount,2),"Paid":0.0,"Outstanding":round(amount,2),"Payments":[],"Document":{"name":attachment.name,"data":attachment.getvalue(),"mime":attachment.type} if attachment else None})
                        st.rerun()
        f1,f2=st.columns([2,1])
        search=f1.text_input("Find invoices",placeholder="Vendor, invoice or property")
        status=f2.selectbox("Payment status",["All","Unpaid","Partially paid","Paid","Overdue"])
        matches=[(n,i) for n,i in enumerate(invoices) if search.casefold() in " ".join(str(i.get(k,"")) for k in ["Vendor","Reference","Project"]).casefold() and (status=="All" or invoice_status(i)==status)]
        for n,i in matches:
            with st.container(border=True):
                left,right=st.columns([3,1])
                left.markdown("**"+escape(i["Vendor"])+"** · "+escape(i["Reference"]))
                left.caption((i.get("Project") or "No project")+" · "+invoice_status(i)+" · Due "+(i.get("Due date") or "Not recorded"))
                right.markdown(f'**${i["Outstanding"]:,.2f} due**')
                right.caption(f'${i["Paid"]:,.2f} / ${i["Amount"]:,.2f} paid')
                with st.expander("Invoice details / payment history"):
                    st.write("Category:",i.get("Category") or "Not recorded")
                    st.write("Description:",i.get("Description") or "Not recorded")
                    doc=i.get("Document")
                    if doc:
                        st.download_button("Download invoice",doc["data"],file_name=doc["name"],mime=doc["mime"],key=f"invoice_doc_{n}")
                    for pidx,p in enumerate(i.get("Payments",[])):
                        st.write(f'{p["Date"]} · ${p["Amount"]:,.2f} · {p["Method"]} · {p["Reference"]}')
                        receipt=p.get("Receipt")
                        if receipt:
                            st.download_button("Download receipt",receipt["data"],file_name=receipt["name"],mime=receipt["mime"],key=f"receipt_{n}_{pidx}")
                    if i["Outstanding"]>0:
                        with st.form(f"record_vendor_payment_{n}",clear_on_submit=True):
                            c,d=st.columns(2)
                            payment=c.number_input("Payment amount ($)",min_value=0.0,max_value=float(i["Outstanding"]),step=0.01)
                            paid_date=d.date_input("Payment date",value=date.today(),max_value=date.today())
                            method=c.selectbox("Payment method",["ACH","Check","Credit card","Cash","Wire","Other"])
                            ref=d.text_input("Payment reference")
                            receipt=st.file_uploader("Payment receipt",type=["pdf","png","jpg","jpeg"])
                            if st.form_submit_button("Record payment",type="primary"):
                                history=i.setdefault("Payments",[])
                                if payment<=0 or not ref.strip():
                                    st.warning("Enter a positive payment and reference.")
                                elif any(p["Reference"].casefold()==ref.strip().casefold() for p in history):
                                    st.warning("Duplicate payment reference.")
                                elif receipt and receipt.size>10*1024*1024:
                                    st.warning("Maximum receipt size is 10 MB.")
                                else:
                                    history.append({"Amount":round(payment,2),"Date":paid_date.isoformat(),"Method":method,"Reference":ref.strip(),"Receipt":{"name":receipt.name,"data":receipt.getvalue(),"mime":receipt.type} if receipt else None})
                                    i["Paid"]=round(i["Paid"]+payment,2)
                                    i["Outstanding"]=round(i["Amount"]-i["Paid"],2)
                                    st.rerun()
        if not matches:
            st.caption("No matching invoices.")
        if invoices:
            import csv,io
            out=io.StringIO()
            fields=["Vendor","Reference","Project","Category","Invoice date","Due date","Amount","Paid","Outstanding","Status"]
            writer=csv.DictWriter(out,fieldnames=fields)
            writer.writeheader()
            for i in invoices:
                row={k:i.get(k,"") for k in fields}
                row["Status"]=invoice_status(i)
                writer.writerow({k:("'"+v if isinstance(v,str) and v.startswith(("=","+","-","@")) else v) for k,v in row.items()})
            st.download_button("Export invoice register",out.getvalue(),file_name="vendor_invoices.csv",mime="text/csv")
    if section=="Vendors":
        requirements=json.loads(Path(__file__).with_name("demo_trades.json").read_text())
        def vendor_trade(v):
            raw=str(v.get("Trade") or "").strip()
            aliases={"roofing":"Roofer","windows":"Windows & Doors"}
            return aliases.get(raw.casefold(),raw or "Uncategorized")
        known={r[1].casefold():r[1] for r in requirements}
        for v in vendors:
            category=vendor_trade(v)
            if category.casefold() not in known:
                requirements.append(["",category,"Additional vendor category"])
                known[category.casefold()]=category
        selected=st.query_params.get("trade")
        if selected not in ["All vendors"]+[r[1] for r in requirements]:
            selected=None
        matches=requirements
        if not selected:
            query=st.text_input("Find a trade",placeholder="Search trades…",label_visibility="collapsed")
            matches=[r for r in requirements if query.casefold() in (r[1]+" "+r[2]).casefold()]
        if selected:
            if st.button("← All trades",key="close_trade"):
                st.query_params.pop("trade",None)
                st.rerun()
            requirement=next((r for r in requirements if r[1]==selected),None)
            linked=[v for v in vendors if selected=="All vendors" or vendor_trade(v).casefold()==selected.casefold()]
            scope=escape(requirement[2] if requirement else "")
            priority_text=escape(requirement[0] if requirement else "")
            st.markdown(f'<div style="background:linear-gradient(115deg,#10233f,#285b83);padding:14px 20px;border-radius:12px;color:white"><div style="font-size:12px;letter-spacing:2px;color:#c3d9ef">VENDOR BANK / TRADE DIRECTORY</div><div style="font-size:23px;font-weight:700;margin:4px 0">{escape(selected)}</div><div style="color:#dce9f6">{scope}</div><div style="margin-top:8px;font-size:12px">{len(linked)} VENDORS</div></div>',unsafe_allow_html=True)
            search=st.text_input("Search this trade",placeholder="Name, specialty, phone or location",key="trade_vendor_search_"+selected)
            filtered=[v for v in linked if search.casefold() in " ".join(str(v.get(k,"")) for k in ["Vendor","Specialty","Phone","Email Address","Location / Showroom"]).casefold()]
            st.caption(f"{len(filtered)} matching vendors")
            for offset in range(0,len(filtered),2):
                for col,v in zip(st.columns(2),filtered[offset:offset+2]):
                    with col:
                        with st.container(border=True):
                            name=escape(v["Vendor"])
                            try:
                                rating=max(0,min(5,int(float(v.get("Rating") or 0))))
                            except (ValueError,TypeError):
                                rating=0
                            stars="★"*rating+"☆"*(5-rating)
                            initials=escape("".join(w[0].upper() for w in v["Vendor"].split()[:2] if w))
                            category=escape(str(v.get("Trade") or selected))
                            vendor_type=escape(str(v.get("Company / Individual") or "Unspecified"))
                            specialty=escape(str(v.get("Specialty") or selected))
                            status=escape(str(v.get("Status") or "New"))
                            raw_phone=str(v.get("Phone") or "").strip()
                            raw_email=str(v.get("Email Address") or "").strip()
                            dial="".join(c for c in raw_phone if c in "0123456789+")
                            phone_link=f'<a href="tel:{escape(dial,quote=True)}" style="font-weight:700;text-decoration:none">{escape(raw_phone)}</a>' if len(dial)>=7 else '<span style="color:#64748b">Not recorded</span>'
                            from urllib.parse import quote as urlquote
                            email_link=f'<a href="mailto:{urlquote(raw_email,safe="@.+-_")}" style="font-weight:600;text-decoration:none;overflow-wrap:anywhere">{escape(raw_email)}</a>' if "@" in raw_email and not any(c.isspace() for c in raw_email) else '<span style="color:#64748b">Not recorded</span>'
                            st.markdown(f'<div style="display:flex;gap:8px;align-items:center"><div style="background:#17385e;color:white;border-radius:6px;width:28px;height:28px;display:grid;place-items:center;flex-shrink:0;font-size:11px;font-weight:700">{initials}</div><div style="flex:1;min-width:0"><div style="font-weight:800;font-size:16px;line-height:1.2;overflow-wrap:anywhere">{name} <span title="{rating}/5" style="font-size:13px;color:#b77913;white-space:nowrap">{stars}</span></div><div style="margin-top:3px;font-size:11px"><span style="color:#2563a0;font-weight:800">{category.upper()}</span> &nbsp;·&nbsp; <span style="font-weight:650">{vendor_type}</span></div></div><div style="font-size:10px;border:1px solid #9eb3c8;border-radius:10px;padding:1px 6px">{status}</div></div><div style="border-top:1px solid #9eb3c844;margin-top:6px;padding-top:5px;display:flex;flex-wrap:wrap;gap:4px 16px;align-items:center;font-size:13px"><span>☎ &nbsp;{phone_link}</span><span style="min-width:0;overflow-wrap:anywhere">✉ &nbsp;{email_link}</span></div>',unsafe_allow_html=True)
                            note_key="quick_note_"+str(v.get("No.") or v["Trade"]+"_"+v["Vendor"])
                            with st.form(note_key+"_form"):
                                note_col,save_col=st.columns([4,1],vertical_alignment="bottom")
                                note=note_col.text_input("Quick note",value=v.get("Quick Note",""),placeholder="Affordable, reliable…",max_chars=180,key=note_key)
                                if save_col.form_submit_button("Save"):
                                    v["Quick Note"]=note.strip()
                                    st.session_state.setdefault("saved_vendor_notes",{})[str(v.get("No.") or v["Trade"]+"_"+v["Vendor"])]=note.strip()
                                    st.toast("Quick note saved for this session")
                                    st.rerun()
                            with st.expander("More details"):
                                with st.form(note_key+"_profile"):
                                    fields=["Specialty","Location / Showroom","Website","Phone","Email Address","Company / Individual","Free Estimate?","Licensed In","Quoted Price ($)","Source","Who Contacted?","Notes"]
                                    edits={}
                                    edits["Rating"]=st.select_slider("Vendor rating",options=[0,1,2,3,4,5],value=rating,format_func=lambda n: "Not rated" if n==0 else "★"*n+"☆"*(5-n),key=note_key+"_rating")
                                    for i in range(0,len(fields),2):
                                        for field_col,field in zip(st.columns(2),fields[i:i+2]):
                                            edits[field]=field_col.text_input(field,value=str(v.get(field) or ""),key=note_key+"_edit_"+field)
                                    if st.form_submit_button("Save profile",type="primary"):
                                        v.update(edits)
                                        v["Service area"]=edits["Location / Showroom"]
                                        st.toast("Vendor profile updated for this session")
                                        st.rerun()
            if not filtered:
                st.caption("No matching vendors.")
            with st.expander("＋ Add vendor to "+selected) if selected!="All vendors" else st.container():
                with st.form("trade_add_"+selected,clear_on_submit=True):
                    target_trade=st.selectbox("Trade category",[r[1] for r in requirements]) if selected=="All vendors" else selected
                    name=st.text_input("Vendor name")
                    contact=st.text_input("Phone")
                    quote=st.text_input("Quoted price")
                    if st.form_submit_button("Add vendor",type="primary"):
                        if not name.strip():
                            st.warning("Enter a vendor name.")
                        elif any(v["Vendor"].casefold()==name.strip().casefold() and v["Trade"]==target_trade for v in vendors):
                            st.warning("Vendor already exists in this trade.")
                        else:
                            vendors.append({"Vendor":name.strip(),"Trade":target_trade,"Status":"New","Phone":contact,"Quoted Price ($)":quote})
                            st.rerun()
        else:
            trade_icons={"Electrician":":material/electrical_services:","Plumber":":material/plumbing:","Roofer":":material/roofing:","Flooring":":material/grid_on:","Drywall":":material/wallpaper:","Painter":":material/format_paint:","Demolition":":material/construction:","Kitchen":":material/kitchen:","Home Inspector":":material/fact_check:","Title & Settlement":":material/description:","General Contractor":":material/engineering:","Insurance":":material/verified_user:","Cleaning":":material/cleaning_services:","Appliances":":material/local_laundry_service:","Landscaping":":material/yard:","Windows & Doors":":material/window:","HVAC":":material/air:","Bathroom":":material/bathtub:","Archetictural Designer":":material/architecture:","Carpenter":":material/handyman:","Handyman":":material/build:","Waterproofing":":material/water_drop:","Gutters":":material/water:","Deck & Fence":":material/fence:","Structural Engineer":":material/engineering:","Junk Removal":":material/delete:","Attorney":":material/gavel:","Oil Tank":":material/propane_tank:","Mold":":material/science:","Pest Control":":material/pest_control:","Photography":":material/photo_camera:","Staging":":material/chair:"}
            st.markdown('<style>.st-key-trade_catalog [data-testid="stVerticalBlock"]{gap:.45rem}.st-key-trade_catalog button{min-height:88px!important;border-radius:12px!important;background:linear-gradient(145deg,#ffffff,#edf4fc)!important;color:#17385e!important;border:1px solid #d4e1ef!important;box-shadow:0 2px 5px #10233f0b;transition:all .15s}.st-key-trade_catalog button:hover{border-color:#3978b6!important;box-shadow:0 4px 12px #17385e22}.st-key-trade_catalog button p{color:#17385e!important;font-weight:650;font-size:13px;white-space:pre-line;text-align:center}.st-key-trade_catalog button [data-testid="stIconMaterial"]{font-size:26px!important;color:#245b8c!important}.st-key-trade_catalog button>div{flex-direction:column!important;gap:4px!important}.st-key-trade_catalog [data-testid="stHorizontalBlock"]{gap:.6rem}</style>',unsafe_allow_html=True)
            with st.container(key="trade_catalog"):
                group=[["","All vendors","Complete searchable directory"]]+sorted(matches,key=lambda r:r[1].casefold())
                for offset in range(0,len(group),4):
                    for col,(_,trade,scope) in zip(st.columns(4),group[offset:offset+4]):
                        with col:
                            count=sum(trade=="All vendors" or vendor_trade(v).casefold()==trade.casefold() for v in vendors)
                            if st.button(f"{trade}  ·  {count}",icon=trade_icons.get(trade,":material/groups:" if trade=="All vendors" else ":material/handyman:"),key="trade_open_"+trade,use_container_width=True,help=scope):
                                st.query_params["trade"]=trade
                                st.rerun()
                if not matches:
                    st.caption("No matching trades.")

elif page=="Bidding":
    st.title("Bid comparison")
    st.caption("Demo comparison only. No invitations or contracts are sent.")
    bids=st.data_editor([{"Vendor":"Demo A","Price":0.0,"Days":0},{"Vendor":"Demo B","Price":0.0,"Days":0}],num_rows="dynamic",hide_index=True,key="demo_bids",column_config={"Price":st.column_config.NumberColumn(min_value=0.0),"Days":st.column_config.NumberColumn(min_value=0)})
    valid=[b for b in bids if b.get("Vendor") and b.get("Price") and b["Price"]>0]
    if valid:
        best=min(valid,key=lambda b:b["Price"])
        st.metric("Lowest submitted price",f"${best['Price']:,.2f}")
        st.write("Lowest price vendor:",best["Vendor"])
        st.caption("Price alone does not determine the best bid.")
elif page=="Invoices":
    st.title("Invoice register")
    st.info("Fictional invoices only. No payments are initiated.")
    invoices=st.session_state.setdefault("demo_invoices",[])
    with st.form("demo_invoice",clear_on_submit=True):
        vendor=st.text_input("Demo vendor")
        number=st.text_input("Invoice reference")
        amount=st.number_input("Invoice amount ($)",min_value=0.0)
        paid=st.number_input("Amount paid ($)",min_value=0.0)
        if st.form_submit_button("Record invoice"):
            if not vendor.strip() or not number.strip() or amount<=0 or paid>amount:
                st.warning("Enter a vendor, reference and valid amounts.")
            elif any(i["Vendor"].casefold()==vendor.strip().casefold() and i["Reference"].casefold()==number.strip().casefold() for i in invoices):
                st.warning("Duplicate invoice reference for this vendor.")
            else:
                invoices.append({"Vendor":vendor.strip(),"Reference":number.strip(),"Amount":amount,"Paid":paid,"Outstanding":amount-paid})
    a,b,c=st.columns(3)
    a.metric("Invoiced",f"${sum(i['Amount'] for i in invoices):,.2f}")
    b.metric("Paid",f"${sum(i['Paid'] for i in invoices):,.2f}")
    c.metric("Outstanding",f"${sum(i['Outstanding'] for i in invoices):,.2f}")
    if invoices:
        st.dataframe([{k:v for k,v in i.items() if k not in ["Document","Payments"]} for i in invoices],hide_index=True,use_container_width=True)
elif page=="AI Assistant":
    import re
    st.title("VCE AI Assistant")
    st.caption("Vendor recommendations • searches workbook categories and saved notes; no external AI service required.")
    vendors=st.session_state.setdefault("demo_vendors",json.loads(Path(__file__).with_name("demo_vendors.json").read_text()))
    question=st.text_input("Ask about your vendors",placeholder="Give me affordable electricians")
    if question.strip():
        words=set(re.findall(r"[a-z]+",question.casefold()))
        def tokens(value):
            return {w.rstrip("s") for w in re.findall(r"[a-z]+",str(value).casefold())}
        q=tokens(question)
        categories=sorted({v["Trade"] for v in vendors})
        aliases={"electrical":"electrician","electric":"electrician","plumbing":"plumber","roofing":"roofer","painting":"painter"}
        q.update(aliases[w] for w in list(q) if w in aliases)
        matched=[c for c in categories if tokens(c) & q]
        if not matched:
            st.info("Include a trade category, such as electrician, plumber or flooring.")
        else:
            candidates=[v for v in vendors if v["Trade"] in matched]
            affordable=bool(words & {"affordable","cheap","budget","inexpensive","economical"})
            criteria={"affordable","cheap","budget","inexpensive","economical","reasonable","competitive","low cost"} if affordable else set()
            criteria.update(words & {"reliable","responsive","licensed","preferred","fast","quality"})
            def priority(v):
                key=str(v.get("No.") or v["Trade"]+"_"+v["Vendor"])
                saved=st.session_state.get("saved_vendor_notes",{}).get(key,v.get("Quick Note",""))
                note=(str(saved)+" "+str(v.get("Notes",""))).casefold()
                if affordable and re.search(r"\b(not affordable|unaffordable|expensive|overpriced|not cheap)\b",note):
                    return False
                return any(re.search(r"\b"+re.escape(c)+r"\b",note) for c in criteria)
            primary=[v for v in candidates if priority(v)]
            st.caption(f"{len(candidates)} vendors found · {len(primary)} priority matches · {sum(bool(v.get('Quick Note')) for v in candidates)} saved quick notes in this session")
            secondary=[v for v in candidates if not priority(v)]
            for label,group in [("Priority matches",primary),("Other vendors in this trade",secondary)]:
                st.subheader(label)
                if not group:
                    st.caption("No matching notes yet.")
                for v in group:
                    with st.container(border=True):
                        vendor_id=str(v.get("No.") or v["Trade"]+"_"+v["Vendor"])
                        with st.expander(v["Vendor"]+" · "+v["Trade"]):
                            for field in ["Specialty","Company / Individual","Location / Showroom","Website","Licensed In","Quoted Price ($)","Rating","Quick Note","Notes"]:
                                st.write(field+":",v.get(field) or "Not recorded")
                            with st.form("ai_note_"+vendor_id):
                                revised=st.text_input("Quick note",value=v.get("Quick Note",""),max_chars=180)
                                if st.form_submit_button("Save note"):
                                    v["Quick Note"]=revised.strip()
                                    st.session_state.setdefault("saved_vendor_notes",{})[vendor_id]=revised.strip()
                                    st.rerun()
                        note=v.get("Quick Note") or v.get("Notes")
                        if note:
                            st.caption(note)
                        phone=str(v.get("Phone") or "")
                        dial="".join(c for c in phone if c in "0123456789+")
                        if len(dial)>=7:
                            st.markdown(f'<a href="tel:{escape(dial,quote=True)}">{escape(phone)}</a>',unsafe_allow_html=True)
                        email=str(v.get("Email Address") or "")
                        if "@" in email and not any(c.isspace() for c in email):
                            from urllib.parse import quote
                            st.markdown(f'<a href="mailto:{quote(email,safe="@.+-_")}">{escape(email)}</a>',unsafe_allow_html=True)
            st.caption("Priority is based on recorded notes, not independently verified pricing.")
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
