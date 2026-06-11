# Business Entity Categorization Strategy (Onboarding)

When a new business entity signs up on our ERP, we need to assign them specific categories. This is crucial because the ERP will **automatically turn features ON or OFF** based on their business type (e.g., showing Batch tracking for Pharmacies, but hiding it for a Clothing store).

We will use a **4-Dimensional Categorization Model** during onboarding:

## 1. Tax Registration Type (The Compliance Layer)
*This determines what kind of IRD rules apply to them.*
- **PAN Registered:** (Free Tier users. Simple billing, no VAT extraction).
- **VAT Registered:** (Premium users. Strict 13% VAT extraction, Annexure 13 generation required).
- **EXIM Code Holder:** (Importers/Exporters. Requires Customs/Pragyapan Patra tracking).

## 2. Nature of Business (The Operational Layer)
*This changes the core UI of the ERP.*
- **Trading / Commerce:** Buying and selling goods without changing them.
- **Manufacturing:** Converting raw materials to finished goods (Activates Bill of Materials (BOM) and Production modules).
- **Services:** Selling intangible time or skills (Hides Inventory module, simplifies billing).

## 3. Position in Supply Chain (The Fraud-Control Layer)
*This helps us track the "Chain of Custody" for goods.*
- **Tier 1: Importer / National Distributor:** (Can set MRP, records landed cost).
- **Tier 2: Wholesaler / Dealer:** (B2B focused, deals in bulk quantities).
- **Tier 3: Retailer / POS:** (B2C focused, strict MRP enforcement, fast billing interface).

## 4. Industry Vertical (The Feature Toggle Layer)
*This activates specific industry plugins.*
1. **FMCG & Groceries:** (High volume, fast POS needed).
2. **Pharmaceuticals & Healthcare:** (Strictly activates Batch No. and Expiry Date tracking).
3. **Consumer Electronics & Mobiles:** (Activates IMEI / Serial Number tracking for warranty purposes).
4. **Hardware & Construction:** (Unit conversions e.g., Tons to KGs, pieces to boxes).
5. **Garments & Apparel:** (Activates Size and Color variant matrices).
6. **Hospitality (Hotels/Restaurants):** (Activates Table management, KOTs, and Service Charge calculations).
7. **IT & Professional Services:** (Simple invoice generation with project tracking).

---

## How it works in the DB (FastAPI / PostgreSQL)
When a user registers, we will store this in a `Tenants` or `Organizations` table using JSONB or Enum arrays:

```json
{
  "tenant_name": "Paswan Electronics",
  "tax_type": "VAT",
  "nature": "Trading",
  "supply_chain_tier": "Retailer",
  "industry": "Consumer Electronics"
}
```

**Result:** Because they are a VAT Retailer in Electronics, the ERP will automatically:
1. Enforce 13% VAT extraction.
2. Provide a fast POS interface.
3. Require Serial Number (IMEI) entry for high-ticket items.
4. Block them from selling above the MRP set by the Tier 1 importer.
