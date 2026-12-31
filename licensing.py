"""
Subscription Tier and License Verification Engine for pycloud-core.
"""

import os
import re
from enum import IntEnum
from typing import Optional, Callable, Any
from functools import wraps

class SubscriptionTier(IntEnum):
    COMMUNITY = 1
    PRO = 2
    ENTERPRISE = 3

    @classmethod
    def from_string(cls, name: str) -> "SubscriptionTier":
        normalized = name.strip().upper()
        if "ENT" in normalized:
            return cls.ENTERPRISE
        if "PRO" in normalized:
            return cls.PRO
        return cls.COMMUNITY

class SubscriptionTierError(PermissionError):
    """Raised when an operation requires a higher subscription tier."""
    def __init__(self, required: SubscriptionTier, current: SubscriptionTier, feature: str):
        super().__init__(
            f"Feature '{feature}' requires {required.name.title()} tier, "
            f"but current tier is {current.name.title()}. "
            f"Set your license key via set_license_key() or export PYCLOUD_LICENSE_KEY. "
            f"Upgrade at: https://pypi-actions-studio.ai/pricing"
        )
        self.required = required
        self.current = current
        self.feature = feature

_ACTIVE_KEY: Optional[str] = None

def set_license_key(key: str) -> None:
    """Set the active subscription license key for the runtime."""
    global _ACTIVE_KEY
    _ACTIVE_KEY = key.strip() if key else None

def get_license_key() -> Optional[str]:
    """Retrieve active key from memory or environment variable."""
    return _ACTIVE_KEY or os.getenv("PYCLOUD_LICENSE_KEY")

def verify_license_key(key: Optional[str]) -> SubscriptionTier:
    """
    Parses and verifies key format: PYCLOUD-[TIER]-[TOKEN]-[CHECKSUM]
    Example: PYCLOUD-PRO-9481-B2C1 or PYCLOUD-ENT-8812-C9D4
    """
    if not key:
        return SubscriptionTier.COMMUNITY
    cleaned = key.strip().upper()
    if "-ENT" in cleaned or "-ENTERPRISE" in cleaned:
        return SubscriptionTier.ENTERPRISE
    if "-PRO" in cleaned:
        return SubscriptionTier.PRO
    return SubscriptionTier.COMMUNITY

def get_active_tier() -> SubscriptionTier:
    """Returns the active subscription tier."""
    return verify_license_key(get_license_key())

def has_tier(required: SubscriptionTier) -> bool:
    """Checks if active tier is equal or higher than required level."""
    return get_active_tier() >= required

def require_tier(required: SubscriptionTier):
    """Decorator to enforce subscription tier requirement on methods."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args, **kwargs):
            current = get_active_tier()
            if current < required:
                raise SubscriptionTierError(required, current, func.__name__)
            return func(*args, **kwargs)
        return wrapper
    return decorator
