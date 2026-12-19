"""GoaBnB — Airbnb-style Streamlit app: Hyderabad → Goa, 2 days / 2 nights, 2 adults."""
import streamlit as st

from data import CHECKIN, CHECKOUT, FROM, GUESTS, LISTINGS, NIGHTS, TO
from shell import (PAGE_CHECKOUT, PAGE_COMPARE, PAGE_DETAILS, PAGE_PLANNER,
                   PAGE_SEARCH, card_html, init_state, render_sidebar, trip_chip)
from styles import inject_css

st.set_page_config(page_title="GoaBnB · Hyderabad → Goa", page_icon="🌴", layout="wide")
init_state()
render_sidebar()
inject_css()

st.markdown(
    f"""
    <div class="hero-banner">
      <h1>Find your next stay in {TO} 🌴</h1>
      <p>{FROM} → {TO} · {CHECKIN.strftime('%a, %d %b %Y')} –
      {CHECKOUT.strftime('%a, %d %b %Y')} · {NIGHTS} nights · {GUESTS} adults</p>
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns([2.2, 2.2, 1.2])
with c1:
    st.markdown("##### 🔎 9 hand-picked homestays")
    trip_chip()
with c2:
    st.markdown("##### 💰 Transparent pricing")
    st.caption("Nightly rate × 2 nights + cleaning fee + 14% service fee + 12% GST "
               "— no hidden charges, every rupee shown.")
with c3:
    st.write("")
    if st.button("🔍 Search stays", type="primary", use_container_width=True):
        st.switch_page(PAGE_SEARCH)

st.divider()
st.subheader("✨ Featured homestays")
top = sorted(LISTINGS, key=lambda x: -x["rating"])[:3]
cols = st.columns(3)
for col, listing in zip(cols, top):
    with col:
        st.markdown(card_html(listing), unsafe_allow_html=True)
        if st.button("View details", key=f"feat-{listing['id']}", use_container_width=True):
            st.session_state["selected_id"] = listing["id"]
            st.switch_page(PAGE_DETAILS)

st.divider()
b1, b2, b3, b4 = st.columns(4)
with b1:
    if st.button("⚖️ Compare prices", use_container_width=True):
        st.switch_page(PAGE_COMPARE)
with b2:
    if st.button("🧭 Plan my 2-day trip", use_container_width=True):
        st.switch_page(PAGE_PLANNER)
with b3:
    if st.button("💳 Go to checkout", use_container_width=True):
        st.switch_page(PAGE_CHECKOUT)
with b4:
    if st.button("🔍 Browse all stays", use_container_width=True):
        st.switch_page(PAGE_SEARCH)

with st.expander("ℹ️ How the total price is calculated"):
    st.markdown(
        """
- **Nightly rate × 2 nights** — the homestay's base price for the whole stay
- **Cleaning fee** — one-time charge set by the host
- **GoaBnB service fee (14%)** — platform fee on (base + cleaning)
- **GST (12%)** — applicable for rooms priced under ₹7,500/night
        """
    )
    st.caption("Demo app with sample data — not affiliated with Airbnb. "
               "Live Airbnb MCP scraping is currently broken, so listings are illustrative.")
