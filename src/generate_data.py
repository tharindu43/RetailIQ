"""
RetailIQ – Synthetic Data Generator
=====================================
Apex Retail Corporation | Simulated Dataset
Analysis Period: 2024-01-01 to 2025-12-31

IMPORTANT: All data generated here is SYNTHETIC (artificially created).
No real customer, product, supplier, or financial data is used.
The dataset is designed to reflect realistic retail business patterns.

Random seed: 42 (all generators use this seed for reproducibility)

Usage:
    python src/generate_data.py

Output:
    data/raw/01_regions.csv
    data/raw/02_stores.csv
    data/raw/03_warehouses.csv
    data/raw/04_categories.csv
    data/raw/05_suppliers.csv
    data/raw/06_products.csv
    data/raw/07_customers.csv
    data/raw/08_sales.csv
    data/raw/09_sales_items.csv
    data/raw/10_returns.csv
    data/raw/11_inventory_snapshots.csv
    data/raw/12_purchase_orders.csv
    data/raw/13_stock_transfers.csv
"""

import os
import random
import numpy as np
import pandas as pd
from datetime import date, timedelta, datetime

# ── Reproducibility ──────────────────────────────────────────────────────────
SEED = 42
random.seed(SEED)
np.random.seed(SEED)

# ── Output directory ──────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR  = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)

# ── Analysis period ──────────────────────────────────────────────────────────
START_DATE = date(2024, 1, 1)
END_DATE   = date(2025, 12, 31)
TOTAL_DAYS = (END_DATE - START_DATE).days + 1

print("=" * 60)
print("RetailIQ – Synthetic Data Generator")
print("NOTICE: All data is synthetic / simulated")
print(f"Random seed: {SEED}")
print(f"Analysis period: {START_DATE} to {END_DATE}")
print("=" * 60)


# ═══════════════════════════════════════════════════════════════════════════════
# HELPER FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def save_csv(df, filename, label):
    """Save a DataFrame to the raw data folder and print a summary."""
    path = os.path.join(RAW_DIR, filename)
    df.to_csv(path, index=False)
    print(f"  ✓ {label}: {len(df):,} rows → {filename}")
    return df


def date_range_list(start, end):
    """Return a list of all dates from start to end inclusive."""
    delta = (end - start).days
    return [start + timedelta(days=i) for i in range(delta + 1)]


def seasonal_weight(d):
    """
    Return a demand multiplier for a given date based on retail seasonality.
    - Christmas/Holiday peak: Nov 15 – Dec 31  → 1.6×
    - Back-to-school: Aug 1 – Sep 15           → 1.25×
    - Valentine's Day: Feb 7–14                → 1.15×
    - Mother's Day: first two weeks of May     → 1.10×
    - Summer: Jun–Jul                          → 0.90×
    - January (post-holiday slump)             → 0.75×
    - Weekend boost: Sat, Sun                  → 1.20×
    """
    weight = 1.0
    month = d.month
    day   = d.day

    if month == 1:
        weight *= 0.75
    elif month == 2 and 7 <= day <= 14:
        weight *= 1.15
    elif month == 5 and day <= 14:
        weight *= 1.10
    elif month in (6, 7):
        weight *= 0.90
    elif month == 8 and day <= 15:
        weight *= 1.25
    elif month == 11 and day >= 15:
        weight *= 1.45
    elif month == 12:
        weight *= 1.60

    # Weekend boost
    if d.weekday() in (5, 6):  # Saturday, Sunday
        weight *= 1.20

    return weight


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 1 – REGIONS
# ═══════════════════════════════════════════════════════════════════════════════

regions_data = [
    (1, "East",    "E",  1.15),   # revenue multiplier for each region
    (2, "Midwest", "MW", 0.85),
    (3, "South",   "S",  1.05),
    (4, "West",    "W",  0.95),
]

regions = pd.DataFrame(regions_data, columns=["region_id", "region_name", "region_code", "_revenue_mult"])
# _revenue_mult is a generation helper; we'll drop it before saving
save_csv(regions.drop(columns=["_revenue_mult"]), "01_regions.csv", "Regions")


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 2 – STORES (25 stores, 6-7 per region)
# ═══════════════════════════════════════════════════════════════════════════════

