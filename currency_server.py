import json
import os

import httpx
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

BASE_URL = "https://v6.exchangerate-api.com/v6"
TIMEOUT = 10.0

load_dotenv()


def get_api_key() -> str:
    """Get API key from environment variable"""
    api_key = os.getenv("EXCHANGERATE_API_KEY")
    if not api_key:
        raise ValueError(
            "ExchangeRate-API key is required. Set EXCHANGERATE_API_KEY environment variable."
        )
    return api_key


mcp = FastMCP("currency-server")


@mcp.tool()
def get_exchange_rates(base_currency: str = "USD") -> str:
    """Get current exchange rates for a base currency (default: USD)"""
    try:
        api_key = get_api_key()
        url = f"{BASE_URL}/{api_key}/latest/{base_currency.upper()}"
        with httpx.Client(timeout=TIMEOUT) as client:
            response = client.get(url)
            response.raise_for_status()
            result = response.json()
            return json.dumps(result, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e), "base": base_currency}, indent=2)


@mcp.tool()
def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """Convert amount from one currency to another (e.g., 100 USD to EUR)"""
    try:
        api_key = get_api_key()
        from_currency = from_currency.upper()
        to_currency = to_currency.upper()

        url = f"{BASE_URL}/{api_key}/pair/{from_currency}/{to_currency}/{amount}"

        with httpx.Client(timeout=TIMEOUT) as client:
            response = client.get(url)
            response.raise_for_status()
            data = response.json()

            if data.get("result") != "success":
                return json.dumps(
                    {"error": data.get("error-type", "Unknown error")}, indent=2
                )

            result = {
                "amount": amount,
                "from_currency": from_currency,
                "to_currency": to_currency,
                "exchange_rate": data.get("conversion_rate"),
                "converted_amount": data.get("conversion_result"),
                "timestamp": data.get("time_last_update_unix"),
            }
            return json.dumps(result, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)}, indent=2)


@mcp.tool()
def get_supported_currencies() -> str:
    """Get list of all supported currencies with their full names"""
    try:
        api_key = get_api_key()
        url = f"{BASE_URL}/{api_key}/codes"

        with httpx.Client(timeout=TIMEOUT) as client:
            response = client.get(url)
            response.raise_for_status()
            data = response.json()

            if data.get("result") != "success":
                return json.dumps(
                    {"error": data.get("error-type", "Unknown error")}, indent=2
                )

            currencies = [code[0] for code in data.get("supported_codes", [])]
            currency_names = {
                code[0]: code[1] for code in data.get("supported_codes", [])
            }

            result = {
                "supported_currencies": currencies,
                "currency_names": currency_names,
                "count": len(currencies),
            }
            return json.dumps(result, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)}, indent=2)


if __name__ == "__main__":
    mcp.run(transport="stdio")
