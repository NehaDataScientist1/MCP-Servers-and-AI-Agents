"""Trip planner — travel options, 2-day itinerary, food, activities & budget."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from data import (ACTIVITIES, FOOD, LISTINGS, TRAVEL, breakdown, get_listing,
                  inr)
from shell import (PAGE_CHECKOUT, PAGE_SEARCH, init_state, render_sidebar,
                   trip_chip)
from styles import inject_css

st.set_page_config(page_title="Trip planner · GoaBnB", page_icon="🧭", layout="wide")
init_state()
render_sidebar()
inject_css()

st.title("🧭 Hyderabad → Goa · 2-day trip plan")
trip_chip()

tabs = st.tabs(["🚀 Travel", "🗓️ Itinerary", "🍽️ Food & activities"])

# ---------------- travel tab ----------------
with tabs[0]:
    st.markdown("**Round trip for 2 adults — pick your mode:**")
    st.radio("Travel mode", [t["mode"] for t in TRAVEL], key="travel_mode",
             label_visibility="collapsed")
    chosen = next(t for t in TRAVEL if t["mode"] == st.session_state["travel_mode"])

    rows = []
    for t in TRAVEL:
        sel = " <span class='win'>SELECTED</span>" if t["mode"] == chosen["mode"] else ""
        rows.append(
            f"<tr><td class='metric'>{t['mode']}</td><td>{t['duration']}</td>"
            f"<td>{inr(t['price2'])}{sel}</td><td>{t['note']}</td></tr>"
        )
    table = ("<table class='cmp'><thead><tr><th>Mode</th><th>Duration</th>"
             "<th>Total (2 adults, return)</th><th>Notes</th></tr></thead>"
             f"<tbody>{''.join(rows)}</tbody></table>")
    st.markdown(table, unsafe_allow_html=True)

# ---------------- itinerary tab ----------------
with tabs[1]:
    st.markdown(
        """
**🌙 Day 0 — Fri night:** Depart Hyderabad (overnight train/bus, or fly Sat morning).

**📍 Day 1 — Sat (North Goa):**
- ☀️ Morning — arrive, check in, relax at **Calangute & Baga beach**
- 🏰 Afternoon — **Fort Aguada** & Sinquerim lighthouse views
- 🛍️ Evening — **Arpora Saturday Night Market** (runs only on Saturdays — your dates align!)
- 🍤 Dinner — beach shack at Baga / Tito's Lane

**📍 Day 2 — Sun (Heritage + Panjim):**
- ⛪ Morning — **Old Goa**: Basilica of Bom Jesus & Se Cathedral (free entry)
- 🏛️ Afternoon — **Fontainhas Latin quarter** walk + Miramar beach
- 🚢 Evening — **Mandovi Sunset Dinner Cruise** from Panjim jetty

**🌙 Day 3 — Mon morning:** check out, head back to Hyderabad (or extend a night 😉).
        """
    )

# ---------------- food & activities tab ----------------
with tabs[2]:
    st.selectbox("Food budget (2 adults)", list(FOOD.keys()), key="food_style")
    st.write("")
    st.markdown("**Optional activities (price for 2):**")
    for act in ACTIVITIES:
        st.checkbox(f"{act['label']} — {inr(act['price'])}", key=f"act-{act['id']}",
                    help=act["note"])

# ---------------- budget section ----------------
st.divider()
st.subheader("💰 Your trip cost (2 adults · 2 nights)")

stay = (get_listing(st.session_state.get("selected_id"))
        or min(LISTINGS, key=lambda l: breakdown(l)["total"]))
stay_b = breakdown(stay)
travel = next(t for t in TRAVEL if t["mode"] == st.session_state["travel_mode"])
food_total = FOOD[st.session_state["food_style"]] * 2
acts = [a for a in ACTIVITIES if st.session_state.get(f"act-{a['id']}")]
acts_total = sum(a["price"] for a in acts)
grand = stay_b["total"] + travel["price2"] + food_total + acts_total

c1, c2 = st.columns([1.6, 1])
with c1:
    lines = [
        (f"🏠 Stay — {stay['name']}", stay_b["total"]),
        (f"🚀 Travel — {travel['mode']}", travel["price2"]),
        ("🍽️ Food (2 days)", food_total),
    ] + [(f"🎪 {a['label']}", a["price"]) for a in acts]
    rows_html = "".join(
        f"<div class='price-line'><span>{lbl}</span><span>{inr(val)}</span></div>"
        for lbl, val in lines
    )
    st.markdown(
        f"<div style='background:#F7F7F7;border-radius:16px;padding:16px 18px;'>"
        f"{rows_html}"
        f"<div class='price-line total'><span>Grand total</span>"
        f"<span>{inr(grand)}</span></div></div>",
        unsafe_allow_html=True,
    )
with c2:
    st.metric("Grand total", inr(grand), f"≈ {inr(grand // 2)} per person")

st.write("")
st.markdown("#### How this compares — Budget vs Comfort vs Luxury")
TIERS = [
    ("🪙 Budget", "gh-07", "🚌 Volvo Multi-Axle Bus", 1600, ["heritage", "scooter"]),
    ("⚖️ Comfort", "gh-01", "🚆 Train — 3AC (HYB → MAO)", 2200,
     ["cruise", "scooter", "heritage"]),
    ("💎 Luxury", "gh-05", "✈️ Flight (HYD → GOI/GOX)", 3500,
     ["cruise", "watersports", "spice"]),
]
tier_rows = []
for label, lid, mode, food_pd, act_ids in TIERS:
    tier_listing = get_listing(lid)
    tier_b = breakdown(tier_listing)
    tier_travel = next(t for t in TRAVEL if t["mode"] == mode)
    tier_acts = sum(a["price"] for a in ACTIVITIES if a["id"] in act_ids)
    tier_total = (tier_b["total"] + tier_travel["price2"] + food_pd * 2 + tier_acts)
    tier_rows.append(
        f"<tr><td class='metric'>{label}</td><td>{tier_listing['name']}</td>"
        f"<td>{tier_travel['mode']}</td><td>{inr(tier_b['total'])}</td>"
        f"<td>{inr(tier_travel['price2'])}</td><td>{inr(food_pd * 2)}</td>"
        f"<td>{inr(tier_acts)}</td><td class='total'>{inr(tier_total)}</td></tr>"
    )
tier_table = ("<table class='cmp'><thead><tr><th>Tier</th><th>Stay</th><th>Travel</th>"
              "<th>Stay total</th><th>Travel (2 pax)</th><th>Food (2 days)</th>"
              "<th>Activities</th><th>Trip total</th></tr></thead>"
              f"<tbody>{''.join(tier_rows)}</tbody></table>")
st.markdown(tier_table, unsafe_allow_html=True)

st.write("")
b1, b2 = st.columns(2)
with b1:
    if st.button("🔍 Change stay", use_container_width=True):
        st.switch_page(PAGE_SEARCH)
with b2:
    if st.button("💳 Book selected stay", type="primary", use_container_width=True):
        st.session_state["selected_id"] = stay["id"]
        st.switch_page(PAGE_CHECKOUT)

