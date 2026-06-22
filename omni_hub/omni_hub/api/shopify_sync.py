import frappe
import requests

@frappe.whitelist()
def sync_orders():
    """Fetch new orders from Shopify and create Sales Orders in ERPNext."""
    settings = frappe.get_single("Shopify Settings")
    if not settings.api_key or not settings.store_url:
        return

    headers = {
        "X-Shopify-Access-Token": settings.api_secret,
        "Content-Type": "application/json"
    }

    response = requests.get(
        f"{settings.store_url}/admin/api/2023-10/orders.json?status=any",
        headers=headers
    )
    
    if response.status_code == 200:
        orders = response.json().get("orders", [])
        for order in orders:
            _create_sales_order(order)

def _create_sales_order(shopify_order):
    if frappe.db.exists("Sales Order", {"shopify_order_id": shopify_order.get("id")}):
        return

    # Map Shopify Product Variants to ERPNext Items
    items = []
    for line in shopify_order.get("line_items", []):
        item_code = frappe.db.get_value("Item", {"shopify_variant_id": line.get("variant_id")})
        if item_code:
            items.append({
                "item_code": item_code,
                "qty": line.get("quantity"),
                "rate": line.get("price")
            })

    if not items:
        return

    so = frappe.new_doc("Sales Order")
    so.customer = "Shopify Customer" # Ideally mapped properly
    so.shopify_order_id = shopify_order.get("id")
    so.items = items
    so.insert(ignore_permissions=True)
    so.submit()

def update_inventory(doc, method):
    """Background worker to update Shopify inventory."""
    settings = frappe.get_single("Shopify Settings")
    if not doc.shopify_variant_id or not settings.api_secret or not settings.store_url:
        return
        
    headers = {
        "X-Shopify-Access-Token": settings.api_secret,
        "Content-Type": "application/json"
    }
    
    payload = {
        "inventory_item_id": doc.shopify_inventory_item_id,
        "location_id": settings.default_location_id,
        "available": doc.actual_qty
    }
    
    requests.post(
        f"{settings.store_url}/admin/api/2023-10/inventory_levels/set.json",
        headers=headers,
        json=payload
    )

def create_fulfillment(doc, method):
    """Trigger fulfillment request in Shopify when Sales Order is packed/delivered."""
    settings = frappe.get_single("Shopify Settings")
    if doc.status == "Packed" and doc.shopify_order_id and settings.api_secret:
        headers = {
            "X-Shopify-Access-Token": settings.api_secret,
            "Content-Type": "application/json"
        }
        
        # Get fulfillment orders for the shopify order
        fo_response = requests.get(
            f"{settings.store_url}/admin/api/2023-10/orders/{doc.shopify_order_id}/fulfillment_orders.json",
            headers=headers
        )
        
        if fo_response.status_code == 200:
            fulfillment_orders = fo_response.json().get("fulfillment_orders", [])
            for fo in fulfillment_orders:
                payload = {
                    "fulfillment": {
                        "message": "The package has been packed and is ready for shipment.",
                        "notify_customer": True,
                        "tracking_info": {
                            "number": doc.tracking_number,
                            "company": doc.shipping_provider
                        },
                        "line_items_by_fulfillment_order": [
                            {"fulfillment_order_id": fo.get("id")}
                        ]
                    }
                }
                
                requests.post(
                    f"{settings.store_url}/admin/api/2023-10/fulfillments.json",
                    headers=headers,
                    json=payload
                )
