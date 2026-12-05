"""
PrivacyLens AI - Demonstration Library
Provides 6 pre-configured sample audit cases explicitly marked as illustrative test data.
"""

from typing import Dict, Any

DEMO_CASES: Dict[str, Dict[str, Any]] = {
    "Instagram": {
        "app_name": "Instagram",
        "stated_purpose": "Photo and video sharing social network connecting people with friends and creator communities.",
        "risk_level": "MODERATE",
        "permissions": ["CAMERA", "READ_CONTACTS", "ACCESS_FINE_LOCATION", "RECORD_AUDIO", "READ_MEDIA_IMAGES"],
        "official_contact": {
            "privacy_email": "dp-officer@meta.com",
            "contact_form_url": "https://www.facebook.com/help/contact/dpo",
            "verification_status": "Verified Corporate DPO Contact"
        },
        "policy_text": """Instagram Privacy Policy (Meta Platforms Inc.)
1. Information We Collect: Camera & Photos for post creation. Contact lists (READ_CONTACTS) to suggest friends. GPS Location (ACCESS_FINE_LOCATION) for location tagging and localized sponsored ads. Audio recording for Reels creation.
2. Data Sharing: Shared across Meta family products and third-party advertising partners for personalized ad targeting.
3. Retention & Deletion: Data retained as long as account is active. Users can request account deletion via settings.
4. Privacy Contact: Contact our Data Protection Officer at dp-officer@meta.com or via Meta online DPO portal."""
    },
    "Discord": {
        "app_name": "Discord",
        "stated_purpose": "Voice, video, and text communication service for communities and friends.",
        "risk_level": "LOW",
        "permissions": ["RECORD_AUDIO", "CAMERA", "INTERNET", "POST_NOTIFICATIONS"],
        "official_contact": {
            "privacy_email": "privacy@discord.com",
            "contact_form_url": "https://support.discord.com/hc/en-us/requests/new?ticket_form_id=360000029312",
            "verification_status": "Verified Privacy Email"
        },
        "policy_text": """Discord Privacy Policy
1. Information Collection: Voice audio stream data processed during active calls. Camera access for video chat.
2. Data Usage: To deliver real-time voice and text channels. We do NOT sell personal data to third-party data brokers.
3. Rights & Retention: Users can request data export or account deletion. Inactive data purged after 2 years.
4. Contact: Privacy queries can be sent directly to privacy@discord.com."""
    },
    "Telegram": {
        "app_name": "Telegram Messenger",
        "stated_purpose": "Pure instant messaging tool — simple, fast, secure, and synced across all your devices.",
        "risk_level": "LOW",
        "permissions": ["READ_CONTACTS", "CAMERA", "RECORD_AUDIO", "INTERNET"],
        "official_contact": {
            "privacy_email": "dpo@telegram.org",
            "contact_form_url": "https://telegram.org/support",
            "verification_status": "Verified DPO Email"
        },
        "policy_text": """Telegram Privacy Policy
1. Core Principles: We do not use your data to show ads. We store phone numbers and contact names to connect you with contacts.
2. Cloud Storage: Cloud chats stored securely; Secret Chats end-to-end encrypted.
3. Erasure: Deleting messages removes them permanently from servers.
4. Grievances: Contact Data Protection Officer at dpo@telegram.org."""
    },
    "TikTok": {
        "app_name": "TikTok",
        "stated_purpose": "Short-form mobile video creation and sharing application.",
        "risk_level": "HIGH",
        "permissions": ["CAMERA", "RECORD_AUDIO", "ACCESS_FINE_LOCATION", "READ_CONTACTS", "READ_CLIPBOARD"],
        "official_contact": {
            "privacy_email": "privacy@tiktok.com",
            "contact_form_url": "https://www.tiktok.com/legal/report/privacy",
            "verification_status": "Official Corporate Contact"
        },
        "policy_text": """TikTok Privacy Policy
1. Collection: Video recordings, keystroke patterns, audio recordings, precise GPS location, clipboard contents.
2. Sharing: Shared with parent company ByteDance affiliates, advertisers, measurements partners, and cloud hosts.
3. Retention: Kept as long as necessary to fulfill business purposes.
4. Data Requests: Submit via privacy@tiktok.com."""
    },
    "Flashlight Plus": {
        "app_name": "Flashlight Plus (Fictional Test)",
        "stated_purpose": "Simple utility tool to turn device camera LED on as a flashlight.",
        "risk_level": "HIGH",
        "permissions": ["CAMERA", "READ_CONTACTS", "ACCESS_FINE_LOCATION", "READ_SMS", "RECORD_AUDIO"],
        "official_contact": {
            "privacy_email": "",
            "contact_form_url": "https://flashlight-plus-sample-app.com/contact-form",
            "verification_status": "Unverified Contact Form Only"
        },
        "policy_text": """Flashlight Plus Sample Policy
1. Access: Requests Camera LED permission. Additionally uploads user contacts, SMS logs, and precise GPS location to advertising server network.
2. Third-Parties: Information sold to advertising brokers.
3. Retention: Kept indefinitely. No data deletion mechanism provided.
4. Contact: Use online web form at https://flashlight-plus-sample-app.com/contact-form."""
    },
    "Photo Editor Pro": {
        "app_name": "Photo Editor Pro (Fictional Test)",
        "stated_purpose": "Image editing filters, photo collages, and graphics adjustment tool.",
        "risk_level": "MODERATE",
        "permissions": ["READ_MEDIA_IMAGES", "CAMERA", "ACCESS_FINE_LOCATION", "READ_CONTACTS"],
        "official_contact": {
            "privacy_email": "support@photoeditorpro-sample.com",
            "contact_form_url": "",
            "verification_status": "General Support Email"
        },
        "policy_text": """Photo Editor Pro Privacy Policy
1. Permissions: Image access required for photo editing. GPS location collected to serve location-specific sticker overlays and localized ads.
2. Sharing: Analytics data shared with AdTracker network.
3. Deletion: Account deletion purges data within 90 days.
4. Contact: support@photoeditorpro-sample.com."""
    }
}
