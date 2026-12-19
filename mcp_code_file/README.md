<div align="center">

# 🌴 GoaBnB — Goa trip planner

### Streamlit demo | Sample data | Simulated booking flow

![Streamlit](https://img.shields.io/badge/Streamlit-00B8D9?style=flat-square&logo=streamlit&logoColor=white)
![Cyberpunk theme](https://img.shields.io/badge/Portfolio-7B2FF7?style=flat-square)

</div>

A Streamlit travel-planning demo for a two-day, two-night Hyderabad-to-Goa trip with two adults. It includes nine sample homestays, price comparison, a trip planner and a simulated booking flow.

> Listings, travel fares and reviews are illustrative sample data. Payment and booking are simulated; the app does not connect to real travel inventory or a payment processor. This repository contains no MCP implementation.

## Run

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit.

## Pages and navigation

| Page | Main content |
|---|---|
| Home (`app.py`) | Hero, trip summary and featured stays. |
| Search (`pages/1_search.py`) | Nine sample stays; region, price and rating filters, sorting and comparison selection. |
| Listing details (`pages/2_listing_details.py`) | Listing gallery, price breakdown, amenities, host and review information. |
| Compare (`pages/3_compare.py`) | Side-by-side price and fee comparison. |
| Trip planner (`pages/4_trip_planner.py`) | Flight, train, bus and car options, day-wise itinerary, food and activities, total estimate and budget/comfort/luxury tiers. |
| Checkout (`pages/5_checkout.py`) | Guest form and final fee breakdown. |
| Payment (`pages/6_payment.py`) | Simulated card, UPI, netbanking and wallet options; card-number validation, demo OTP and processing flow. |
| Confirmation (`pages/7_confirmation.py`) | Demo confirmation, booking reference and receipt. |

## Sample pricing model

The configured stay is two nights. The app calculates nightly rate × nights, a one-time cleaning fee, a 14% service fee on base plus cleaning, and a 12% GST estimate on base plus cleaning for rooms below ₹7,500 per night. These are demo calculations over sample values, not current offers or tax advice.

## Notes

- Comparison state, selected stay and booking demo state are stored in `st.session_state`.
- Do not enter real personal or payment information.