store_cities = {
    1: [("Boston","MA"), ("New York","NY"), ("Philadelphia","PA"),
        ("Hartford","CT"), ("Albany","NY"), ("Providence","RI"), ("Newark","NJ")],
    2: [("Chicago","IL"), ("Detroit","MI"), ("Columbus","OH"),
        ("Indianapolis","IN"), ("Milwaukee","WI"), ("Kansas City","MO")],
    3: [("Atlanta","GA"), ("Dallas","TX"), ("Miami","FL"),
        ("Charlotte","NC"), ("Nashville","TN"), ("Orlando","FL"), ("Houston","TX")],
    4: [("Los Angeles","CA"), ("Seattle","WA"), ("Phoenix","AZ"),
        ("Denver","CO"), ("San Diego","CA")],
}

store_id   = 1
stores_rows = []
for region_id, cities in store_cities.items():
    for i, (city, state) in enumerate(cities):
        code    = f"{regions_data[region_id-1][2]}-{i+1:02d}"
        name    = f"Apex {regions_data[region_id-1][1]} {city}"
        sqft    = random.randint(3000, 12000)
        opened  = date(random.randint(2010, 2020), random.randint(1, 12), 1)
        stores_rows.append([store_id, name, code, region_id, city, state,
                            sqft, opened.isoformat(), 1])
        store_id += 1

stores = pd.DataFrame(stores_rows,
    columns=["store_id","store_name","store_code","region_id",
             "city","state","store_size_sqft","opened_date","is_active"])
save_csv(stores, "02_stores.csv", "Stores")


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 3 – WAREHOUSES (1 per region)
# ═══════════════════════════════════════════════════════════════════════════════

wh_data = [
    (1, "Apex East Distribution Centre",    "WH-E",  1, "Newark",        "NJ", 500000),
    (2, "Apex Midwest Distribution Centre", "WH-MW", 2, "Chicago",       "IL", 420000),
    (3, "Apex South Distribution Centre",   "WH-S",  3, "Atlanta",       "GA", 480000),
    (4, "Apex West Distribution Centre",    "WH-W",  4, "Los Angeles",   "CA", 460000),
]
warehouses = pd.DataFrame(wh_data,
    columns=["warehouse_id","warehouse_name","warehouse_code",
             "region_id","city","state","capacity_units"])
save_csv(warehouses, "03_warehouses.csv", "Warehouses")


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 4 – CATEGORIES (12)
# ═══════════════════════════════════════════════════════════════════════════════

categories_data = [
    (1,  "Electronics",         "ELEC", "Technology",   0.28),  # _margin = typical gross margin
    (2,  "Apparel",             "APPR", "Fashion",      0.52),
    (3,  "Home & Kitchen",      "HOME", "Home",         0.42),
    (4,  "Sports & Outdoors",   "SPRT", "Lifestyle",    0.38),
    (5,  "Toys & Games",        "TOYS", "Leisure",      0.45),
    (6,  "Beauty & Personal",   "BEAU", "Health",       0.55),
    (7,  "Food & Grocery",      "FOOD", "Consumables",  0.22),
    (8,  "Office Supplies",     "OFFC", "Business",     0.40),
    (9,  "Books & Media",       "BOOK", "Education",    0.35),
    (10, "Automotive",          "AUTO", "Vehicle",      0.30),
    (11, "Garden & Outdoor",    "GRDN", "Home",         0.44),
    (12, "Health & Wellness",   "HLTH", "Health",       0.50),
]
categories = pd.DataFrame(categories_data,
    columns=["category_id","category_name","category_code","department","_margin"])
save_csv(categories.drop(columns=["_margin"]), "04_categories.csv", "Categories")

# Keep margins for use in product generation
cat_margins = {r[0]: r[4] for r in categories_data}


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 5 – SUPPLIERS (35)
# ═══════════════════════════════════════════════════════════════════════════════

supplier_names = [
    "NovaTech Supplies", "PrimePath Wholesale", "GlobalMart Distributors",
    "BlueWave Logistics", "SunRise Merchandise", "EverGreen Products",
    "PeakSource Trading", "TerraGoods Co.", "BrightPath Wholesale",
    "ClearView Supply", "RedLine Traders", "NorthStar Goods",
    "EastWind Importers", "GoldLeaf Wholesale", "SilverBridge Supply",
    "FastTrack Merchandise", "OceanShore Products", "HighMark Distributors",
    "SwiftDeal Trading", "PureGoods International", "TrueValue Supply",
    "AcePeak Wholesale", "FreshStart Goods", "MegaSource Co.",
    "QuickShip Traders", "ProLine Products", "StrongBase Supplies",
    "NexGen Distributors", "PrimeStar Goods", "EcoLife Wholesale",
    "RapidRise Trading", "SteelBlue Supply", "GreenField Products",
    "MaxPoint Merchandise", "CoreBridge Distributors",
]

