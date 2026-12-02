from utils.logger import get_logger


logger = get_logger(__name__)


def test_list_products_returns_successful_response(products_api) -> None:
    """Verify the public products endpoint returns a non-empty data payload."""

    logger.info("[TEST START] Executing products API test")
    response = products_api.list_products()

    logger.info("[ASSERTION] Verifying products API response")
    assert response.ok
    payload = response.json()
    assert isinstance(payload, dict)
    assert "data" in payload
    assert payload["data"]
    logger.info("[TEST END] Products API test completed")

