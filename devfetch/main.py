import sys
from api_fetcher import fetch_github_user, fetch_exchange_rates
from exception import FetchError, NotFoundError, StorageError

def run():
# --- GitHub ---
    username = "torvalds"
    print(f"\nFetching the github status for {username!r} ...")
    
    try:
        gh = fetch_github_user(username)
        print(f"    Name: {gh['name']}")
        print(f"    Repos: {gh['public_repos']}")
        print(f"    Followers: {gh['followers']}")
    except FetchError as e:
        print(f"    [FetchError] {e.reason}")

# --- Exchange rates ---

    print("\nFetching exchange rates (USD base)...")
    try: 
        fx = fetch_exchange_rates('USD')
        print(f"  Updated: {fx['last_updated']}")
        for currency, rate in fx["rates"].items():
            print(f"  1 USD = {rate:.2f} {currency}")

    except FetchError as e:
        print(f"  [fetch error] {e.reason}")

    except StorageError as e:
        print(f"  [storage error] {e.reason}")


if __name__ == "__main__":
    run()


# NotFoundError first
# Caught before FetchError since it's a subclass — most specific first. If you reversed the order, FetchError would swallow all NotFoundErrors.
# clean output
# Errors print a friendly message instead of a full traceback. Users see what went wrong, not where in the code it went wrong.







✅ Implement a program to print "Thread1" and "Thread2" from two parallel threads in sequential order.
✅ Synchronized block vs synchronized method vs Locks
✅ How do you propagate an exception from a worker thread back to the main thread.
✅ Difference between CachedThreadPool and FixedThreadPool, and what are the tunable parameters for an Executor.
✅ Why would you prefer a SingleThreadExecutor over a manually created Thread.
✅ Kafka consumer semantics. At least once, at most once, exactly once. What guarantees does each give you, what do you trade off, and how does Kafka track consumer offsets.