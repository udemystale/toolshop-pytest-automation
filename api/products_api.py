from requests import Response

from api.base_client import BaseClient


class ProductsApi(BaseClient):
    """API operations for the public ``/products`` resource."""

    def list_products(self, **params: str | int) -> Response:
        """Retrieve products, optionally passing API query parameters."""

        return self.request("GET", "/products", params=params)

    def get_product(self, product_id: str) -> Response:
        """Retrieve one product by its server-side identifier."""

        return self.request("GET", f"/products/{product_id}")

