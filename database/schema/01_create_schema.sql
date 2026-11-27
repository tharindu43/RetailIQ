-- ============================================================
-- RetailIQ – Database Schema
-- File: database/schema/01_create_schema.sql
-- Database: SQLite (retailiq.db)
-- Project: Apex Retail Corporation – RetailIQ Analytics
-- ============================================================
-- IMPORTANT: All data loaded into this database is SYNTHETIC.
-- No real business data is used.
-- ============================================================

PRAGMA foreign_keys = ON;

-- Drop tables if they exist (for clean reload)
DROP TABLE IF EXISTS Stock_Transfers;
DROP TABLE IF EXISTS Purchase_Orders;
DROP TABLE IF EXISTS Inventory_Snapshots;
DROP TABLE IF EXISTS Returns;
DROP TABLE IF EXISTS Sales_Items;
DROP TABLE IF EXISTS Sales;
DROP TABLE IF EXISTS Customers;
DROP TABLE IF EXISTS Products;
DROP TABLE IF EXISTS Suppliers;
DROP TABLE IF EXISTS Categories;
DROP TABLE IF EXISTS Warehouses;
DROP TABLE IF EXISTS Stores;
DROP TABLE IF EXISTS Regions;


-- ─────────────────────────────────────────────────────────────
-- TABLE 1: Regions
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Regions (
    region_id    INTEGER PRIMARY KEY,
    region_name  TEXT    NOT NULL,
    region_code  TEXT    NOT NULL UNIQUE
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 2: Stores
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Stores (
    store_id        INTEGER PRIMARY KEY,
    store_name      TEXT    NOT NULL,
    store_code      TEXT    NOT NULL UNIQUE,
    region_id       INTEGER NOT NULL REFERENCES Regions(region_id),
    city            TEXT    NOT NULL,
    state           TEXT    NOT NULL,
    store_size_sqft INTEGER,
    opened_date     DATE    NOT NULL,
    is_active       INTEGER NOT NULL DEFAULT 1
        CHECK (is_active IN (0, 1))
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 3: Warehouses
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Warehouses (
    warehouse_id    INTEGER PRIMARY KEY,
    warehouse_name  TEXT    NOT NULL,
    warehouse_code  TEXT    NOT NULL UNIQUE,
    region_id       INTEGER NOT NULL REFERENCES Regions(region_id),
    city            TEXT    NOT NULL,
    state           TEXT    NOT NULL,
    capacity_units  INTEGER NOT NULL
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 4: Categories
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Categories (
    category_id    INTEGER PRIMARY KEY,
    category_name  TEXT    NOT NULL UNIQUE,
    category_code  TEXT    NOT NULL UNIQUE,
    department     TEXT    NOT NULL
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 5: Suppliers
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Suppliers (
    supplier_id    INTEGER PRIMARY KEY,
    supplier_name  TEXT    NOT NULL,
    supplier_code  TEXT    NOT NULL UNIQUE,
    country        TEXT    NOT NULL,
    city           TEXT,
    contact_email  TEXT,
    contact_phone  TEXT,
    lead_time_days INTEGER NOT NULL DEFAULT 14,
    is_active      INTEGER NOT NULL DEFAULT 1
        CHECK (is_active IN (0, 1)),
    rating         REAL
        CHECK (rating IS NULL OR (rating >= 1.0 AND rating <= 5.0))
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 6: Products
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Products (
    product_id       INTEGER PRIMARY KEY,
    product_name     TEXT    NOT NULL,
    product_code     TEXT    NOT NULL UNIQUE,
    category_id      INTEGER NOT NULL REFERENCES Categories(category_id),
    supplier_id      INTEGER NOT NULL REFERENCES Suppliers(supplier_id),
    cost_price       REAL    NOT NULL CHECK (cost_price > 0),
    selling_price    REAL    NOT NULL CHECK (selling_price > 0),
    unit_of_measure  TEXT    NOT NULL DEFAULT 'Each',
    weight_kg        REAL,
    is_active        INTEGER NOT NULL DEFAULT 1
        CHECK (is_active IN (0, 1)),
    reorder_point    INTEGER,
    reorder_quantity INTEGER,
    launch_date      DATE    NOT NULL
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 7: Customers
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Customers (
    customer_id    INTEGER PRIMARY KEY,
    first_name     TEXT,
    last_name      TEXT,
    email          TEXT,
    phone          TEXT,
    city           TEXT,
    state          TEXT,
    join_date      DATE    NOT NULL,
    customer_type  TEXT    NOT NULL DEFAULT 'Registered'
        CHECK (customer_type IN ('Registered', 'Guest')),
    gender         TEXT
        CHECK (gender IN ('M', 'F') OR gender IS NULL),
    age_group      TEXT,
    loyalty_tier   TEXT
        CHECK (loyalty_tier IN ('Bronze','Silver','Gold','Platinum') OR loyalty_tier IS NULL)
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 8: Sales
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Sales (
    sale_id         INTEGER PRIMARY KEY,
    sale_date       DATE    NOT NULL,
    sale_time       TEXT,
    store_id        INTEGER NOT NULL REFERENCES Stores(store_id),
    customer_id     INTEGER NOT NULL REFERENCES Customers(customer_id),
    channel         TEXT    NOT NULL
        CHECK (channel IN ('In-Store', 'E-Commerce')),
    payment_method  TEXT,
    sale_status     TEXT    NOT NULL DEFAULT 'Completed'
        CHECK (sale_status IN ('Completed', 'Cancelled', 'Refunded')),
    total_amount    REAL    NOT NULL CHECK (total_amount >= 0),
    discount_amount REAL    NOT NULL DEFAULT 0 CHECK (discount_amount >= 0),
    net_amount      REAL    NOT NULL CHECK (net_amount >= 0),
    notes           TEXT
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 9: Sales_Items
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Sales_Items (
    item_id       INTEGER PRIMARY KEY,
    sale_id       INTEGER NOT NULL REFERENCES Sales(sale_id),
    product_id    INTEGER NOT NULL REFERENCES Products(product_id),
    quantity      INTEGER NOT NULL CHECK (quantity >= 1),
    unit_price    REAL    NOT NULL CHECK (unit_price > 0),
    discount_pct  REAL    NOT NULL DEFAULT 0
        CHECK (discount_pct >= 0 AND discount_pct < 1),
    line_total    REAL    NOT NULL CHECK (line_total >= 0),
    cost_per_unit REAL    NOT NULL CHECK (cost_per_unit > 0)
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 10: Returns
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Returns (
    return_id          INTEGER PRIMARY KEY,
    original_sale_id   INTEGER NOT NULL REFERENCES Sales(sale_id),
    original_item_id   INTEGER NOT NULL REFERENCES Sales_Items(item_id),
    product_id         INTEGER NOT NULL REFERENCES Products(product_id),
    customer_id        INTEGER NOT NULL REFERENCES Customers(customer_id),
    return_date        DATE    NOT NULL,
    quantity_returned  INTEGER NOT NULL CHECK (quantity_returned >= 1),
    return_reason      TEXT    NOT NULL
        CHECK (return_reason IN ('Defective','Wrong Item','Changed Mind','Damaged','Other')),
    refund_amount      REAL    NOT NULL CHECK (refund_amount >= 0),
    restocked          INTEGER NOT NULL DEFAULT 0
        CHECK (restocked IN (0, 1))
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 11: Inventory_Snapshots
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Inventory_Snapshots (
    snapshot_id       INTEGER PRIMARY KEY,
    snapshot_date     DATE    NOT NULL,
    store_id          INTEGER NOT NULL REFERENCES Stores(store_id),
    product_id        INTEGER NOT NULL REFERENCES Products(product_id),
    quantity_on_hand  INTEGER NOT NULL DEFAULT 0 CHECK (quantity_on_hand >= 0),
    quantity_reserved INTEGER NOT NULL DEFAULT 0 CHECK (quantity_reserved >= 0),
    reorder_flag      INTEGER NOT NULL DEFAULT 0 CHECK (reorder_flag IN (0, 1)),
    stock_out_flag    INTEGER NOT NULL DEFAULT 0 CHECK (stock_out_flag IN (0, 1))
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 12: Purchase_Orders
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Purchase_Orders (
    po_id                   INTEGER PRIMARY KEY,
    po_number               TEXT    NOT NULL UNIQUE,
    supplier_id             INTEGER NOT NULL REFERENCES Suppliers(supplier_id),
    warehouse_id            INTEGER NOT NULL REFERENCES Warehouses(warehouse_id),
    product_id              INTEGER NOT NULL REFERENCES Products(product_id),
    order_date              DATE    NOT NULL,
    promised_delivery_date  DATE    NOT NULL,
    actual_delivery_date    DATE,
    quantity_ordered        INTEGER NOT NULL CHECK (quantity_ordered > 0),
    quantity_received       INTEGER CHECK (quantity_received >= 0),
    unit_cost               REAL    NOT NULL CHECK (unit_cost > 0),
    po_status               TEXT    NOT NULL
        CHECK (po_status IN ('Pending','Delivered','Partial','Cancelled')),
    is_on_time              INTEGER CHECK (is_on_time IN (0, 1) OR is_on_time IS NULL),
    is_in_full              INTEGER CHECK (is_in_full IN (0, 1) OR is_in_full IS NULL)
);


-- ─────────────────────────────────────────────────────────────
-- TABLE 13: Stock_Transfers
-- ─────────────────────────────────────────────────────────────
CREATE TABLE Stock_Transfers (
    transfer_id          INTEGER PRIMARY KEY,
    transfer_date        DATE    NOT NULL,
    from_warehouse_id    INTEGER NOT NULL REFERENCES Warehouses(warehouse_id),
    to_store_id          INTEGER NOT NULL REFERENCES Stores(store_id),
    product_id           INTEGER NOT NULL REFERENCES Products(product_id),
    quantity_transferred INTEGER NOT NULL CHECK (quantity_transferred > 0),
    transfer_status      TEXT    NOT NULL
        CHECK (transfer_status IN ('Completed','In-Transit','Cancelled')),
    requested_by         TEXT
);


-- ─────────────────────────────────────────────────────────────
-- PERFORMANCE INDEXES
-- ─────────────────────────────────────────────────────────────
-- These indexes speed up the most common analytical queries.

CREATE INDEX idx_sales_date        ON Sales(sale_date);
CREATE INDEX idx_sales_store       ON Sales(store_id);
CREATE INDEX idx_sales_customer    ON Sales(customer_id);
CREATE INDEX idx_sales_channel     ON Sales(channel);
CREATE INDEX idx_sales_status      ON Sales(sale_status);

CREATE INDEX idx_items_sale        ON Sales_Items(sale_id);
CREATE INDEX idx_items_product     ON Sales_Items(product_id);

CREATE INDEX idx_returns_sale      ON Returns(original_sale_id);
CREATE INDEX idx_returns_product   ON Returns(product_id);
CREATE INDEX idx_returns_date      ON Returns(return_date);

CREATE INDEX idx_inv_date_store    ON Inventory_Snapshots(snapshot_date, store_id);
CREATE INDEX idx_inv_product       ON Inventory_Snapshots(product_id);
CREATE INDEX idx_inv_stockout      ON Inventory_Snapshots(stock_out_flag);

CREATE INDEX idx_po_supplier       ON Purchase_Orders(supplier_id);
CREATE INDEX idx_po_date           ON Purchase_Orders(order_date);
CREATE INDEX idx_po_status         ON Purchase_Orders(po_status);

CREATE INDEX idx_transfer_wh       ON Stock_Transfers(from_warehouse_id);
CREATE INDEX idx_transfer_store    ON Stock_Transfers(to_store_id);

-- ─────────────────────────────────────────────────────────────
-- SCHEMA CREATION COMPLETE
-- ─────────────────────────────────────────────────────────────
-- Run database/loading/02_load_data.py to populate tables.
