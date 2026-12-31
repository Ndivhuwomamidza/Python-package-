"""
Subscription tier validation tests for pycloud-core.
"""

import pytest
import pycloud-core
from pycloud-core import Client, SubscriptionTier, SubscriptionTierError

def test_community_tier_default():
    pycloud-core.set_license_key("")
    assert pycloud-core.get_active_tier() == SubscriptionTier.COMMUNITY
    client = Client()
    res = client.execute("ping")
    assert res["status"] == "success"

def test_pro_gating_raises_error():
    pycloud-core.set_license_key("")
    client = Client()
    with pytest.raises(SubscriptionTierError):
        client.batch_process(["task1", "task2"])

def test_pro_unlock_with_key():
    pycloud-core.set_license_key("PYCLOUD-PRO-8812-C9D4")
    assert pycloud-core.get_active_tier() == SubscriptionTier.PRO
    client = Client()
    res = client.batch_process(["task1", "task2"])
    assert len(res) == 2
