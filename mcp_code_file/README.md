# 🌴 GoaBnB — Airbnb-style Goa trip planner (Streamlit)

A mini Airbnb clone for a **Hyderabad → Goa** trip: **2 days / 2 nights, 2 adults**,
with detailed homestay pricing, side-by-side price comparison and full end-to-end
navigation (every button moves you between pages).

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

## Pages & navigation map

| Page | What's there | Buttons that navigate |
|---|---|---|
| 🏠 **Home** (`app.py`) | Hero banner, trip summary, featured homestays | Search stays · View details · Compare prices · Plan trip · Checkout · Browse all |
| 🔍 **Search** (`pages/1_search.py`) | 9 homestays, filters (region/price/rating/sort), compare toggle | View details · + Compare · Compare prices → |
| 🏠 **Listing details** (`pages/2_listing_details.py`) | Gallery, price breakdown, amenities, host, reviews | Back to results · Reserve · Add to comparison · Open comparison |
| ⚖️ **Compare prices** (`pages/3_compare.py`) | Side-by-side fee-level comparison, BEST badges | Book · Details · Clear · Back · Browse more |
| 🧭 **Trip planner** (`pages/4_trip_planner.py`) | Travel modes (flight/train/bus/car), day-wise itinerary, food & activities, grand total + Budget/Comfort/Luxury tiers | Change stay · Book selected stay |
| 💳 **Checkout** (`pages/5_checkout.py`) | Guest form with validation, final fee breakdown | Change stay · Confirm & pay → payment |
| 🔐 **Payment** (`pages/6_payment.py`) | Simulated gateway: Card (Luhn-checked) / UPI / Netbanking / Wallet + OTP verification & processing animation | Pay securely → OTP → confirmation · Resend OTP · Cancel |
| 🎉 **Confirmation** (`pages/7_confirmation.py`) | **"Trip booked!"** message, booking ref & payment receipt | View trip plan · Book another stay · Back to home |

## Pricing model (per stay, 2 nights, 2 adults)

- Nightly rate × 2 nights
- One-time cleaning fee
- GoaBnB service fee (14% of base + cleaning)
- GST (12% — rooms under ₹7,500/night)

## Notes

- All listings, travel fares and reviews are **sample data** for demo purposes —
  not affiliated with Airbnb. (The live Airbnb MCP server scrape is currently
  broken, so realistic illustrative prices are used instead.)
- State (comparison set, selected stay, booking) lives in `st.session_state`.
