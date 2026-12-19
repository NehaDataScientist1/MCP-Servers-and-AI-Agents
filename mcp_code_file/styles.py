"""Shared Airbnb-like CSS for GoaBnB."""

CSS = """
<style>
:root {
  --rausch: #FF385C;
  --dark: #222222;
  --gray: #717171;
  --light: #F7F7F7;
}
html, body, [class*="css"] {
  font-family: 'Circular', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}
h1, h2, h3, h4 { color: var(--dark); }

/* ---------- listing card ---------- */
.card {
  border: 1px solid #EBEBEB;
  border-radius: 16px;
  overflow: hidden;
  background: #fff;
  box-shadow: 0 2px 8px rgba(0,0,0,.08);
  margin-bottom: 6px;
}
.card .hero {
  height: 150px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 62px;
  position: relative;
}
.card .badge {
  position: absolute;
  top: 10px;
  left: 10px;
  background: #fff;
  color: var(--dark);
  font-size: 12px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 999px;
}
.card .badge-heart {
  position: absolute;
  top: 8px;
  right: 12px;
  font-size: 20px;
}
.card .body { padding: 12px 14px 6px 14px; }
.card .title { font-weight: 700; color: var(--dark); font-size: 15px; margin: 0; }
.card .sub { color: var(--gray); font-size: 13px; margin: 2px 0 6px 0; }
.card .meta { color: var(--gray); font-size: 13px; }
.card .price-row { display: flex; align-items: baseline; gap: 5px; padding: 6px 14px 12px 14px; }
.card .price { font-weight: 700; color: var(--dark); font-size: 16px; }
.card .per { color: var(--gray); font-size: 12.5px; }
.card .best { background: var(--rausch); color: #fff; }

/* ---------- pills & chips ---------- */
.pill {
  display: inline-block;
  background: var(--light);
  border: 1px solid #EBEBEB;
  color: var(--dark);
  border-radius: 999px;
  padding: 4px 12px;
  font-size: 13px;
  margin: 0 6px 8px 0;
}
.pill-hot { background: #FFF0F3; border-color: #FFC8D2; }

/* ---------- hero banner ---------- */
.hero-banner {
  background: linear-gradient(120deg, #FF385C 0%, #E61E4D 45%, #D70466 100%);
  border-radius: 24px;
  padding: 52px 40px;
  color: #fff;
  margin-bottom: 14px;
}
.hero-banner h1 { color: #fff; font-size: 42px; margin: 0 0 10px 0; font-weight: 800; }
.hero-banner p { color: #FFE3EA; font-size: 17px; margin: 0; }

/* ---------- price lines ---------- */
.price-line {
  display: flex;
  justify-content: space-between;
  font-size: 14.5px;
  color: #222;
  margin: 7px 0;
}
.price-line.total {
  font-weight: 700;
  font-size: 16px;
  border-top: 1px solid #DDD;
  padding-top: 10px;
  margin-top: 10px;
}

/* ---------- comparison table ---------- */
table.cmp { border-collapse: collapse; width: 100%; font-size: 14px; }
table.cmp th, table.cmp td {
  border: 1px solid #EBEBEB;
  padding: 10px 12px;
  text-align: left;
  vertical-align: top;
}
table.cmp th { background: var(--light); color: var(--dark); font-size: 13px; }
table.cmp td.metric { color: var(--gray); font-size: 13px; width: 22%; }
table.cmp td .win {
  display: inline-block;
  background: #00A699;
  color: #fff;
  font-size: 11px;
  font-weight: 700;
  border-radius: 999px;
  padding: 2px 8px;
  margin-left: 6px;
}
table.cmp td.total { font-weight: 700; font-size: 15px; }

div[data-testid="stSidebar"] { background: #ffffff; }
.stButton > button { border-radius: 10px; font-weight: 600; }
hr { margin: 10px 0; }
"""


def inject_css():
    import streamlit as st

    st.markdown(CSS, unsafe_allow_html=True)