countries = ["USA"] * 18 + ["China"] * 8 + ["India"] * 5 + ["Mexico"] * 4

suppliers_rows = []
for i, (name, country) in enumerate(zip(supplier_names, countries)):
    sup_id      = i + 1
    code        = f"SUP-{sup_id:03d}"
    lead_time   = random.randint(5, 30)   # days
    # Some suppliers are known to be slow
    if i % 7 == 0:
        lead_time = random.randint(25, 45)
    rating = round(random.uniform(2.8, 5.0), 1)
    if i % 11 == 0:
        rating = round(random.uniform(1.5, 3.0), 1)   # a few bad suppliers

    suppliers_rows.append([
        sup_id, name, code, country,
        None,                                   # city – not always available
        f"contact{sup_id}@{code.lower()}.com",
        f"+1-555-{random.randint(1000,9999)}",
        lead_time, 1, rating
    ])

suppliers = pd.DataFrame(suppliers_rows,
    columns=["supplier_id","supplier_name","supplier_code","country",
             "city","contact_email","contact_phone",
             "lead_time_days","is_active","rating"])
save_csv(suppliers, "05_suppliers.csv", "Suppliers")


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 6 – PRODUCTS (1,200 SKUs)
# ═══════════════════════════════════════════════════════════════════════════════

# Product name fragments per category
prod_templates = {
    1:  ("Electronics",   ["Wireless Mouse","USB Hub","Bluetooth Speaker","Smart Charger",
                            "Laptop Stand","HDMI Cable","Portable SSD","LED Desk Lamp",
                            "Webcam","Keyboard","Monitor Arm","Power Strip"]),
    2:  ("Apparel",       ["Running Shoes","Denim Jacket","Cotton T-Shirt","Cargo Pants",
                            "Sports Hoodie","Yoga Pants","Leather Belt","Formal Shirt",
                            "Winter Coat","Casual Sneakers","Polo Shirt","Summer Dress"]),
    3:  ("Home & Kitchen",["Non-stick Pan","Coffee Maker","Toaster Oven","Blender",
                            "Dish Rack","Storage Bins","Knife Set","Cutting Board",
                            "Silicone Spatula","Measuring Cups","Pot & Lid","Air Fryer"]),
    4:  ("Sports",        ["Yoga Mat","Resistance Bands","Dumbbell Set","Jump Rope",
                            "Foam Roller","Water Bottle","Fitness Tracker","Tennis Racket",
                            "Swimming Goggles","Cycling Gloves","Hiking Boots","Gym Bag"]),
    5:  ("Toys & Games",  ["Building Blocks","Board Game","Puzzle Set","RC Car",
                            "Action Figure","Art Kit","Card Game","Plush Toy",
                            "Science Kit","Musical Toy","Dollhouse","Robot Kit"]),
    6:  ("Beauty",        ["Face Moisturiser","Shampoo","Conditioner","Body Lotion",
                            "Sunscreen SPF50","Lip Balm","Mascara","Foundation",
                            "Eye Shadow Palette","Hand Cream","Deodorant","Nail Polish"]),
    7:  ("Food & Grocery",["Organic Coffee","Protein Bar","Green Tea","Olive Oil",
                            "Almond Butter","Granola","Honey","Sparkling Water",
                            "Dark Chocolate","Pasta","Tomato Sauce","Rice Crackers"]),
    8:  ("Office",        ["A4 Notebook","Ballpoint Pens","Sticky Notes","Stapler",
                            "File Folders","Whiteboard Markers","Desk Organiser","Tape Dispenser",
                            "Rubber Bands","Paper Clips","Scissors","Calculator"]),
    9:  ("Books & Media", ["Fiction Novel","Self-Help Book","Business Guide","History Book",
                            "Children Book","Comic Book","Audio CD","Puzzle Book",
                            "Cookbook","Travel Guide","Language Workbook","Science Book"]),
    10: ("Automotive",    ["Car Air Freshener","Dashboard Camera","Car Phone Mount",
                            "Jump Starter","Tyre Inflator","Car Wax","Steering Cover",
                            "Sun Shade","Car Organiser","Seat Cover","Wheel Lock","LED Light Bar"]),
    11: ("Garden",        ["Garden Gloves","Watering Can","Plant Pot","Pruning Shears",
                            "Garden Hose","Seed Pack","Fertiliser","Soil Mix",
                            "Trowel Set","Bird Feeder","Lawn Sprinkler","Planter Box"]),
    12: ("Health",        ["Multivitamin","Fish Oil","Vitamin C","Probiotic",
                            "Melatonin","Collagen Supplement","Zinc","Magnesium",
                            "Protein Powder","Electrolyte Mix","First Aid Kit","Thermometer"]),
}

