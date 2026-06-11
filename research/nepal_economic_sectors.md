# Nepal Economic Sectors & Import Dependency Analysis
**Objective:** To classify target industries for the Nepal Anti-Fraud ERP and define strategies to track inward/outward movement, control MRP, and push digitalization.

## 1. Economic Overview & Import Dependency
Nepal is a developing mixed economy heavily transitioning from agriculture to a service-based economy. It is characterized by:
- **Massive Trade Deficit:** Nepal relies heavily on imports for basic materials, fuel, and consumer goods.
- **Open Border Challenges:** The open border with India leads to significant under-invoicing, parallel imports, and smuggling (grey market).
- **Remittance Dependency:** High consumption is fueled by remittances, meaning retail and consumer goods (mostly imported) see massive cash flows.

### Major Import Categories (Our Primary Targets for MRP Control)
1. **Petroleum & Energy:** (Highly regulated, maybe not our immediate target).
2. **Vehicles, Machinery & Transport Equipment:** High-value items, strict tracking needed.
3. **Consumer Electronics & Mobile Phones:** Extremely high risk for under-invoicing and grey market sales.
4. **FMCG & Packaged Foods:** High volume, strict MRP control required.
5. **Pharmaceuticals & Chemicals:** Requires batch tracking, expiry, and strict MRP enforcement.
6. **Hardware & Construction Materials:** Iron, steel, cement. High volume of tax evasion in the retail chain.

---

## 2. Industry Classification for the ERP ecosystem

To effectively capture the market and enforce compliance, we will categorize our target customers into three tiers based on their supply chain position:

### Tier 1: Importers & Distributors (The Gatekeepers)
*This is where the import fraud happens (under-invoicing).*
- **Business Types:** National distributors, Sole authorized importers, Trading houses.
- **ERP Focus:** 
  - **Pragyapan Patra (Customs Declaration) Linking:** The system must record the exact import cost as declared at customs.
  - **Landed Cost Calculation:** Automatically add freight, customs duty, and insurance to calculate the true cost.
  - **MRP Declaration:** The importer must lock the MRP in the system before distributing to wholesalers.

### Tier 2: Wholesalers & Dealers (The Middlemen)
*This is where margin manipulation happens.*
- **Business Types:** Regional dealers, wholesale marts, stockists.
- **ERP Focus:**
  - **Strict Inward/Outward Tracking:** They cannot generate a sales invoice (outward) if the goods were not received in the system (inward) from a registered Tier 1 importer. This kills the grey market.
  - **B2B PAN/VAT Linking:** Enforce entering the buyer's PAN/VAT number for bulk sales.

### Tier 3: Retailers & Small Shops (The End Point)
*This is where MRP violations occur to the end consumer.*
- **Business Types:** Kirana stores, electronic shops, pharmacies, hardware stores.
- **ERP Focus:**
  - **MRP Enforcement:** The POS system will not allow a product to be sold above the MRP locked by Tier 1.
  - **Simplified Interface:** Must be incredibly easy to use (mobile app/basic web) to encourage PAN-registered units to digitize rather than using manual paper bills.

---

## 3. Anti-Fraud & MRP Control Strategy (How the ERP fixes the problem)

To solve the limitations of the current IRD Taxpayer portal, our system will implement the following compliance loops:

1. **The "Digital Chain of Custody":**
   - If an electronics retailer tries to sell a Samsung TV (Outward), the system checks their digital inventory.
   - If the TV is not in their inventory (meaning it was smuggled or bought off-the-books without a VAT invoice), the system blocks the sale.
   - To sell it legally, they must record the "Purchase" (Inward) from a legitimate wholesaler. This forces the entire supply chain to become legitimate.

2. **MRP Locking Mechanism:**
   - When an item is imported or manufactured, the MRP is set.
   - The ERP strictly calculates the 13% VAT mathematically from this MRP.
   - Retailers using the POS module cannot manually edit the selling price to exceed the MRP, protecting the end consumer.

3. **Automated Tax Clearance & Annexure 13:**
   - Because the system tracks exact inward (purchases) and outward (sales) with PAN numbers attached, the ERP can auto-generate the **Annexure 13** report exactly as the IRD portal requires.
   - We offer 1-click export. This saves businesses the massive headache of manual IRD data entry, which is our ultimate selling point to push them toward digitalization.
