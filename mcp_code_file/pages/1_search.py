"""Search page — filter, browse and pick homestays."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from data import GUESTS, LISTINGS, NIGHTS, breakdown
from shell import (PAGE_COMPARE, PAGE_DETAILS, card_html, init_state,
                   render_sidebar, toggle_compare, trip_chip)
from styles import inject_css

st.set_page_config(page_title="Search stays · GoaBnB", page_icon="🔍", layout="wide")
init_state()
render_sidebar()
inject_css()

st.title("🔍 Homestays in Goa")
trip_chip()
st.caption(f"{NIGHTS} nights · {GUESTS} adults · totals include cleaning, "
           "service fee & GST")

f1, f2, f3, f4 = st.columns(4)
region = f1.selectbox("Region", ["All", "North Goa", "South Goa"])
max_price = f2.slider("Max price / night (₹)", 1000, 6000, 6000, step=100)
min_rating = f3.slider("Min rating", 4.0, 5.0, 4.0, step=0.05)
sort_by = f4.selectbox("Sort by", ["Recommended", "Price: low → high",
                                   "Price: high → low", "Rating"])

results = [l for l in LISTINGS
           if (region == "All" or l["region"] == region)
           and l["price"] <= max_price
           and l["rating"] >= min_rating]

if sort_by == "Price: low → high":
    results.sort(key=lambda x: x["price"])
elif sort_by == "Price: high → low":
    results.sort(key=lambda x: -x["price"])
elif sort_by == "Rating":
    results.sort(key=lambda x: -x["rating"])

st.markdown(f"**{len(results)} stay(s)** match your filters")
st.write("")

for start in range(0, len(results), 3):
    row = results[start:start + 3]
    cols = st.columns(3)
    for col, listing in zip(cols, row):
        with col:
            st.markdown(card_html(listing), unsafe_allow_html=True)
            bc1, bc2 = st.columns(2)
            if bc1.button("View details", key=f"vd-{listing['id']}",
                          use_container_width=True):
                st.session_state["selected_id"] = listing["id"]
                st.switch_page(PAGE_DETAILS)
            in_cmp = listing["id"] in st.session_state["compare_ids"]
            label = "✓ In compare" if in_cmp else "+ Compare"
            if bc2.button(label, key=f"cmp-{listing['id']}", use_container_width=True):
                toggle_compare(listing["id"])
                st.rerun()

st.divider()
ids = st.session_state["compare_ids"]
if ids:
    c1, c2 = st.columns([3, 1])
    c1.info(f"⚖️ {len(ids)} stay(s) selected for comparison")
    if c2.button("Compare prices →", type="primary", use_container_width=True):
        st.switch_page(PAGE_COMPARE)
else:
    st.info("Tip: click **+ Compare** on a few cards, then hit **Compare prices →** "
            "for a side-by-side breakdown.")
