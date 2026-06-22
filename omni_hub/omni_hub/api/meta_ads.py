import frappe
import requests

@frappe.whitelist()
def fetch_daily_spend():
    """Integrate Meta Ads API to pull daily spend, impressions, and clicks."""
    settings = frappe.get_single("Meta Ads Settings")
    if not settings.access_token or not settings.ad_account_id:
        return

    url = f"https://graph.facebook.com/v18.0/{settings.ad_account_id}/insights"
    params = {
        "access_token": settings.access_token,
        "date_preset": "yesterday",
        "fields": "spend,impressions,clicks,campaign_id,campaign_name"
    }

    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json().get("data", [])
        for ad_data in data:
            _record_marketing_campaign(ad_data)

def _record_marketing_campaign(ad_data):
    # Create or update Custom Marketing Campaign DocType in Frappe
    campaign_id = ad_data.get("campaign_id")
    if not frappe.db.exists("Marketing Campaign", {"campaign_id": campaign_id}):
        doc = frappe.new_doc("Marketing Campaign")
        doc.campaign_id = campaign_id
        doc.campaign_name = ad_data.get("campaign_name")
        doc.daily_spend = ad_data.get("spend")
        doc.impressions = ad_data.get("impressions")
        doc.clicks = ad_data.get("clicks")
        doc.insert(ignore_permissions=True)
    else:
        frappe.db.set_value("Marketing Campaign", {"campaign_id": campaign_id}, {
            "daily_spend": ad_data.get("spend"),
            "impressions": ad_data.get("impressions"),
            "clicks": ad_data.get("clicks")
        })
