"""
pycloud-core core client implementation with tier-aware capabilities.
"""

from typing import Any, Dict, List, Optional

from .licensing import (
    SubscriptionTier,
    get_active_tier,
    require_tier,
)


class Client:
    """Primary client with tier-gated operations."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key

    @property
    def tier(self) -> SubscriptionTier:
        return get_active_tier()

    def execute(self, message: str) -> Dict[str, Any]:
        """Standard execution available on all subscription tiers."""
        return {
            "status": "success",
            "tier": self.tier.name.lower(),
            "message": message,
        }

    @require_tier(SubscriptionTier.PRO)
    def batch_process(self, items: List[str]) -> List[Dict[str, Any]]:
        """High-throughput batch pipeline requiring Pro or Enterprise tier."""
        return [{"item": item, "processed": True, "tier": self.tier.name.lower()} for item in items]

    @require_tier(SubscriptionTier.ENTERPRISE)
    def export_audit_log(self, target_uri: str) -> Dict[str, Any]:
        """Compliance audit trail export requiring Enterprise tier."""
        return {
            "destination": target_uri,
            "tier": "enterprise",
            "verified": True,
        }
