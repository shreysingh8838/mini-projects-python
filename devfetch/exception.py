# pylint: disable=non-parent-init-called
class DevFetchError(Exception):
    """Base exception for DevFetch errors."""

class FetchError(DevFetchError):
    """Raised when an API fetch fails."""
    def __init__(self, url: str, reason: str):
        super().__init__(f"Failed to fetch data from {url}: {reason}")
        self.url = url
        self.reason = reason

class StorageError(DevFetchError):
    """Raised when the storage layer fails"""
    def __init__(self, path: str, reason: str):
        super.__init__(self, path, reason)
        self.path = path
        self.reason = reason

class NotFoundError(FetchError):
    """Raised specifically on the NOT found HTTP 404"""


# DevFetchError
# One base exception for the whole app. Callers who want to catch everything can do except DevFetchError. Callers who want to be specific use FetchError or StorageError.
# self.url / self.reason
# Storing structured data on the exception means callers can inspect e.url or e.reason programmatically — not just parse a string message.
# NotFoundError
# Subclasses FetchError — so it's also catchable as FetchError or DevFetchError. No body needed; the subclass itself carries the semantic meaning