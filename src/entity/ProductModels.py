from pydantic import BaseModel
from pydantic import Field

class Product(BaseModel):
    product_id: str = Field(..., description="Unique product identifier")
    name: str = Field(..., description="Product name")
    variant: str = Field(..., description="Product Variant")
    price_usd: float = Field(..., description="Price in USD")
    description: str = Field(..., description="One-line product description")

