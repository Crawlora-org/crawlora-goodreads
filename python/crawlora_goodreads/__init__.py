"""Typed Goodreads client for the Crawlora hosted API."""

from .platform import GoodreadsClient, AsyncGoodreadsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = GoodreadsClient
AsyncClient = AsyncGoodreadsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Goodreads'
PLATFORM = 'goodreads'
CONTRACT_REVISION = 'sha256:d486617bf26d432541ec92dcea69c25ae318f8edc96f37186e5becdf6a26f316'

__all__ = [
    "GoodreadsClient", "AsyncGoodreadsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
