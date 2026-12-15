"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class GoodreadsClient(CrawloraClient):
    """Synchronous Goodreads API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-goodreads-python/0.1.0')
        super().__init__(*args, **kwargs)

    def author(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('goodreads-author', params, response_type=response_type, timeout=timeout, headers=headers)

    def author_books(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('goodreads-author-books', params, response_type=response_type, timeout=timeout, headers=headers)

    def author_quotes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('goodreads-author-quotes', params, response_type=response_type, timeout=timeout, headers=headers)

    def book(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('goodreads-book', params, response_type=response_type, timeout=timeout, headers=headers)

    def book_editions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('goodreads-book-editions', params, response_type=response_type, timeout=timeout, headers=headers)

    def book_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('goodreads-book-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def genre(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('goodreads-genre', params, response_type=response_type, timeout=timeout, headers=headers)

    def list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('goodreads-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def lists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('goodreads-lists', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('goodreads-search', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncGoodreadsClient(AsyncCrawloraClient):
    """Asynchronous Goodreads API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-goodreads-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def author(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('goodreads-author', params, response_type=response_type, timeout=timeout, headers=headers)

    async def author_books(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('goodreads-author-books', params, response_type=response_type, timeout=timeout, headers=headers)

    async def author_quotes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('goodreads-author-quotes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def book(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('goodreads-book', params, response_type=response_type, timeout=timeout, headers=headers)

    async def book_editions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('goodreads-book-editions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def book_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('goodreads-book-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def genre(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('goodreads-genre', params, response_type=response_type, timeout=timeout, headers=headers)

    async def list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('goodreads-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('goodreads-lists', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('goodreads-search', params, response_type=response_type, timeout=timeout, headers=headers)
