<div align="center">

# 🌴 GoaBnB Trip Planner

### Streamlit travel planning and simulated booking demo

![Streamlit](https://img.shields.io/badge/Streamlit-1.36%2B-00B8D9?style=flat-square&logo=streamlit&logoColor=white)
![Demo](https://img.shields.io/badge/Data-Sample%20and%20simulated-7B2FF7?style=flat-square)

</div>

> Despite the repository name, the inspected code contains a Goa trip-planning application and no MCP server or AI-agent implementation.

## Overview

The app in [`mcp_code_file/`](mcp_code_file/README.md) is a multi-page Streamlit demo for browsing sample Goa homestays, comparing costs, planning a trip and stepping through a simulated checkout flow. Listings, travel fares and reviews are sample data. Payment is simulated; this is not a real booking or payment service.

## Pages and structure

| Path | Purpose |
|---|---|
| `mcp_code_file/app.py` | Streamlit entry point and page flow. |
| `mcp_code_file/pages/1_search.py` | Search and filter sample stays. |
| `mcp_code_file/pages/2_listing_details.py` | Listing details and price breakdown. |
| `mcp_code_file/pages/3_compare.py` | Side-by-side stay comparison. |
| `mcp_code_file/pages/4_trip_planner.py` | Travel, food and activity planning. |
| `mcp_code_file/pages/5_checkout.py` | Demo checkout form. |
| `mcp_code_file/pages/6_payment.py` | Simulated payment interactions. |
| `mcp_code_file/pages/7_confirmation.py` | Demo booking confirmation. |
| `mcp_code_file/data.py`, `shell.py`, `styles.py` | Sample data, shared UI helpers and styling. |
| `mcp_code_file/test_app.py` | Streamlit AppTest smoke-test script (not run as part of this documentation update). |

## Architecture

```mermaid
flowchart LR
  A[Sample trip and listing data] --> B[Streamlit pages]
  C[Session state] <--> B
  B --> D[Search and compare]
  D --> E[Planner and price breakdown]
  E --> F[Demo checkout]
  F --> G[Simulated payment]
  G --> H[Confirmation]
```

## Setup and run

Requires Python and pip. The project has a `requirements.txt` with Streamlit as its declared dependency.

```bash
cd mcp_code_file
python -m venv .venv
# Activate the virtual environment, then:
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. The repository's existing [`mcp_code_file/README.md`](mcp_code_file/README.md) documents the page flow and demo pricing; that useful guide is retained and linked here.

## Scope and safety

- Uses illustrative sample content and in-app calculations.
- Payment and booking actions are simulations, not live transactions or inventory reservations.
- No MCP protocol implementation is present in the reviewed files.
- Do not enter real payment details or treat displayed prices as travel offers.
