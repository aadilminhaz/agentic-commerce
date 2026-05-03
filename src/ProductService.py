"""
Mock Product Service API.

Simulates an external product catalogue service.
Replace `fetch_products` with a real HTTP call when going to production.
"""

from enum import Enum
from src.entity.ProductModels import Product



# ---------------------------------------------------------------------------
# Domain models
# ---------------------------------------------------------------------------


"""
class ProductVariant(str, Enum):
    STANDARD = "Standard"
    DISC_EDITION = "Disc Edition"
    DIGITAL_EDITION = "Digital Edition"
    PRO = "Pro"
    PLUS = "Plus"
    BASE = "Base"
    """




# ---------------------------------------------------------------------------
# Seed data
# ---------------------------------------------------------------------------

_MOCK_PRODUCTS: list[dict] = [
    {
        "product_id": "PRD-PS5-001",
        "name": "PlayStation 5",
        "variant": "DISC_EDITION",
        "price_usd": 499.99,
        "description": "Sony's flagship console with a 4K Blu-ray disc drive and ultra-high-speed SSD.",
    },
    {
        "product_id": "PRD-PS5-002",
        "name": "PlayStation 5",
        "variant": "DIGITAL_EDITION",
        "price_usd": 399.99,
        "description": "Disc-less PS5 for an all-digital gaming library at a lower price point.",
    },
    {
        "product_id": "PRD-IP17-001",
        "name": "iPhone 17",
        "variant": "256 GB",
        "price_usd": 799.99,
        "description": "Apple's standard iPhone 17 with a 6.1-inch display and A19 chip.",
    },
    {
        "product_id": "PRD-IP17-002",
        "name": "iPhone 17",
        "variant": "512 GB",
        "price_usd": 899.99,
        "description": "Larger 6.7-inch screen and extended battery life on the iPhone 17 Plus.",
    },
    {
        "product_id": "PRD-IP17-003",
        "name": "iPhone 17 Pro",
        "variant": "512 GB Orange",
        "price_usd": 999.99,
        "description": "Pro-grade titanium iPhone 17 with advanced camera system and ProMotion display.",
    },
]


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def fetch_products() -> list[Product]:
    """
    Retrieve the full product catalogue.

    Returns:
        A list of :class:`Product` instances.
    """
    return [Product(**p) for p in _MOCK_PRODUCTS]