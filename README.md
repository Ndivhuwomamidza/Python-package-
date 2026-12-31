# pycloud-core

High-performance Python utilities with automated GitHub Actions PyPI releases.

[![PyPI version](https://img.shields.io/pypi/v/pycloud-core.svg)](https://pypi.org/project/pycloud-core/)
[![Subscription Tiers](https://img.shields.io/badge/Subscription-Community_%7C_Pro_%7C_Enterprise-indigo.svg)](https://pypi-actions-studio.ai/pricing)

---

## 💎 Subscription Tiers & Feature Matrix

pycloud-core is distributed on PyPI with an open-source core foundation and tiered feature entitlements:

| Feature / Capability | Community (Free) | Pro ($29/mo) | Enterprise (Custom) |
| :--- | :---: | :---: | :---: |
| **Core Utilities & Sync Client** | ✅ Included | ✅ Included | ✅ Included |
| **PEP 621 Standard Metadata** | ✅ Included | ✅ Included | ✅ Included |
| **Throughput / Rate Limit** | 60 req/min | 1,000 req/min | Unlimited |
| **Async Batch Execution** | ❌ (Upgrade to Pro) | ✅ Included | ✅ Included |
| **Encrypted Local Caching** | ❌ | ✅ Included | ✅ Included |
| **Audit Trail Telemetry Export** | ❌ | ❌ | ✅ Included |
| **Air-Gapped License Check** | ❌ | ❌ | ✅ Included |
| **Support Level** | Community (GitHub) | Priority Email | 24/7 Dedicated SLA |

👉 **Upgrade Subscription Tier or Generate License Key:** [https://pypi-actions-studio.ai/pricing](https://pypi-actions-studio.ai/pricing)

---

## 🚀 Installation

Install the open-source Community baseline from PyPI:
```bash
pip install pycloud-core
```

Install with subscription tier extras:
```bash
# Pro tier extras (cryptography & validation drivers)
pip install "pycloud-core[pro]"

# Enterprise tier extras (caching & audit connectors)
pip install "pycloud-core[enterprise]"
```

---

## 🔑 Activating Your Subscription Tier

```python
import pycloud_core

# Set license key (or export PYCLOUD_LICENSE_KEY="PRO-XXXX-XXXX")
pycloud_core.set_license_key("PYCLOUD-PRO-9481-B2C1")

# Verify active tier
print(pycloud_core.get_active_tier())  # SubscriptionTier.PRO
```

---

## ⚡ Quickstart

```python
import pycloud_core

client = pycloud_core.Client()

# 1. Standard execution (Community / Free)
res = client.execute("Hello world")
print(res)

# 2. Batch processing (Requires Pro or Enterprise)
batch = client.batch_process(["Task 1", "Task 2", "Task 3"])
print(batch)
```
