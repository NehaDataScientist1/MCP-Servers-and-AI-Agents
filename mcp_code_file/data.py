"""Demo data for GoaBnB — sample Goa homestays + Hyderabad → Goa travel options.

Listings are illustrative sample data (the live Airbnb MCP server scrape is
currently broken), modelled on realistic 2026 Goan homestay prices.
"""
from datetime import date

FROM, TO = "Hyderabad", "Goa"
CHECKIN = date(2026, 9, 12)   # Sat
CHECKOUT = date(2026, 9, 14)  # Mon  -> 2 nights
NIGHTS = 2
GUESTS = 2

SERVICE_FEE_RATE = 0.14  # platform service fee
GST_RATE = 0.12          # GST for rooms under ₹7,500/night


def inr(n):
    return f"₹{n:,.0f}"


LISTINGS = [
    dict(
        id="gh-01", name="Sunset Ridge Homestay", area="Anjuna", region="North Goa",
        type="Entire homestay", price=3200, cleaning_fee=600, rating=4.88, reviews=214,
        guests=4, beds=2, baths=2, host="Priya", superhost=True, breakfast=False,
        pool=True, beach_km=0.4, emoji="🌅",
        gradient="linear-gradient(135deg,#FF9A8B 0%,#FF6A88 45%,#FF3E6C 100%)",
        amenities=["Sea-view balcony", "WiFi 100 Mbps", "AC", "Kitchen", "Private pool",
                   "Free parking", "Power backup", "Washing machine", "Smart TV"],
        desc="Perched on a laterite ridge above Anjuna, wake up to sea breeze and mango "
             "trees. Walking distance to the flea market and Curlies beach shack.",
    ),
    dict(
        id="gh-02", name="Coconut Grove Homestay", area="Palolem", region="South Goa",
        type="Entire homestay", price=2400, cleaning_fee=500, rating=4.92, reviews=168,
        guests=3, beds=1, baths=1, host="Michael & Sofia", superhost=True, breakfast=True,
        pool=False, beach_km=0.2, emoji="🌴",
        gradient="linear-gradient(135deg,#2AF598 0%,#08AEEA 100%)",
        amenities=["Breakfast included", "Beach 2 min walk", "WiFi", "AC", "Kitchenette",
                   "Hammock garden", "Kayak rental nearby"],
        desc="A quiet palm-shaded cottage a 2-minute walk from Palolem beach — kayaks at "
             "sunrise, beach shacks at night.",
    ),
    dict(
        id="gh-03", name="Fontainhas Heritage Room", area="Panjim (Fontainhas)", region="North Goa",
        type="Private room in homestay", price=2800, cleaning_fee=450, rating=4.85, reviews=301,
        guests=2, beds=1, baths=1, host="Aunty Maria", superhost=True, breakfast=True,
        pool=False, beach_km=1.5, emoji="🏛️",
        gradient="linear-gradient(135deg,#F6D365 0%,#FDA085 100%)",
        amenities=["Goan breakfast included", "Latin quarter location", "WiFi", "AC",
                   "Heritage building", "Walk to Miramar beach"],
        desc="A cheery yellow-and-blue Portuguese-era room on the famous Latin quarter "
             "street, with home-cooked Goan breakfast.",
    ),
    dict(
        id="gh-04", name="Beach Shack Studio", area="Baga", region="North Goa",
        type="Entire studio", price=1900, cleaning_fee=400, rating=4.62, reviews=97,
        guests=2, beds=1, baths=1, host="Rohit", superhost=False, breakfast=False,
        pool=False, beach_km=0.3, emoji="🏖️",
        gradient="linear-gradient(135deg,#FA709A 0%,#FEE140 100%)",
        amenities=["300 m to Baga beach", "AC", "WiFi", "Kitchenette", "24×7 check-in",
                   "Near Tito's Lane"],
        desc="Compact AC studio 300 m from Baga beach — best value if you want nightlife "
             "and water sports at your doorstep.",
    ),
    dict(
        id="gh-05", name="Assagao Boutique Villa", area="Assagao", region="North Goa",
        type="Entire villa", price=5400, cleaning_fee=900, rating=4.95, reviews=122,
        guests=6, beds=3, baths=3, host="Kabir", superhost=True, breakfast=True,
        pool=True, beach_km=2.5, emoji="💎",
        gradient="linear-gradient(135deg,#A18CD1 0%,#FBC2EB 100%)",
        amenities=["Private pool", "Chef-made breakfast", "Cafe strip nearby",
                   "WiFi 200 Mbps", "AC", "Free parking", "Daily housekeeping", "Smart TV"],
        desc="Design-led villa with private pool, courtyard breakfasts and Anjuna's café "
             "strip 5 minutes away. The splurge pick.",
    ),
    dict(
        id="gh-06", name="Riverside Retreat", area="Siolim", region="North Goa",
        type="Entire homestay", price=3900, cleaning_fee=550, rating=4.78, reviews=143,
        guests=4, beds=2, baths=2, host="Delna", superhost=False, breakfast=True,
        pool=False, beach_km=3.0, emoji="🛶",
        gradient="linear-gradient(135deg,#84FAB0 0%,#8FD3F4 100%)",
        amenities=["Riverside deck", "Home-cooked Goan thali", "Breakfast included",
                   "WiFi", "AC", "Free parking", "Hammocks"],
        desc="Chapel-road cottage on the Chapora backwaters — hammocks, herons and "
             "home-cooked Goan thali on the deck.",
    ),
    dict(
        id="gh-07", name="Palm Breeze Budget Room", area="Candolim", region="North Goa",
        type="Private room in homestay", price=1450, cleaning_fee=300, rating=4.55, reviews=76,
        guests=2, beds=1, baths=1, host="Sunil", superhost=False, breakfast=False,
        pool=False, beach_km=0.8, emoji="🛏️",
        gradient="linear-gradient(135deg,#FCCB90 0%,#D57EEB 100%)",
        amenities=["AC", "WiFi", "8 min walk to beach", "Scooter parking",
                   "Power backup", "Tea/coffee kit"],
        desc="No-frills clean room with AC & WiFi, an 8-minute walk to Candolim beach. "
             "The cheapest way to do Goa comfortably.",
    ),
    dict(
        id="gh-08", name="Cola Beach Cabana", area="Cola Beach (Canacona)", region="South Goa",
        type="Entire cabana", price=4200, cleaning_fee=700, rating=4.90, reviews=88,
        guests=2, beds=1, baths=1, host="Zoya", superhost=True, breakfast=True,
        pool=False, beach_km=0.1, emoji="⛱️",
        gradient="linear-gradient(135deg,#F093FB 0%,#F5576C 100%)",
        amenities=["Beachfront cabana", "Breakfast included", "Lagoon kayaking",
                   "Stargazing deck", "WiFi (patchy)", "AC"],
        desc="Sand-between-your-toes cabana on the lagoon side of Cola beach, with "
             "stargazing decks and lagoon kayaking.",
    ),
    dict(
        id="gh-09", name="Arambol Surf House", area="Arambol", region="North Goa",
        type="Entire homestay", price=2100, cleaning_fee=350, rating=4.70, reviews=134,
        guests=4, beds=2, baths=1, host="Tenzin", superhost=False, breakfast=False,
        pool=False, beach_km=0.5, emoji="🏄",
        gradient="linear-gradient(135deg,#4FACFE 0%,#00F2FE 100%)",
        amenities=["Surfboard rental", "AC", "WiFi", "Communal kitchen",
                   "Drum circle nearby", "Free parking"],
        desc="Chilled surf-house vibes with private rooms, board rentals and Arambol's "
             "sunset drum circles a short walk away.",
    ),
]


