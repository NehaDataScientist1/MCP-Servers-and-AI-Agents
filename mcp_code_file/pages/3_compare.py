"""Compare prices page — side-by-side total-price comparison of selected stays."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from data import LISTINGS, NIGHTS, breakdown, get_listing, inr
from shell import (PAGE_CHECKOUT, PAGE_DETAILS, PAGE_SEARCH, card_html,
                   init_state, render_sidebar, trip_chip)
from styles import inject_css

st.set_page_config(page_title="Compare prices · GoaBnB", page_icon="⚖️", layout="wide")
init_state()
render_sidebar()
inject_css()

st.title("⚖️ Compare prices")
trip_chip()
st.caption(f"Totals for {NIGHTS} nights, 2 adults — incl. cleaning fee, "
           "14% service fee and 12% GST.")

listings = [get_listing(i) for i in st.session_state.get("compare_ids", [])
            if get_listing(i)]

if not listings:
    st.info("Nothing to compare yet. Add stays from the search page "
            "using the **+ Compare** button.")
    if st.button("🔍 Browse stays", type="primary"):
        st.switch_page(PAGE_SEARCH)
    st.stop()

# --- mini cards with "Book" buttons -----------------------------------------
cols = st.columns(len(listings))
for col, listing in zip(cols, listings):
    with col:
        st.markdown(card_html(listing), unsafe_allow_html=True)
        if st.button(f"Book · {inr(breakdown(listing)['total'])}",
                     key=f"book-{listing['id']}", type="primary",
                     use_container_width=True):
            st.session_state["selected_id"] = listing["id"]
            st.switch_page(PAGE_CHECKOUT)
        if st.button("Details", key=f"det-{listing['id']}", use_container_width=True):
            st.session_state["selected_id"] = listing["id"]
            st.switch_page(PAGE_DETAILS)

st.write("")

# --- comparison table --------------------------------------------------------
breakdowns = [breakdown(l) for l in listings]
min_total = min(b["total"] for b in breakdowns)
max_rating = max(l["rating"] for l in listings)
min_avg = min(b["avg"] for b in breakdowns)


def cell(value, winner=False):
    badge = '<span class="win">BEST</span>' if winner else ""
    return f"<td>{value}{badge}</td>"


rows = [
    ("Type", lambda i, l, b: cell(l["type"])),
    ("Region", lambda i, l, b: cell(f"{l['area']} · {l['region']}")),
    ("Rating", lambda i, l, b: cell(f"★ {l['rating']} ({l['reviews']})",
                                    winner=l["rating"] == max_rating)),
    ("Price / night", lambda i, l, b: cell(inr(l["price"]))),
    (f"Base × {NIGHTS} nights", lambda i, l, b: cell(inr(b["base"]))),
    ("Cleaning fee", lambda i, l, b: cell(inr(b["cleaning"]))),
    ("Service fee (14%)", lambda i, l, b: cell(inr(b["service"]))),
    ("GST (12%)", lambda i, l, b: cell(inr(b["gst"]))),
    (f"Total ({NIGHTS} nights)", lambda i, l, b: cell(f"<span class='total'>{inr(b['total'])}</span>",
                                                      winner=b["total"] == min_total)),
    ("Avg / night incl. fees", lambda i, l, b: cell(inr(b["avg"]),
                                                    winner=b["avg"] == min_avg)),
    ("Beach distance", lambda i, l, b: cell(f"{l['beach_km']} km")),
    ("Breakfast", lambda i, l, b: cell("✅ Included" if l["breakfast"] else "—")),
    ("Pool", lambda i, l, b: cell("✅ Yes" if l["pool"] else "—")),
    ("Superhost", lambda i, l, b: cell("👑 Yes" if l["superhost"] else "—")),
]

head = "".join(f"<th>{l['name']}</th>" for l in listings)
body_rows = []
for label, fn in rows:
    tds = "".join(fn(i, l, b) for i, (l, b) in enumerate(zip(listings, breakdowns)))
    body_rows.append(f'<tr><td class="metric">{label}</td>{tds}</tr>')

table = (f'<table class="cmp"><thead><tr><th></th>{head}</tr></thead>'
         f'<tbody>{"".join(body_rows)}</tbody></table>')
st.markdown(table, unsafe_allow_html=True)

best = min(listings, key=lambda l: breakdown(l)["total"])
st.success(f"💡 **Best value:** {best['name']} — {inr(breakdown(best)['total'])} total "
           f"({inr(breakdown(best)['avg'])}/night incl. fees) for {NIGHTS} nights.")

st.divider()
c1, c2, c3 = st.columns([1, 1, 2])
with c1:
    if st.button("🗑️ Clear comparison", use_container_width=True):
        st.session_state["compare_ids"] = []
        st.rerun()
with c2:
    if st.button("← Back to results", use_container_width=True):
        st.switch_page(PAGE_SEARCH)
with c3:
    if st.button("🔍 Browse more stays", use_container_width=True):
        st.switch_page(PAGE_SEARCH)
