# pylint: disable=broad-exception-caught
import requests
from requests.exceptions import (
    HTTPError, ConnectionError, Timeout, RequestException
)
from storage_utils import save_result
from exception import FetchError, NotFoundError


BASE_URL = "https://api.github.com"

def fetch_github_user(username: str) -> dict:
    url = f"{BASE_URL}/users/{username}"
    try: 
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad responses (4xx, 5xx)
    
    except Timeout:
        raise FetchError(url, "request timed out after 10s")

    except ConnectionError:
        raise FetchError(url, "no network connection")
    
    except HTTPError as e:
        status = e.response_status_code
        if status == 404:
            raise NotFoundError(url, f"user {username!r} not found")
        raise FetchError(url, f"HTTP {status}")
    
    except RequestException as e:
        raise FetchError(url, str(e))
    
    raw = response.json()
    result = {
        "username": raw.get("login"),
        "name": raw.get("name", "N/A"),
        "public_repos": raw["public_repos"],
        "followers": raw["followers"],
        "following": raw["following"],
        "bio": raw.get("bio", ""),                    
    }
    save_result("github_user", result)

    return result

# timeout=10
# Always set a timeout. Without it, requests.get() can hang forever if the server is slow or unreachable. 10 seconds is a sensible default for a CLI tool.
# raise_for_status()
# Raises HTTPError automatically for 4xx and 5xx responses. Without this, a 404 or 500 would silently succeed and you'd be parsing an error payload as if it were real data.
# .get(key, default)
# API fields like name and bio can be null — which becomes None in Python. Using .get("name", "N/A") avoids a KeyError on missing fields.
# result dict
# Always map raw API responses to a clean dict with only the fields you need. Never store the full raw response — APIs return dozens of fields you don't care about.




FX_URL = "https://open.er-api.com/v6/latest"

def fetch_exchange_rates(base :str) -> dict:
    url = f"{FX_URL}/{base}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

    except Timeout:
        raise FetchError(url, "request timed out after 10s")

    except ConnectionError:
        raise FetchError(url, "no network connection")

    except HTTPError as e:
        raise FetchError(url, f"HTTP {e.response.status_code}")

    except RequestException as e:
        raise FetchError(url, str(e))

    raw = response.json()

    # pick only currencies we care about
    wanted = ["USD", "INR", "EUR", "GBP", "JPY", "AUD", "SGD"]
    rates = {k:v for k, v in raw["rates"].items() if k in wanted}

    result = {
        "base": raw["base_code"],
        "last_updated": raw["time_last_update_utc"],
        "rates": rates
    }
    save_result("currency_exchange_rates", result)
    return result

# base="USD"
# Default arg — callers can do fetch_exchange_rates() or fetch_exchange_rates("EUR"). Familiar pattern from Layer 1.
# dict comp filter
# The API returns 170+ currencies. Filter down to the ones you care about with a dict comprehension — keeps saved files small and readable.
# INR
# Indian Rupee is in the list — useful for you since you're targeting Western ad revenue but operating in India. You can extend wanted freely.

# EXCEPTION HANDLING

# catch order
# Most specific exceptions first — Timeout and ConnectionError before HTTPError, then the broad RequestException as a final catch-all. Same rule as Java.
# HTTPError
# raise_for_status() throws HTTPError for 4xx/5xx. You can inspect e.response.status_code to distinguish a 404 (user not found) from a 500 (GitHub's fault).
# re-raise as FetchError
# Wrapping requests exceptions into your own FetchError means the rest of the app never needs to import requests just to handle its errors. Clean abstraction boundary.

# FOR TRING THIS FILE MAIN FUNCTION

if __name__ == "__main__":
    username = "asadbfasfafasfa"  # Example GitHub username
    print(f"Fetching data for GitHub user: {username}")
    fetch_github_user(username)

    base = "USD"  # Example base currency
    print(f"\nFetching exchange rates with base currency: {base}")
    fetch_exchange_rates(base)