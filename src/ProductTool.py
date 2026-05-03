from langchain.tools import tool
from src.ProductService import fetch_products

@tool
def fetchProducts(searchedName: str) -> list:
    """Fetch the product based on
      the serchedName and return the list of products from fetch_products API"
    """

    allProducts = fetch_products()
    
    return allProducts