sizes    = ["Small", "Medium", "Large", "XL", "2-Pack", "3-Pack", "Value", "Pro", "Lite", "Plus"]
colours  = ["Black","White","Grey","Blue","Red","Green","Navy","Beige",""]

products_rows = []
prod_id = 1
# Assign categories proportionally (some categories get more SKUs)
cat_product_counts = {1:140,2:120,3:110,4:100,5:90,6:100,7:90,8:80,9:80,10:80,11:80,12:130}

for cat_id, count in cat_product_counts.items():
    cat_name, templates = prod_templates[cat_id]
    margin = cat_margins[cat_id]
    # Assign 1-4 suppliers per category, weighted toward certain suppliers
    cat_suppliers = random.sample(range(1, 36), k=min(5, 35))

    for i in range(count):
        base_name = random.choice(templates)
        mod       = random.choice(sizes)
        colour    = random.choice(colours)
        name_parts = [base_name]
        if colour:
            name_parts.append(colour)
        name_parts.append(mod)
        prod_name = " ".join(name_parts)

        code      = f"{categories_data[cat_id-1][2]}-{prod_id:04d}"
        supplier  = random.choice(cat_suppliers)

        # Realistic pricing: cost price drives selling price via margin
        cost = round(random.uniform(3.0, 120.0), 2)
        sell = round(cost / (1 - margin) * random.uniform(0.92, 1.08), 2)

        # Reorder settings – some products don't have them set (intentional gap)
        has_rop = random.random() > 0.15   # 15% have no ROP set
        rop      = random.randint(10, 150) if has_rop else None
        roq      = random.randint(50, 400) if has_rop else None

        launch = date(random.randint(2018, 2023), random.randint(1, 12), 1)
        active = 1 if random.random() > 0.05 else 0  # 5% discontinued

        products_rows.append([
            prod_id, prod_name, code, cat_id, supplier,
            cost, sell, "Each",
            round(random.uniform(0.1, 15.0), 2),
            active, rop, roq, launch.isoformat()
        ])
        prod_id += 1

products = pd.DataFrame(products_rows,
    columns=["product_id","product_name","product_code","category_id","supplier_id",
             "cost_price","selling_price","unit_of_measure","weight_kg",
             "is_active","reorder_point","reorder_quantity","launch_date"])
save_csv(products, "06_products.csv", "Products")

# Keep active products for sales generation
active_products = products[products["is_active"] == 1].copy()
print(f"    Active products for sales: {len(active_products):,}")


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 7 – CUSTOMERS (10,500 including 1 Guest record)
# ═══════════════════════════════════════════════════════════════════════════════

first_names = ["James","Mary","John","Patricia","Robert","Jennifer","Michael","Linda",
               "William","Barbara","David","Susan","Richard","Jessica","Joseph","Sarah",
               "Thomas","Karen","Charles","Lisa","Christopher","Nancy","Daniel","Betty",
               "Matthew","Margaret","Anthony","Sandra","Mark","Ashley","Donald","Emily",
               "Steven","Donna","Paul","Michelle","Andrew","Carol","Joshua","Amanda"]

last_names  = ["Smith","Johnson","Williams","Brown","Jones","Garcia","Miller","Davis",
               "Rodriguez","Martinez","Hernandez","Lopez","Gonzalez","Wilson","Anderson",
               "Thomas","Taylor","Moore","Jackson","Martin","Lee","Perez","Thompson",
               "White","Harris","Sanchez","Clark","Ramirez","Lewis","Robinson"]

us_states   = ["AL","AZ","CA","CO","CT","FL","GA","IL","IN","KY","MA","MD","MI",
               "MN","MO","NC","NJ","NM","NY","OH","OR","PA","TN","TX","VA","WA","WI"]

