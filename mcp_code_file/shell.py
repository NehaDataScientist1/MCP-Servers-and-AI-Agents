"""Shared UI helpers: session state, sidebar navigation, listing cards."""
import streamlit as st

from data import CHECKIN, CHECKOUT, GUESTS, NIGHTS, breakdown, inr

PAGE_SEARCH = "pages/1_search.py"
PAGE_DETAILS = "pages/2_listing_details.py"
PAGE_COMPARE = "pages/3_compare.py"
PAGE_PLANNER = "pages/4_trip_planner.py"
PAGE_CHECKOUT = "pages/5_checkout.py"
PAGE_PAYMENT = "pages/6_payment.py"
PAGE_CONFIRM = "pages/7_confirmation.py"


def init_state():
    st.session_state.setdefault("compare_ids", [])
    st.session_state.setdefault("selected_id", None)
    st.session_state.setdefault("booking", None)
    st.session_state.setdefault("travel_mode", "🚆 Train — 3AC (HYB → MAO)")
    st.session_state.setdefault("food_style", "🍽️ Beach shacks & restaurants (₹2,200/day)")
    st.session_state.setdefault("activities_on", ["cruise", "scooter"])


def _nav_link(page, label):
    """Sidebar navigation: st.page_link in the normal app, with a graceful
    button fallback where page metadata isn't available (e.g. a page run
    standalone, so `url_pathname` lookups fail)."""
    try:
        st.page_link(page, label=label)
    except KeyError:
        if st.button(label, key=f"nav-{label}", use_container_width=True):
            st.switch_page(page)


def render_sidebar():
    """Sidebar brand + navigation links (always available on every page)."""
    with st.sidebar:
        st.markdown("### 🌴 GoaBnB")
        st.caption(f"Hyderabad → Goa · {NIGHTS} nights · {GUESTS} adults")
        _nav_link("app.py", "🏠 Home")
        _nav_link(PAGE_SEARCH, "🔍 Search stays")
        _nav_link(PAGE_COMPARE, "⚖️ Compare prices")
        _nav_link(PAGE_PLANNER, "🧭 Trip planner")
        _nav_link(PAGE_CHECKOUT, "💳 Checkout")
        _nav_link(PAGE_PAYMENT, "🔐 Payment")
        st.divider()
        n = len(st.session_state.get("compare_ids", []))
        if n:
            st.info(f"⚖️ {n} stay(s) in your comparison")
        if st.session_state.get("booking"):
            st.success(f"✅ Booked · {st.session_state['booking']['ref']}")
        st.caption("Demo app with sample data — not affiliated with Airbnb.")


def trip_chip():
    st.markdown(
        f'<span class="pill">📅 {CHECKIN.strftime("%a, %d %b")} → '
        f'{CHECKOUT.strftime("%a, %d %b %Y")}</span>'
        f'<span class="pill">🌙 {NIGHTS} nights</span>'
        f'<span class="pill">👥 {GUESTS} adults</span>',
        unsafe_allow_html=True,
    )


def card_html(listing, best=False):
    """Render one homestay card as HTML (buttons are real Streamlit widgets below it)."""
    b = breakdown(listing)
    best_badge = '<span class="badge best">💎 BEST VALUE</span>' if best else ""
    return f"""
    <div class="card">
      <div class="hero" style="background:{listing['gradient']};">
        <span class="badge">{listing['type']}</span>{best_badge}
        <span class="badge-heart">♡</span>
        <span>{listing['emoji']}</span>
      </div>
      <div class="body">
        <p class="title">{listing['name']}</p>
        <div class="sub">{listing['area']} · {listing['region']}</div>
        <div class="meta">👤 {listing['guests']} guests · 🛏 {listing['beds']} beds ·
        <span class="rating">★ {listing['rating']}</span> ({listing['reviews']})</div>
      </div>
      <div class="price-row">
        <span class="price">{inr(listing['price'])}</span>
        <span class="per">night · {inr(b['total'])} total incl. fees</span>
      </div>
    </div>
    """


def toggle_compare(listing_id):
    """Add/remove a listing from the comparison set (max 4)."""
    ids = st.session_state["compare_ids"]
    if listing_id in ids:
        ids.remove(listing_id)
    else:
        if len(ids) >= 4:
            st.toast("You can compare up to 4 stays", icon="⚠️")
            return
        ids.append(listing_id)


def price_lines(listing, nights=NIGHTS):
    """Airbnb-style price breakdown lines as HTML."""
    b = breakdown(listing, nights)
    return (
        f'<div class="price-line"><span>{inr(listing["price"])} × {nights} nights</span>'
        f"<span>{inr(b['base'])}</span></div>"
        f'<div class="price-line"><span>Cleaning fee</span><span>{inr(b["cleaning"])}</span></div>'
        f'<div class="price-line"><span>GoaBnB service fee (14%)</span><span>{inr(b["service"])}</span></div>'
        f'<div class="price-line"><span>GST (12%)</span><span>{inr(b["gst"])}</span></div>'
        f'<div class="price-line total"><span>Total ({nights} nights)</span>'
        f"<span>{inr(b['total'])}</span></div>"
    )