def get_listing(lid):
    for listing in LISTINGS:
        if listing["id"] == lid:
            return listing
    return None


def breakdown(listing, nights=NIGHTS):
    """Airbnb-style total price breakdown for a stay."""
    base = listing["price"] * nights
    cleaning = listing["cleaning_fee"]
    service = round((base + cleaning) * SERVICE_FEE_RATE)
    gst = round((base + cleaning) * GST_RATE)
    total = base + cleaning + service + gst
    return {
        "base": base,
        "cleaning": cleaning,
        "service": service,
        "gst": gst,
        "total": total,
        "avg": round(total / nights),
    }


# --- Hyderabad -> Goa travel (round trip, 2 adults) -------------------------
TRAVEL = [
    dict(mode="✈️ Flight (HYD → GOI/GOX)", duration="~1h 35m one-way", price2=14500,
         note="IndiGo / Akasa non-stop; cheapest when booked 10+ days ahead"),
    dict(mode="🚆 Train — 3AC (HYB → MAO)", duration="~15h overnight", price2=6180,
         note="Goa Express / Charminar Express; book early on IRCTC"),
    dict(mode="🚌 Volvo Multi-Axle Bus", duration="~13h overnight", price2=5600,
         note="Orange Tours / Neeta; Panjim or Mapusa drop point"),
    dict(mode="🚗 Self-drive Car", duration="~14h drive", price2=10500,
         note="~1,320 km round trip — fuel ≈ ₹9,200 + tolls ≈ ₹1,300"),
]

# --- Food budgets (per day, 2 adults) ---------------------------------------
FOOD = {
    "🏠 Homestay + local eats (₹1,600/day)": 1600,
    "🍽️ Beach shacks & restaurants (₹2,200/day)": 2200,
    "🦞 Foodie mode — fine dining (₹3,500/day)": 3500,
}

# --- Optional activities (price for 2) ---------------------------------------
ACTIVITIES = [
    dict(id="cruise", label="🚢 Mandovi Sunset Dinner Cruise", price=2000,
         note="1.5–2 hr cruise from Panjim jetty with live music & buffet"),
    dict(id="watersports", label="🪂 Water-sports combo @ Baga", price=3000,
         note="Parasailing + jet-ski + banana ride (per couple)"),
    dict(id="scooter", label="🛵 Scooter rental (2 days) + fuel", price=2000,
         note="Activa / Pleasure — the best way to hop beaches"),
    dict(id="spice", label="🌿 Spice plantation tour + Goan lunch", price=1400,
         note="Ponda estate walk with traditional lunch"),
    dict(id="heritage", label="⛪ Old Goa heritage walk (self-guided)", price=0,
         note="Basilica of Bom Jesus & Se Cathedral — entry free"),
    dict(id="southgoa", label="🏖️ South Goa beach day (Palolem/Agonda)", price=1200,
         note="Cabana chairs + kayaking on quieter beaches"),
]

# --- Sample reviews (shared across listings for the demo) ---------------------
REVIEWS = [
    dict(name="Ananya R.", stars=5, when="Jul 2026",
         text="Host was super responsive and the place matched the photos. "
              "Breakfast on the balcony was the highlight!"),
    dict(name="Rohit K.", stars=5, when="Jun 2026",
         text="Spotless, great AC, short walk to the beach. Perfect for a quick "
              "couple's trip from Hyderabad."),
    dict(name="Meera S.", stars=4, when="May 2026",
         text="Lovely vibe and a helpful host. WiFi was a bit patchy one evening, "
              "otherwise perfect."),
]