age_groups  = ["18-24","25-34","35-44","45-54","55+"]
age_weights = [0.15, 0.30, 0.25, 0.18, 0.12]
genders     = ["M","F",None]
loyalty_tiers = ["Bronze","Silver","Gold","Platinum"]
loyalty_weights = [0.50, 0.28, 0.15, 0.07]

customers_rows = []

# Row 1 – Guest Checkout record
customers_rows.append([
    1, "Guest", "Checkout", None, None, None, None,
    date(2024, 1, 1).isoformat(), "Guest", None, None, None
])

for i in range(2, 10502):
    fname = random.choice(first_names)
    lname = random.choice(last_names)
    state = random.choice(us_states)
    jd    = START_DATE + timedelta(days=random.randint(0, TOTAL_DAYS - 60))
    age   = random.choices(age_groups, weights=age_weights)[0]
    gen   = random.choices(genders, weights=[0.47, 0.47, 0.06])[0]
    tier  = random.choices(loyalty_tiers, weights=loyalty_weights)[0]

    # ~8% of customers have incomplete data (intentional data quality issue)
    email = f"{fname.lower()}.{lname.lower()}{i}@email.com" if random.random() > 0.08 else None
    phone = f"+1-555-{random.randint(1000,9999)}" if random.random() > 0.10 else None

    customers_rows.append([
        i, fname, lname, email, phone,
        None, state, jd.isoformat(), "Registered", gen, age, tier
    ])

customers = pd.DataFrame(customers_rows,
    columns=["customer_id","first_name","last_name","email","phone",
             "city","state","join_date","customer_type","gender","age_group","loyalty_tier"])
save_csv(customers, "07_customers.csv", "Customers")


# ═══════════════════════════════════════════════════════════════════════════════
# TABLES 8 & 9 – SALES + SALES_ITEMS (100,000+ transactions)
# ═══════════════════════════════════════════════════════════════════════════════

print("\nGenerating Sales and Sales_Items (this may take ~30-60 seconds)...")

# Region revenue multipliers
region_mults = {r[0]: r[3] for r in regions_data}
# Map store → region
store_region = dict(zip(stores["store_id"], stores["region_id"]))

# Product pools by category for basket affinity
product_by_cat = {}
for cat_id in range(1, 13):
    pool = active_products[active_products["category_id"] == cat_id]["product_id"].tolist()
    product_by_cat[cat_id] = pool

all_product_ids = active_products["product_id"].tolist()
product_info = active_products.set_index("product_id")[["cost_price","selling_price"]].to_dict("index")

channels     = ["In-Store","E-Commerce"]
chan_weights  = [0.65, 0.35]
pay_methods  = ["Card","Cash","Digital Wallet"]
pay_weights  = [0.55, 0.20, 0.25]

# Sales target: ~100,000 transactions over 730 days = ~137/day baseline
# After seasonality: peaks at ~220/day, valleys at ~95/day
BASE_DAILY_SALES = 137

sale_id = 1
item_id = 1
sales_rows      = []
sales_items_rows = []

registered_cust_ids = list(range(2, 10502))

