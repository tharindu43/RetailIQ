# RetailIQ – KPI Definitions
**Apex Retail Corporation | Reference Document**

> This document defines every KPI calculated in the RetailIQ project.
> For each KPI: formula, business meaning, source fields, assumptions, and known limitations.

---

## SALES KPIs

---

### 1. Gross Revenue

**Formula:**  
`Gross Revenue = SUM(Sales_Items.unit_price × Sales_Items.quantity)`

**Business Meaning:**  
Total sales value before discounts, returns, or any deductions. Represents the top-line performance of the business.

**Source Fields:** `Sales_Items.unit_price`, `Sales_Items.quantity`

**Assumptions:**  
- Only completed sales are included (Sales.sale_status = 'Completed')
- Cancelled and refunded transactions are excluded

**Limitations:**  
Not a measure of profitability. Does not account for what was paid back through returns.

---

### 2. Net Revenue

**Formula:**  
`Net Revenue = Gross Revenue − Total Discounts − Total Refunds`

**Business Meaning:**  
The revenue Apex actually retains after promotional discounts and product returns. A more realistic revenue figure than Gross Revenue.

**Source Fields:**  
`Sales_Items.line_total` (already net of discount per line), `Returns.refund_amount`

**Assumptions:**  
- `line_total = unit_price × quantity × (1 − discount_pct)` (already calculated)
- Refund amounts are deducted from the period in which the return occurred

**Limitations:**  
Timing differences between sale and return dates can create slight period mismatches.

---

### 3. Gross Profit

**Formula:**  
`Gross Profit = Net Revenue − COGS`  
`COGS = SUM(Sales_Items.cost_per_unit × Sales_Items.quantity)`

**Business Meaning:**  
Profit after deducting the direct cost of goods sold. Shows how much margin the business generates before operating expenses.

**Source Fields:** `Sales_Items.cost_per_unit`, `Sales_Items.quantity`, Net Revenue

**Assumptions:**  
- `cost_per_unit` reflects the product cost at time of sale
- Operating costs (rent, staff, utilities) are NOT included — this is gross, not net profit

**Limitations:**  
This project does not have operating expense data. Gross Profit overstates actual profitability.

---

### 4. Gross Profit Margin %

**Formula:**  
`Gross Profit Margin = (Gross Profit / Net Revenue) × 100`

**Business Meaning:**  
Percentage of each revenue dollar that is kept as gross profit. Industry benchmark for retail is typically 25–50%.

**Assumptions:** Same as Gross Profit. Requires Net Revenue > 0.

---

### 5. Average Order Value (AOV)

**Formula:**  
`AOV = Net Revenue / Total Completed Orders`

**Business Meaning:**  
Average amount spent per transaction. Useful for measuring the effect of upselling strategies and basket size.

**Source Fields:** `Sales.sale_id`, `Sales.net_amount`

---

### 6. Return Rate

**Formula:**  
`Return Rate = (COUNT(Returns rows) / COUNT(Sales_Items rows)) × 100`

**Business Meaning:**  
Percentage of items sold that are subsequently returned. High return rates indicate product quality issues, customer dissatisfaction, or misleading product descriptions.

**Source Fields:** `Returns`, `Sales_Items`

**Assumptions:** Only completed sales are in the denominator.

---

### 7. Discount Rate

**Formula:**  
`Discount Rate = (Total Discounts / Gross Revenue) × 100`  
`Total Discounts = SUM(Sales_Items.unit_price × Sales_Items.quantity × Sales_Items.discount_pct)`

**Business Meaning:**  
Proportion of potential revenue given away as discounts. High discount rates reduce margins.

---

### 8. Revenue Growth

**Formula:**  
`Revenue Growth = ((Current Period Revenue − Prior Period Revenue) / Prior Period Revenue) × 100`

**Business Meaning:**  
Year-over-year (YoY) or month-over-month (MoM) growth in revenue. Indicates business trajectory.

**Limitations:** Only 2 full years of data available. MoM comparisons are more granular but more volatile.

---

## INVENTORY KPIs

---

### 9. Inventory Value

**Formula:**  
`Inventory Value = SUM(Inventory_Snapshots.quantity_on_hand × Products.cost_price)`

