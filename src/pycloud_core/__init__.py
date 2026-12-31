"""
pycloud-core - High-performance Python utilities with automated GitHub Actions PyPI releases.
Python package with Subscription Tier gating and PyPI release automation.
"""

from .licensing import (
    SubscriptionTier,
    SubscriptionTierError,
    get_active_tier,
    set_license_key,
    has_tier,
    require_tier,
)
from .core import Client

__version__ = "1.0.2"
__all__ = [
    "__version__",
    "Client",
    "SubscriptionTier",
    "SubscriptionTierError",
    "get_active_tier",
    "set_license_key",
    "has_tier",
    "require_tier",
]


def hello() -> str:
    """Returns greeting with current active subscription tier."""
    tier = get_active_tier()
    return f"Hello from pycloud-core v{__version__} [Active Tier: {tier.name.title()}]"