for single_date in date_range_list(START_DATE, END_DATE):
    weight    = seasonal_weight(single_date)
    n_sales   = max(1, int(np.random.poisson(BASE_DAILY_SALES * weight)))

    for _ in range(n_sales):
        store    = random.choice(stores["store_id"].tolist())
        region   = store_region[store]
        channel  = random.choices(channels, weights=chan_weights)[0]
        pay_m    = random.choices(pay_methods, weights=pay_weights)[0]

        # ~30% guest checkout, 70% registered (registered more for E-Commerce)
        if channel == "E-Commerce":
            cust_id = random.choices(
                [1] + random.sample(registered_cust_ids, k=min(500, len(registered_cust_ids))),
                weights=[0.15] + [1.0]*min(500, len(registered_cust_ids))
            )[0]
        else:
            cust_id = 1 if random.random() < 0.35 else random.choice(registered_cust_ids)

        # ~0.5% cancelled sales
        if random.random() < 0.005:
            status = "Cancelled"
        else:
            status = "Completed"

        # Number of items per basket: usually 1-5, occasionally more
        n_items = int(np.random.choice([1,2,3,4,5,6,7,8],
                                       p=[0.25,0.28,0.22,0.12,0.07,0.03,0.02,0.01]))

        # Build basket – sometimes items cluster in a category (affinity)
        anchor_cat = random.randint(1, 12)
        anchor_pool = product_by_cat.get(anchor_cat, all_product_ids)

        chosen_products = []
        for item_num in range(n_items):
            if item_num == 0 or random.random() < 0.60:
                pid = random.choice(anchor_pool) if anchor_pool else random.choice(all_product_ids)
            else:
                # Cross-category item
                pid = random.choice(all_product_ids)
            chosen_products.append(pid)

        # Calculate totals
        gross_total  = 0.0
        discount_sum = 0.0
        line_items   = []

        for pid in chosen_products:
            info  = product_info.get(pid, {"cost_price":10.0, "selling_price":15.0})
            qty   = int(np.random.choice([1,2,3,4,5], p=[0.65,0.20,0.08,0.04,0.03]))

            # Apply regional price variation
            unit_price = round(info["selling_price"] * region_mults[region] * random.uniform(0.97, 1.03), 2)

            # Discount: most items 0%, some promotional
            if random.random() < 0.25:   # 25% of line items have a discount
                disc_pct = round(random.choice([0.05,0.10,0.15,0.20,0.25,0.30]), 2)
            else:
                disc_pct = 0.0

            line_total = round(unit_price * qty * (1 - disc_pct), 2)
            cost_pu    = round(info["cost_price"], 2)

            gross_total  += unit_price * qty
            discount_sum += unit_price * qty * disc_pct

            line_items.append((item_id, sale_id, pid, qty, unit_price, disc_pct, line_total, cost_pu))
            item_id += 1

        gross_total  = round(gross_total, 2)
        discount_sum = round(discount_sum, 2)
        net_amount   = round(gross_total - discount_sum, 2)

        # Sale time: store hours 9am-9pm; E-Commerce 24h
        if channel == "In-Store":
            hour = random.randint(9, 20)
        else:
            hour = random.randint(0, 23)
        sale_time = f"{hour:02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}"

        sales_rows.append([
            sale_id, single_date.isoformat(), sale_time,
            store, cust_id, channel, pay_m, status,
            gross_total, discount_sum, net_amount, None
        ])

        if status == "Completed":
            for li in line_items:
                sales_items_rows.append(li)

        sale_id += 1

sales = pd.DataFrame(sales_rows,
    columns=["sale_id","sale_date","sale_time","store_id","customer_id",
             "channel","payment_method","sale_status",
             "total_amount","discount_amount","net_amount","notes"])

sales_items = pd.DataFrame(sales_items_rows,
    columns=["item_id","sale_id","product_id","quantity","unit_price",
             "discount_pct","line_total","cost_per_unit"])

save_csv(sales, "08_sales.csv", "Sales")
save_csv(sales_items, "09_sales_items.csv", "Sales_Items")


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 10 – RETURNS (~3% of completed line items)
# ═══════════════════════════════════════════════════════════════════════════════

print("\nGenerating Returns...")

completed_items = sales_items.merge(
    sales[sales["sale_status"]=="Completed"][["sale_id","sale_date","customer_id","store_id"]],
    on="sale_id"
)

# Sample ~3% for returns
return_sample = completed_items.sample(frac=0.030, random_state=SEED)

return_reasons    = ["Defective","Wrong Item","Changed Mind","Damaged","Other"]
return_weights    = [0.30, 0.20, 0.25, 0.15, 0.10]

returns_rows = []
for rid, (_, row) in enumerate(return_sample.iterrows(), start=1):
    # Return date: 1–30 days after sale
    sale_dt   = date.fromisoformat(row["sale_date"])
    return_dt = sale_dt + timedelta(days=random.randint(1, 30))
    if return_dt > END_DATE:
        return_dt = END_DATE

    reason      = random.choices(return_reasons, weights=return_weights)[0]
    qty_ret     = min(row["quantity"], random.randint(1, max(1, row["quantity"])))
    refund_amt  = round(row["unit_price"] * qty_ret * (1 - row["discount_pct"]), 2)
    restocked   = 1 if reason not in ("Defective", "Damaged") else 0

    returns_rows.append([
        rid, row["sale_id"], row["item_id"], row["product_id"],
        row["customer_id"], return_dt.isoformat(), qty_ret,
        reason, refund_amt, restocked
    ])

returns = pd.DataFrame(returns_rows,
    columns=["return_id","original_sale_id","original_item_id","product_id",
             "customer_id","return_date","quantity_returned",
             "return_reason","refund_amount","restocked"])
save_csv(returns, "10_returns.csv", "Returns")


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 11 – INVENTORY_SNAPSHOTS (monthly, per store × product subset)
# ═══════════════════════════════════════════════════════════════════════════════