**Business Meaning:**  
Total capital tied up in stock. High inventory value is not always bad — depends on turnover rate.

---

### 10. Inventory Turnover

**Formula:**  
`Inventory Turnover = COGS / Average Inventory Value`  
`Average Inventory Value = (Opening Inventory Value + Closing Inventory Value) / 2`

**Business Meaning:**  
How many times the stock is sold and replenished in a period. Higher is generally better (less capital tied up).

**Assumptions:**  
- Calculated annually
- Average inventory uses January and December snapshots

---

### 11. Days Inventory Outstanding (DIO)

**Formula:**  
`DIO = 365 / Inventory Turnover`

**Business Meaning:**  
Average number of days it takes to sell through inventory. Lower is better for most categories.

---

### 12. Stock-out Rate

**Formula:**  
`Stock-out Rate = (COUNT of snapshots where stock_out_flag = 1) / (Total snapshots) × 100`

**Business Meaning:**  
Percentage of time a product is out of stock at a given location. Persistent stock-outs indicate a supply chain or demand-planning failure.

---

### 13. Reorder Point (ROP)

**Formula:**  
`ROP = (Average Daily Demand × Lead Time in Days) + Safety Stock`  
`Safety Stock = Z × σ(demand) × √(Lead Time)`  
Where Z = 1.645 for 95% service level.

**Business Meaning:**  
The stock level at which a replenishment order must be placed to avoid a stock-out during the lead time period.

**Source Fields:** `Sales_Items` (demand), `Purchase_Orders.lead_time_days`

**Assumptions:**  
- Demand approximated from historical daily sales per product
- Lead time from supplier's standard `lead_time_days`
- 95% service level assumed

---

### 14. Deadstock Value

**Formula:**  
`Deadstock Value = SUM(quantity_on_hand × cost_price)` for products with zero sales in the last 90 days

**Business Meaning:**  
Capital locked in products that are not selling. Deadstock drives markdowns, write-offs, or liquidation decisions.

**Assumptions:** 90-day threshold used as the deadstock window (industry standard varies 60–120 days).

---

## SUPPLIER KPIs

---

### 15. On-Time In-Full (OTIF)

**Formula:**  
`OTIF = (COUNT of POs where is_on_time = 1 AND is_in_full = 1) / COUNT(all POs) × 100`

**Business Meaning:**  
The gold standard supplier reliability metric. A PO counts as OTIF only if it arrived by the promised date AND with the full quantity ordered.

**Source Fields:** `Purchase_Orders.is_on_time`, `Purchase_Orders.is_in_full`

---

### 16. Average Supplier Lead Time

**Formula:**  
`Avg Lead Time = MEAN(actual_delivery_date − order_date)` in days, per supplier

**Business Meaning:**  
How long it actually takes a supplier to deliver. Compare to their promised lead time to identify chronic delays.

**Source Fields:** `Purchase_Orders.order_date`, `Purchase_Orders.actual_delivery_date`

**Limitations:** Only delivered POs have an actual_delivery_date. Pending POs are excluded.

---

### 17. Supplier Defect Rate

**Formula:**  
`Defect Rate = (SUM quantity_returned where reason = 'Defective') / SUM quantity_received × 100`

**Business Meaning:**  
Proportion of a supplier's products that are returned as defective. High defect rates increase return handling costs and damage customer trust.

**Source Fields:** `Returns.return_reason`, `Purchase_Orders.quantity_received`

**Assumptions:** "Defective" return reason in Returns table is attributed back to the product's supplier.

---

### 18. Purchase Order Volume

**Formula:**  
`PO Volume = SUM(quantity_ordered × unit_cost)` per supplier

**Business Meaning:**  
Total spend with each supplier. Used for supplier prioritisation and negotiation leverage.

---

## STORE AND WAREHOUSE KPIs

---

### 19. Store Revenue

`Store Revenue = SUM(Sales_Items.line_total)` for a given store

---

### 20. Sales Density

**Formula:**  
`Sales Density = Store Revenue / Store Size (sq ft)`

**Business Meaning:**  
Revenue generated per square foot of retail space. A common retail efficiency metric. Higher density means the store is using its space more productively.

