"""Payment gateway page — simulated secure payment (card / UPI / netbanking / wallet)."""
import os
import random
import re
import sys
import time
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from data import get_listing, inr
from shell import PAGE_CHECKOUT, PAGE_CONFIRM, init_state, render_sidebar
from styles import inject_css


def _luhn(number):
    """Luhn checksum — the same validity check real card networks use."""
    digits = [int(d) for d in number]
    for i in range(len(digits) - 2, -1, -2):
        digits[i] *= 2
        if digits[i] > 9:
            digits[i] -= 9
    return sum(digits) % 10 == 0


st.set_page_config(page_title="Secure payment · GoaBnB", page_icon="🔐", layout="wide")
st.session_state.setdefault("pay_stage", None)
init_state()
render_sidebar()
inject_css()

st.title("🔐 Secure payment")
st.caption("🔒 256-bit SSL encrypted · Demo gateway — no real money moves")

listing = get_listing(st.session_state.get("selected_id"))
guest = st.session_state.get("pending_booking")

if listing is None or guest is None:
    st.warning("No payment is pending. Start from the checkout page.")
    if st.button("💳 Go to checkout", type="primary"):
        st.switch_page(PAGE_CHECKOUT)
    st.stop()

total = guest["total"]

with st.container(border=True):
    a, b2 = st.columns([2.4, 1.2])
    with a:
        st.markdown(f"**Paying for** — {listing['emoji']} {listing['name']}")
        st.caption(f"{listing['area']} · {listing['region']} · "
                   f"{guest['checkin']} → {guest['checkout']} · 2 adults")
    with b2:
        st.metric("Amount payable", inr(total))

st.write("")

stage = st.session_state["pay_stage"]

if stage is None:
    method = st.radio("Choose payment method",
                      ["💳 Credit / Debit Card", "📱 UPI", "🏦 Netbanking", "👛 Wallet"],
                      horizontal=True)

    card_number = card_name = card_expiry = card_cvv = ""
    upi_id = ""
    bank = wallet = ""
    if method == "💳 Credit / Debit Card":
        c1, c2 = st.columns([2, 1])
        card_number = c1.text_input("Card number", placeholder="4111 1111 1111 1111",
                                    max_chars=19)
        card_cvv = c2.text_input("CVV", type="password", max_chars=4)
        card_name = st.text_input("Name on card", placeholder="AARAV REDDY")
        card_expiry = st.text_input("Expiry (MM/YY)", placeholder="09/28", max_chars=5)
    elif method == "📱 UPI":
        upi_id = st.text_input("UPI ID", placeholder="yourname@okhdfcbank")
    elif method == "🏦 Netbanking":
        bank = st.selectbox("Select your bank",
                            ["HDFC Bank", "ICICI Bank", "State Bank of India",
                             "Axis Bank", "Kotak Mahindra"])
    else:
        wallet = st.selectbox("Select wallet",
                              ["Paytm", "PhonePe", "Amazon Pay", "Mobikwik"])

    st.info("🧪 **Demo gateway** — Card: `4111 1111 1111 1111` · any future expiry "
            "(e.g. `09/28`) · any CVV · UPI: `demo@okgoa` · the OTP is shown on screen")

    if st.button(f"Pay {inr(total)} securely", type="primary", use_container_width=True):
        errors = []
        instrument = ""
        if method == "💳 Credit / Debit Card":
            number = card_number.replace(" ", "")
            if not re.fullmatch(r"\d{16}", number):
                errors.append("Card number must be exactly 16 digits.")
            elif not _luhn(number):
                errors.append("Card number failed the Luhn check — try the demo card.")
            if not re.fullmatch(r"[A-Za-z][A-Za-z ]{2,}", card_name.strip()):
                errors.append("Enter the name on the card.")
            match = re.fullmatch(r"(0[1-9]|1[0-2])/(\d{2})", card_expiry.strip())
            if not match:
                errors.append("Expiry must be in MM/YY format (e.g. 09/28).")
            else:
                now = datetime.now()
                if (2000 + int(match.group(2)), int(match.group(1))) < (now.year, now.month):
                    errors.append("This card has expired.")
            if not re.fullmatch(r"\d{3,4}", card_cvv.strip()):
                errors.append("CVV must be 3–4 digits.")
            if not errors:
                brand = ("Visa" if number.startswith("4")
                         else "Mastercard" if number.startswith("5") else "Card")
                instrument = f"{brand} •••• {number[-4:]}"
        elif method == "📱 UPI":
            if not re.fullmatch(r"[\w.\-]{2,}@[a-zA-Z]{2,}", upi_id.strip()):
                errors.append("Enter a valid UPI ID (e.g. demo@okgoa).")
            else:
                instrument = upi_id.strip()
        elif method == "🏦 Netbanking":
            instrument = bank
        else:
            instrument = wallet

        if errors:
            for err in errors:
                st.error(err)
        else:
            st.session_state["pay_stage"] = "otp"
            st.session_state["demo_otp"] = str(random.randint(100000, 999999))
            st.session_state["pay_method"] = method
            st.session_state["pay_instrument"] = instrument
            st.rerun()

elif stage == "otp":
    masked_phone = f"{guest['phone'][:2]}XXXXXX{guest['phone'][-2:]}"
    st.info(f"📱 OTP sent to +91 {masked_phone} — **demo OTP: "
            f"{st.session_state['demo_otp']}**")
    otp = st.text_input("Enter the 6-digit OTP", max_chars=6)
    c1, c2, c3 = st.columns(3)
    if c1.button("✅ Verify & pay", type="primary", use_container_width=True):
        if otp.strip() == st.session_state["demo_otp"]:
            st.session_state["pay_stage"] = "processing"
            st.rerun()
        st.error("Incorrect OTP. Please check and try again.")
    if c2.button("🔁 Resend OTP", use_container_width=True):
        st.session_state["demo_otp"] = str(random.randint(100000, 999999))
        st.rerun()
    if c3.button("← Cancel payment", use_container_width=True):
        st.session_state["pay_stage"] = None
        st.rerun()

elif stage == "processing":
    with st.spinner("🔒 Contacting your bank…"):
        time.sleep(1.5)
    with st.spinner("✅ Authorising payment…"):
        time.sleep(1.2)
    booking = {
        **guest,
        "ref": f"GB{random.randint(100000, 999999)}",
        "txn": f"TXN{random.randint(1000000000, 9999999999)}",
        "method": st.session_state.get("pay_method", "Demo"),
        "instrument": st.session_state.get("pay_instrument", ""),
        "paid_at": datetime.now().strftime("%d %b %Y, %I:%M %p"),
        "status": "PAID",
    }
    st.session_state["booking"] = booking
    st.session_state["pending_booking"] = None
    st.session_state["pay_stage"] = None
    st.balloons()
    st.switch_page(PAGE_CONFIRM)
