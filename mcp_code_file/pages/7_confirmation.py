"""Booking confirmation — final 'Trip booked!' message with payment receipt."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from data import get_listing, inr
from shell import PAGE_PLANNER, PAGE_SEARCH, init_state, render_sidebar
from styles import inject_css

st.set_page_config(page_title="Trip booked · GoaBnB", page_icon="🎉", layout="wide")
init_state()
render_sidebar()
inject_css()

st.title("🎉 Trip booked!")

booking = st.session_state.get("booking")
if not booking:
    st.info("No booking found yet — book a stay first!")
    if st.button("🔍 Browse stays", type="primary"):
        st.switch_page(PAGE_SEARCH)
    st.stop()

listing = get_listing(booking.get("listing_id")) or {}
first_name = booking["name"].split()[0]

st.success(f"🎉 **Trip booked!** Your Goa getaway is confirmed, {first_name} — "
           "pack your bags! 🧳")

with st.container(border=True):
    st.markdown(f"## 🎉 You're going to Goa, {first_name}!")
    st.markdown(
        f'<span class="pill pill-hot">🔖 Booking ref: {booking["ref"]}</span>'
        f'<span class="pill">💰 {booking.get("status", "PAID")}</span>'
        f'<span class="pill">{"👑 Superhost stay" if listing.get("superhost") else "🙂 Hosted stay"}</span>',
        unsafe_allow_html=True,
    )
    st.write("")
    rows = [
        ("🏠 Stay", listing.get("name", "—")),
        ("📍 Location", f"{listing.get('area', '—')} · {listing.get('region', '')}"),
        ("📅 Dates", f"{booking['checkin']} → {booking['checkout']} "
                     f"({booking['nights']} nights)"),
        ("👥 Guests", "2 adults"),
        ("👤 Guest", booking["name"]),
        ("📧 Email", booking["email"]),
        ("📱 Phone", booking["phone"]),
    ]
    if booking.get("requests"):
        rows.append(("📝 Requests", booking["requests"]))
    body = "".join(
        f"<div class='price-line'><span>{lbl}</span><span>{val}</span></div>"
        for lbl, val in rows
    )
    st.markdown(body, unsafe_allow_html=True)
    st.markdown(
        f"<div class='price-line total'><span>Total paid</span>"
        f"<span>{inr(booking['total'])}</span></div>",
        unsafe_allow_html=True,
    )
    st.markdown("#### 🧾 Payment receipt")
    pay_rows = [
        ("Payment method", booking.get("method", "—")),
        ("Paid with", booking.get("instrument", "—")),
        ("Transaction ID", booking.get("txn", "—")),
        ("Paid at", booking.get("paid_at", "—")),
    ]
    pay_body = "".join(
        f"<div class='price-line'><span>{lbl}</span><span>{val}</span></div>"
        for lbl, val in pay_rows
    )
    st.markdown(pay_body, unsafe_allow_html=True)
    st.caption("Demo app — no real payment was processed.")

st.divider()
c1, c2, c3 = st.columns(3)
with c1:
    if st.button("🧭 View trip plan", use_container_width=True):
        st.switch_page(PAGE_PLANNER)
with c2:
    if st.button("🔍 Book another stay", use_container_width=True):
        st.session_state["booking"] = None
        st.session_state["selected_id"] = None
        st.switch_page(PAGE_SEARCH)
with c3:
    if st.button("🏠 Back to home", use_container_width=True):
        st.switch_page("app.py")
