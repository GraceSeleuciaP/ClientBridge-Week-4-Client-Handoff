from datetime import datetime, timezone
import json
import streamlit as st
from clientbridge.api_client import ApiClient, ApiClientError
from clientbridge.config import load_config
from clientbridge.observability import configure_logging

configure_logging()
st.set_page_config(page_title="ClientBridge | Resilience",page_icon="🌦️",layout="wide")
st.markdown("""<style>.block-container{padding-top:2rem;max-width:1280px}.hero{padding:24px 28px;border-radius:16px;background:linear-gradient(120deg,#101d38,#234c73);color:white;margin-bottom:20px}.hero h1{color:white;margin:0}</style>""",unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>ClientBridge · Reliability Console</h1><p>Northstar Travel Operations · Observability & graceful degradation</p></div>',unsafe_allow_html=True)
try: config=load_config("config.json")
except ValueError as exc: st.error(f"Configuration error: {exc}"); st.stop()
with st.sidebar:
    st.subheader("Support simulation")
    simulate_rl=st.toggle("Simulate one 429 per request",False)
    outage=st.selectbox("Simulated outage city",["None"]+[x["city"] for x in config["items"]])
    st.caption("Simulation is local to this process and is intended for testing only.")
if simulate_rl:
    import os; os.environ["CLIENTBRIDGE_SIMULATE_RATE_LIMIT"]="1"
else:
    import os; os.environ.pop("CLIENTBRIDGE_SIMULATE_RATE_LIMIT",None)
if outage=="None": os.environ.pop("CLIENTBRIDGE_OUTAGE_CITY",None)
else: os.environ["CLIENTBRIDGE_OUTAGE_CITY"]=outage
client=ApiClient()
if "weather_results" not in st.session_state: st.session_state.weather_results=[]
if st.button("↻ Refresh data",type="primary"):
    results=[]
    with st.spinner("Refreshing configured destinations…"):
        for item in config["items"]:
            city=item["city"]
            try:
                data=client.get_current_weather(city,config["preferences"].get("units","celsius"))
                results.append({"city":city,"data":data,"error":None,"stale":False,"fetched_at":datetime.now(timezone.utc).isoformat(timespec="seconds")})
            except ApiClientError as exc:
                previous=next((r for r in st.session_state.weather_results if r["city"]==city and r.get("data")),None)
                results.append({"city":city,"data":previous["data"] if previous else None,"error":str(exc),"stale":bool(previous),"fetched_at":previous.get("fetched_at") if previous else None})
    st.session_state.weather_results=results
    st.session_state.last_updated=datetime.now(timezone.utc).isoformat(timespec="seconds")
if not st.session_state.weather_results:
    st.info("Select **Refresh data** to fetch live conditions. Toggle support simulations in the sidebar to exercise failure handling.")
else:
    results=st.session_state.weather_results
    healthy=sum(r["data"] is not None and not r["stale"] for r in results)
    a,b,c=st.columns(3); a.metric("Tracked",len(results)); b.metric("Healthy",healthy); c.metric("Degraded",len(results)-healthy)
    st.caption("Last dashboard refresh (UTC): "+st.session_state.get("last_updated","—"))
    for r in results:
        with st.container(border=True):
            left,right=st.columns([3,1]); left.subheader(r["city"])
            if r["data"]:
                d=r["data"]; left.write(f"**{d['temperature']}°** · Feels like {d.get('feels_like','—')}° · Humidity {d.get('humidity','—')}% · Wind {d.get('wind_speed','—')} km/h")
                left.caption(f"{d.get('country','')} · Provider time: {d.get('time','—')}")
                if r["stale"]: right.warning("Stale · cached"); left.warning(f"Live refresh failed; showing last successful value. {r['error']}")
                else: right.success("Live")
            else:
                left.error("No current value available. "+str(r["error"])); right.error("Unavailable")
with st.expander("Diagnostics · API health and recent errors"):
    log_path="app.log"
    entries=[]
    try:
        with open(log_path,encoding="utf-8") as handle:
            for line in handle:
                try: entries.append(json.loads(line))
                except json.JSONDecodeError: continue
    except FileNotFoundError: pass
    errors=[x for x in entries if x.get("level") in {"ERROR","WARNING"}]
    st.metric("Logged warnings/errors",len(errors))
    st.write("Recent request events")
    if entries: st.dataframe(entries[-30:],use_container_width=True,hide_index=True)
    else: st.info("No request events logged yet. Refresh data to populate diagnostics.")
    st.caption("Health is based on the latest refresh result; provider reachability is not continuously probed.")