**Source Fields:** `Sales`, `Stores.store_size_sqft`

**Limitations:** Store size data is approximate (synthetic). Real store productivity analysis also includes foot traffic data, which is not available.

---

### 21. Stock Transfer Volume

`Transfer Volume = SUM(quantity_transferred)` per warehouse

---

### 22. Warehouse Fulfilment Performance

`Fulfilment Rate = Completed Transfers / Total Transfers × 100` per warehouse

---

## CUSTOMER AND PRODUCT KPIs

---

### 23. RFM Segments

**Method:** Each customer is scored on three dimensions:

| Dimension | Definition |
|-----------|-----------|
| Recency (R) | Days since last purchase (lower = better, score 4 = most recent) |
| Frequency (F) | Total number of distinct transactions (higher = better) |
| Monetary (M) | Total spend (higher = better) |

**Scoring:** Each dimension split into 4 quartiles and scored 1–4. Combined score (e.g., "4-4-4") used to assign segment labels.

**Segments Used:**
- Champions (R=4, F=4, M=4)
- Loyal Customers (R≥3, F≥3)
- At Risk (R=1 or 2, F≥3)
- New Customers (R=4, F=1)
- Lost Customers (R=1, F=1)
- Others

**Source Fields:** `Sales.sale_date`, `Sales.customer_id`, `Sales.net_amount`

**Limitations:** RFM is a behavioural model only. It does not predict future behaviour with certainty.

---

### 24. Customer Lifetime Value (CLV) – Simplified

**Formula:**  
`CLV = AOV × Purchase Frequency × Customer Lifespan`  
Where:  
- AOV = customer's average transaction value  
- Purchase Frequency = total orders / months active  
- Customer Lifespan = estimated based on registration date to last purchase

**Business Meaning:**  
Estimated total revenue a customer will generate over their relationship with Apex. Used to prioritise retention efforts.

**Assumptions and Limitations:**  
This is a simplified historical CLV calculation, not a predictive model. Only 2 years of data are available, which limits the accuracy of lifespan estimates. Treat as directional guidance, not a precise financial projection.

---

### 25. Product Margin Contribution

**Formula:**  
`Margin Contribution = SUM((unit_price − cost_per_unit) × quantity)`  
`Margin Contribution % = Margin Contribution / SUM(line_total) × 100`

**Business Meaning:**  
How much gross profit each product contributes to the total. Products with high revenue but thin margins may be less valuable than they appear.

---

### 26. Market Basket Associations

**Method:** Apriori algorithm (mlxtend library)

**Key Metrics:**
| Metric | Formula | Meaning |
|--------|---------|---------|
| Support | P(A and B) | How often items appear together |
| Confidence | P(B given A) | How often B is bought when A is bought |
| Lift | Confidence / P(B) | Strength of association (>1 = positive) |

**Thresholds Used:**
- Minimum support: 0.01 (1% of transactions)
- Minimum confidence: 0.3 (30% co-purchase rate)
- Minimum lift: 1.5

**Business Use:** Cross-selling recommendations and store layout optimisation.

---

## EXECUTIVE KPIs

---

### 27. Cash-to-Cash Cycle

**Formula:**  
`C2C = DIO + DSO − DPO`  
Where:  
- DIO = Days Inventory Outstanding (calculated above)  
- DSO = Days Sales Outstanding (not directly calculable — payment timing not tracked)  
- DPO = Days Payable Outstanding (supplier payment terms not in dataset)

**Status:** ⚠️ **Partially calculable.** DIO is available. DSO and DPO cannot be calculated from the available data. This KPI is noted with its limitation in the analysis.

---

### 28. Recovery Value

**Formula:**  
`Recovery Value = SUM(refund_amount) for restocked items`  
`Write-off Value = SUM(refund_amount) for non-restocked items`

**Business Meaning:**  
Of all returned products, how much value was recovered (stock returned to shelf) vs written off.

---

### 29. Sales-to-Inventory Ratio

**Formula:**  
`Sales-to-Inventory Ratio = Net Revenue / Closing Inventory Value`

**Business Meaning:**  
How efficiently the business converts its inventory investment into sales. Higher ratio indicates better efficiency.
