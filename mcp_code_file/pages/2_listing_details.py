"""Listing details page — gallery, amenities, host, reviews, booking card."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from data import CHECKIN, CHECKOUT, GUESTS, LISTINGS, NIGHTS, REVIEWS, get_listing
from shell import (PAGE_CHECKOUT, PAGE_COMPARE, PAGE_SEARCH, card_html,
                   init_state, price_lines, render_sidebar, toggle_compare)
from styles import inject_css

st.set_page_config(page_title="Listing details · GoaBnB", page_icon="🏠", layout="wide")
init_state()
render_sidebar()
inject_css()

listing = get_listing(st.session_state.get("selected_id"))
if listing is None:
    st.warning("No stay selected — showing a featured homestay. "
               "Pick one from search for the full experience.")
    listing = LISTINGS[0]

b1, b2 = st.columns([4, 1])
with b1:
    st.title(f"{listing['emoji']} {listing['name']}")
    st.caption(f"{listing['area']} · {listing['region']} · ★ {listing['rating']} "
               f"({listing['reviews']} reviews)")
with b2:
    st.write("")
    if st.button("← Back to results", use_container_width=True):
        st.switch_page(PAGE_SEARCH)

st.markdown(
    f'<div style="background:{listing["gradient"]};border-radius:20px;height:360px;'
    f'display:flex;align-items:center;justify-content:center;font-size:130px;">'
    f'{listing["emoji"]}</div>',
    unsafe_allow_html=True,
)
t1, t2, t3 = st.columns(3)
for col, emoji in zip((t1, t2, t3), ("🛏️", "🍳", "🚿")):
    col.markdown(
        f'<div style="background:{listing["gradient"]};opacity:.65;border-radius:14px;'
        f'height:110px;display:flex;align-items:center;justify-content:center;'
        f'font-size:52px;margin-top:6px;">{emoji}</div>',
        unsafe_allow_html=True,
    )

st.write("")
left, right = st.columns([2.2, 1.2])

with right:
    with st.container(border=True):
        st.markdown(price_lines(listing, NIGHTS), unsafe_allow_html=True)
        st.caption(f"📅 {CHECKIN.strftime('%d %b')} → {CHECKOUT.strftime('%d %b %Y')} · "
                   f"👥 {GUESTS} adults")
        if st.button("Reserve this stay", type="primary", use_container_width=True):
            st.session_state["selected_id"] = listing["id"]
            st.switch_page(PAGE_CHECKOUT)
        in_cmp = listing["id"] in st.session_state["compare_ids"]
        cmp_label = "✓ In comparison" if in_cmp else "⚖️ Add to comparison"
        if st.button(cmp_label, use_container_width=True):
            toggle_compare(listing["id"])
            st.rerun()
        if st.button("⚖️ Open comparison", use_container_width=True):
            st.switch_page(PAGE_COMPARE)
        st.caption("🟢 Free cancellation until 10 Sep, 6:00 PM")

with left:
    tabs = st.tabs(["📖 Overview", "🧰 Amenities", "🙋 Host", "⭐ Reviews"])
    with tabs[0]:
        st.markdown(listing["desc"])
        st.write("")
        st.markdown(
            f'<span class="pill">🏠 {listing["type"]}</span>'
            f'<span class="pill">👥 Up to {listing["guests"]} guests</span>'
            f'<span class="pill">🛏 {listing["beds"]} beds · 🚿 {listing["baths"]} baths</span>'
            f'<span class="pill">🏖 {listing["beach_km"]} km to beach</span>'
            f'<span class="pill">{"👑 Superhost" if listing["superhost"] else "🙂 Host"}</span>'
            f'<span class="pill">{"🍳 Breakfast included" if listing["breakfast"] else "🍳 Self-catering"}</span>'
            f'<span class="pill">{"🏊 Pool" if listing["pool"] else "🚫 No pool"}</span>',
            unsafe_allow_html=True,
        )
    with tabs[1]:
        st.markdown("".join(f'<span class="pill">✅ {a}</span>' for a in listing["amenities"]),
                    unsafe_allow_html=True)
    with tabs[2]:
        st.markdown(f"**{listing['host']}** — {'👑 Superhost' if listing['superhost'] else 'Host'}")
        st.caption("Response rate: 98% · Responds within an hour · "
                   "Languages: English, Hindi, Konkani, Marathi")
    with tabs[3]:
        for review in REVIEWS:
            with st.container(border=True):
                st.markdown(f"**{review['name']}** · {'★' * review['stars']} · "
                            f"{review['when']}")
                st.caption(review["text"])
