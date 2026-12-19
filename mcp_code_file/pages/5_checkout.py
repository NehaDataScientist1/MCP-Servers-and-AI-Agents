"""Checkout page — guest details, final price breakdown & confirm booking."""
import os
import random
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from data import (CHECKIN, CHECKOUT, GUESTS, LISTINGS, NIGHTS, breakdown,
                  get_listing, inr)
from shell import (PAGE_PAYMENT, PAGE_DETAILS, PAGE_PLANNER, PAGE_SEARCH,
                   init_state, price_lines, render_sidebar)
from styles import inject_css

st.set_page_config(page_title="Checkout · GoaBnB", page_icon="💳", layout="wide")
init_state()
render_sidebar()
inject_css()

st.title("💳 Checkout")

listing = get_listing(st.session_state.get("selected_id"))
if listing is None:
    st.warning("No stay selected yet — pick a homestay first.")
    if st.button("🔍 Browse stays", type="primary"):
        st.switch_page(PAGE_SEARCH)
    st.stop()

b = breakdown(listing, NIGHTS)

left, right = st.columns([1.4, 1.6])
with left:
    st.markdown(
        f'<div style="background:{listing["gradient"]};border-radius:16px;height:170px;'
        f'display:flex;align-items:center;justify-content:center;font-size:80px;">'
        f'{listing["emoji"]}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(f"### {listing['name']}")
    st.caption(f"{listing['area']} · {listing['region']} · ★ {listing['rating']}")
    st.markdown(price_lines(listing, NIGHTS), unsafe_allow_html=True)
    st.caption(f"📅 {CHECKIN.strftime('%a %d %b')} → {CHECKOUT.strftime('%a %d %b %Y')} · "
               f"👥 {GUESTS} adults · 🌙 {NIGHTS} nights")
    if st.button("← Change stay", use_container_width=True):
        st.switch_page(PAGE_DETAILS)

with right:
    with st.form("guest-form"):
        st.subheader("Guest details")
        name = st.text_input("Full name", placeholder="e.g. Aarav Reddy")
        email = st.text_input("Email", placeholder="you@example.com")
        phone = st.text_input("Phone (10 digits)", placeholder="98XXXXXXXX")
        requests_ = st.text_area("Special requests (optional)",
                                 placeholder="Early check-in, cot for kid, etc.")
        terms = st.checkbox("I agree to the house rules & cancellation policy "
                            "(free until 10 Sep, 6 PM)")
        submitted = st.form_submit_button(
            f"Confirm & pay {inr(b['total'])}", type="primary", use_container_width=True)

    if submitted:
        errors = []
        if not name.strip():
            errors.append("Please enter your name.")
        if "@" not in email or "." not in email:
            errors.append("Please enter a valid email.")
        if not (phone.strip().isdigit() and len(phone.strip()) == 10):
            errors.append("Please enter a valid 10-digit phone number.")
        if not terms:
            errors.append("Please accept the house rules to continue.")
        if errors:
            for err in errors:
                st.error(err)
        else:
            st.session_state["pending_booking"] = {
                "listing_id": listing["id"],
                "name": name.strip(),
                "email": email.strip(),
                "phone": phone.strip(),
                "requests": requests_.strip(),
                "total": b["total"],
                "nights": NIGHTS,
                "checkin": CHECKIN.isoformat(),
                "checkout": CHECKOUT.isoformat(),
            }
            st.switch_page(PAGE_PAYMENT)

st.divider()
if st.button("🧭 View trip plan instead", use_container_width=True):
    st.switch_page(PAGE_PLANNER)