print("\nGenerating Inventory Snapshots (this may take ~30-60 seconds)...")

# Not every product is stocked in every store
# Each store stocks ~600 of the 1,200 active products
snapshot_rows = []
snap_id = 1

snapshot_months = pd.date_range(START_DATE.isoformat(), END_DATE.isoformat(), freq="MS")

store_ids_list = stores["store_id"].tolist()
active_prod_ids = active_products["product_id"].tolist()

# Pre-assign each store a fixed product assortment (~600 products)
rng_snap = np.random.default_rng(SEED + 1)
store_assortments = {}
for sid in store_ids_list:
    n_prods = rng_snap.integers(500, 700)
    store_assortments[sid] = list(rng_snap.choice(active_prod_ids, size=n_prods, replace=False))

# Compute monthly sales per product per store for realism
monthly_sales = (
    sales_items.merge(sales[["sale_id","sale_date","store_id"]], on="sale_id")
    .assign(month=lambda df: pd.to_datetime(df["sale_date"]).dt.to_period("M"))
    .groupby(["store_id","product_id","month"])["quantity"].sum()
    .reset_index()
)
monthly_sales_dict = {}
for _, row in monthly_sales.iterrows():
    key = (row["store_id"], row["product_id"], str(row["month"]))
    monthly_sales_dict[key] = int(row["quantity"])

