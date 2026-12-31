"""
pycloud-core core client implementation with tier-aware capabilities.
"""

from typing import List, Dict, Any, Optional
from .licensing import (
    SubscriptionTier,
    SubscriptionTierError,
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
        """Standard execution available on ALL subscription tiers (Community, Pro, Enterprise)."""
        return {
            "status": "success",
            "tier": self.tier.name.lower(),
            "message": message,
        }

    @require_tier(SubscriptionTier.PRO)
    def batch_process(self, items: List[str]) -> List[Dict[str, Any]]:
        """High-throughput batch pipeline requiring Pro or Enterprise tier."""
        return [{"item": x, "processed": True, "tier": self.tier.name.lower()} for x in items]

    @require_tier(SubscriptionTier.ENTERPRISE)
    def export_audit_log(self, target_uri: str) -> Dict[str, Any]:
        """Compliance audit trail export requiring Enterprise tier."""
        return {
            "destination": target_uri,
            "tier": "enterprise",
            "verified": True,
        }
