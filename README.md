# The Omnichannel E-commerce & Marketing Hub

## The Real-World Problem
Scaling e-commerce businesses suffer from fragmented data. Inventory gets out of sync between the storefront and the warehouse, ad spend isn't tied directly to backend profitability, and fulfillment requires too much manual data entry.

## The Solution
A comprehensive Frappe/ERPNext application (`omni_hub`) that acts as the "central brain" for an e-commerce business. It bi-directionally syncs with Shopify, pulls in daily Meta Ads data to calculate true profit margins, and automates the order fulfillment pipeline.

## System Architecture

```mermaid
graph TD
    subgraph Frontend/Storefront
        S[Shopify Store]
    end

    subgraph Marketing
        M[Meta Ads Graph API]
    end

    subgraph Central Hub: Frappe/ERPNext
        ERP[Omni Hub Application]
        DB[(MariaDB)]
        Redis[(Redis Queue)]
        
        ERP -->|Reads/Writes| DB
        ERP -->|Background Jobs| Redis
    end

    subgraph Operations
        W[Warehouse / Fulfillment]
    end

    %% Data Flows
    S -- Webhooks: New Orders --> ERP
    ERP -- Update Inventory & Fulfillment --> S
    
    M -- Daily Spend & Insights --> ERP
    
    ERP -- Picking Lists & Packing Status --> W
    W -- Packed Status Updates --> ERP
    
    %% Users
    U[Customers] -- UTM Parameters --> S
```

## Core Workflows

1. **Bi-Directional Shopify Sync**: 
    - Fetches new orders via Webhooks and automatically generates `Sales Orders` in ERPNext.
    - Maps Shopify Product Variants to ERPNext `Item` DocTypes.
    - Background workers update Shopify inventory levels in real-time when stock is adjusted.
2. **Marketing Attribution & True ROI**: 
    - Integrates the Meta Ads API to pull daily spend, impressions, and clicks into a custom `Marketing Campaign` DocType.
    - Links Shopify order source data (UTM parameters) to the ERPNext `Sales Invoice`.
    - Calculates "True CPA" by subtracting Meta ad spend from actual net profit.
3. **Automated Fulfillment Pipeline**: 
    - Automatically triggers a fulfillment request in Shopify when a `Sales Order` status is changed to "Packed" in ERPNext.
    - Generates automated picking lists and sends branded tracking update emails.

## API Payload Structures

### Shopify Order Webhook payload snippet mapped to ERPNext

```json
{
  "id": 820982911946154508,
  "email": "jon@doe.ca",
  "created_at": "2023-10-10T16:00:00-04:00",
  "line_items": [
    {
      "variant_id": 4141241,
      "quantity": 1,
      "price": "199.99"
    }
  ],
  "shipping_address": {
    "first_name": "Jon",
    "last_name": "Doe",
    "address1": "123 Main St",
    "city": "Toronto"
  }
}
```

### Meta Ads Insights response mapped to ERPNext Marketing Campaign

```json
{
  "data": [
    {
      "campaign_id": "238421981290",
      "campaign_name": "Q4 Holiday Sale",
      "spend": "1450.50",
      "impressions": "150000",
      "clicks": "3400"
    }
  ]
}
```

## Technical Details

- **Frappe Hooks**: Used `doc_events` to bind functions to `Sales Order` and `Item` creation/update to trigger API logic.
- **Background Jobs**: Configured `scheduler_events` to pull Meta Ads spend data daily and sync non-webhook orders hourly.
- **Edge Cases Addressed**: 
  - *API Rate Limiting*: Integrated standard backoff strategies in background workers.
  - *Webhook Failures*: Included hourly reconciliation sync scripts to catch any dropped Shopify payloads.