for month_start in snapshot_months:
    snap_date = month_start.date()
    period_key = str(month_start.to_period("M"))

    for sid in store_ids_list:
        assortment = store_assortments[sid]
        for pid in assortment:
            # Monthly demand for this product in this store
            demand = monthly_sales_dict.get((sid, pid, period_key), 0)

            # Starting stock: random 20-300 units, reduced by demand, random replenishment
            base_stock = int(rng_snap.integers(20, 200))
            repl       = int(rng_snap.integers(0, 150))  # replenishment received
            qty_oh     = max(0, base_stock - demand + repl)

            # 8% chance of stock-out pattern
            if rng_snap.random() < 0.08:
                qty_oh = 0

            qty_res      = int(rng_snap.integers(0, min(5, max(1, qty_oh // 10 + 1))))
            stock_out    = 1 if qty_oh == 0 else 0

            # Check against product reorder point
            prod_rop = products.loc[products["product_id"] == pid, "reorder_point"].values
            rop_val  = int(prod_rop[0]) if len(prod_rop) > 0 and prod_rop[0] is not None and not pd.isna(prod_rop[0]) else 50
            reorder_flag = 1 if qty_oh < rop_val else 0

            snapshot_rows.append([
                snap_id, snap_date.isoformat(), sid, pid,
                qty_oh, qty_res, reorder_flag, stock_out
            ])
            snap_id += 1

inv_snapshots = pd.DataFrame(snapshot_rows,
    columns=["snapshot_id","snapshot_date","store_id","product_id",
             "quantity_on_hand","quantity_reserved","reorder_flag","stock_out_flag"])
save_csv(inv_snapshots, "11_inventory_snapshots.csv", "Inventory_Snapshots")


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 12 – PURCHASE_ORDERS (~8,000)
# ═══════════════════════════════════════════════════════════════════════════════

print("\nGenerating Purchase Orders...")

po_rows = []
po_id = 1

# Products grouped by supplier
prod_by_supplier = active_products.groupby("supplier_id")["product_id"].apply(list).to_dict()
supplier_lead_times = dict(zip(suppliers["supplier_id"], suppliers["lead_time_days"]))
wh_region = dict(zip(warehouses["warehouse_id"], warehouses["region_id"]))
# Map warehouse to region for routing
wh_ids = warehouses["warehouse_id"].tolist()

TARGET_POS = 8000
po_dates   = [START_DATE + timedelta(days=random.randint(0, TOTAL_DAYS - 60)) for _ in range(TARGET_POS)]
po_dates.sort()

for od in po_dates:
    sup_id    = random.choice(suppliers["supplier_id"].tolist())
    wh_id     = random.choice(wh_ids)
    prod_pool = prod_by_supplier.get(sup_id, active_prod_ids)
    prod_id   = random.choice(prod_pool) if prod_pool else random.choice(active_prod_ids)

    lead   = supplier_lead_times.get(sup_id, 14)
    # Some suppliers are late
    actual_delay = 0
    if random.random() < 0.18:   # 18% are late
        actual_delay = random.randint(1, 15)

    promised = od + timedelta(days=lead)
    actual   = od + timedelta(days=lead + actual_delay)

    qty_ordered  = random.randint(50, 500)
    qty_received = qty_ordered if random.random() > 0.10 else int(qty_ordered * random.uniform(0.70, 0.99))

    cost = round(active_products.loc[active_products["product_id"] == prod_id, "cost_price"].values[0], 2) if prod_id in active_products["product_id"].values else 10.0

    is_on_time  = 1 if actual <= promised else 0
    is_in_full  = 1 if qty_received == qty_ordered else 0

    # Status: if actual delivery is after END_DATE, it's pending
    if actual > END_DATE:
        status       = "Pending"
        actual_str   = None
        is_on_time   = None
        is_in_full   = None
        qty_received = None
    else:
        status     = "Delivered" if qty_received == qty_ordered else "Partial"
        actual_str = actual.isoformat()

    po_rows.append([
        po_id, f"PO-{po_id:06d}", sup_id, wh_id, prod_id,
        od.isoformat(), promised.isoformat(), actual_str,
        qty_ordered, qty_received, cost, status, is_on_time, is_in_full
    ])
    po_id += 1

purchase_orders = pd.DataFrame(po_rows,
    columns=["po_id","po_number","supplier_id","warehouse_id","product_id",
             "order_date","promised_delivery_date","actual_delivery_date",
             "quantity_ordered","quantity_received","unit_cost",
             "po_status","is_on_time","is_in_full"])
save_csv(purchase_orders, "12_purchase_orders.csv", "Purchase_Orders")


# ═══════════════════════════════════════════════════════════════════════════════
# TABLE 13 – STOCK_TRANSFERS (~5,000)
# ═══════════════════════════════════════════════════════════════════════════════

print("\nGenerating Stock Transfers...")

# Region → warehouse mapping
region_to_wh = dict(zip(warehouses["region_id"], warehouses["warehouse_id"]))
store_to_region = dict(zip(stores["store_id"], stores["region_id"]))

transfer_rows = []
for t_id in range(1, 5001):
    store_id  = random.choice(store_ids_list)
    region    = store_to_region[store_id]
    wh_id     = region_to_wh[region]
    prod_id   = random.choice(active_prod_ids)
    qty       = random.randint(10, 300)
    t_date    = START_DATE + timedelta(days=random.randint(0, TOTAL_DAYS - 1))
    status    = random.choices(["Completed","In-Transit","Cancelled"],
                               weights=[0.88, 0.08, 0.04])[0]
    requester = random.choice(["Store Manager","System Auto","Operations Team",None])

    transfer_rows.append([
        t_id, t_date.isoformat(), wh_id, store_id,
        prod_id, qty, status, requester
    ])

stock_transfers = pd.DataFrame(transfer_rows,
    columns=["transfer_id","transfer_date","from_warehouse_id","to_store_id",
             "product_id","quantity_transferred","transfer_status","requested_by"])
save_csv(stock_transfers, "13_stock_transfers.csv", "Stock_Transfers")


# ═══════════════════════════════════════════════════════════════════════════════
# FINAL SUMMARY
# ═══════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("DATA GENERATION COMPLETE")
print("=" * 60)
print(f"{'Table':<30} {'Rows':>10}")
print("-" * 42)
files_counts = [
    ("01_regions.csv",             len(regions)),
    ("02_stores.csv",              len(stores)),
    ("03_warehouses.csv",          len(warehouses)),
    ("04_categories.csv",          len(categories)),
    ("05_suppliers.csv",           len(suppliers)),
    ("06_products.csv",            len(products)),
    ("07_customers.csv",           len(customers)),
    ("08_sales.csv",               len(sales)),
    ("09_sales_items.csv",         len(sales_items)),
    ("10_returns.csv",             len(returns)),
    ("11_inventory_snapshots.csv", len(inv_snapshots)),
    ("12_purchase_orders.csv",     len(purchase_orders)),
    ("13_stock_transfers.csv",     len(stock_transfers)),
]
total = 0
for fname, cnt in files_counts:
    print(f"  {fname:<30} {cnt:>10,}")
    total += cnt
print("-" * 42)
print(f"  {'TOTAL ROWS':<30} {total:>10,}")
print("=" * 60)
print(f"\nAll files saved to: {RAW_DIR}")
print("REMINDER: This is SYNTHETIC data. Do not use for real business decisions.")
