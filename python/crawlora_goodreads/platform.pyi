from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelGoodreadsSearchResponseDoc = TypedDict('ModelGoodreadsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoodreadsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoodreadsSearchResponse = TypedDict('ModelGoodreadsSearchResponse', {
    'query': NotRequired[str],
    'results': NotRequired[list[ModelGoodreadsSearchResult]],
    'source_url': NotRequired[str],
}, total=False)

ModelGoodreadsSearchResult = TypedDict('ModelGoodreadsSearchResult', {
    'author': NotRequired[str],
    'author_id': NotRequired[str],
    'average_rating': NotRequired[float],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'pages': NotRequired[int],
    'ratings_count': NotRequired[int],
    'title': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelGoodreadsListsResponseDoc = TypedDict('ModelGoodreadsListsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoodreadsListsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoodreadsListsResponse = TypedDict('ModelGoodreadsListsResponse', {
    'lists': NotRequired[list[ModelGoodreadsListDirectoryItem]],
}, total=False)

ModelGoodreadsListDirectoryItem = TypedDict('ModelGoodreadsListDirectoryItem', {
    'category': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelGoodreadsListResponseDoc = TypedDict('ModelGoodreadsListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoodreadsListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoodreadsListResponse = TypedDict('ModelGoodreadsListResponse', {
    'books': NotRequired[list[ModelGoodreadsBookListItem]],
    'id': NotRequired[str],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelGoodreadsBookListItem = TypedDict('ModelGoodreadsBookListItem', {
    'author': NotRequired[str],
    'authors': NotRequired[list[ModelGoodreadsBookAuthor]],
    'average_rating': NotRequired[float],
    'editions_count': NotRequired[int],
    'editions_uri': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'published_year': NotRequired[int],
    'ratings_count': NotRequired[int],
    'title': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelGoodreadsBookAuthor = TypedDict('ModelGoodreadsBookAuthor', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'role': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelGoodreadsGenreResponseDoc = TypedDict('ModelGoodreadsGenreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoodreadsGenreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoodreadsGenreResponse = TypedDict('ModelGoodreadsGenreResponse', {
    'books': NotRequired[list[ModelGoodreadsGenreBookItem]],
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'source_url': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelGoodreadsGenreBookItem = TypedDict('ModelGoodreadsGenreBookItem', {
    'author': NotRequired[str],
    'author_id': NotRequired[str],
    'average_rating': NotRequired[float],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'publication_year': NotRequired[int],
    'ratings_count': NotRequired[int],
    'shelved_count': NotRequired[int],
    'title': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelGoodreadsReviewsResponseDoc = TypedDict('ModelGoodreadsReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoodreadsReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoodreadsReviewsResponse = TypedDict('ModelGoodreadsReviewsResponse', {
    'id': NotRequired[str],
    'reviews': NotRequired[list[ModelGoodreadsReview]],
    'source_url': NotRequired[str],
}, total=False)

ModelGoodreadsReview = TypedDict('ModelGoodreadsReview', {
    'comment_count': NotRequired[int],
    'contains_spoilers': NotRequired[bool],
    'date': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'like_count': NotRequired[int],
    'rating': NotRequired[int],
    'reviewer': NotRequired[str],
    'reviewer_url': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelGoodreadsEditionsResponseDoc = TypedDict('ModelGoodreadsEditionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoodreadsEditionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoodreadsEditionsResponse = TypedDict('ModelGoodreadsEditionsResponse', {
    'book_id': NotRequired[str],
    'editions': NotRequired[list[ModelGoodreadsEdition]],
    'extras': NotRequired[dict[str, Any]],
    'first_published': NotRequired[str],
    'has_next': NotRequired[bool],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'total_count': NotRequired[int],
    'work_author': NotRequired[str],
    'work_id': NotRequired[str],
}, total=False)

ModelGoodreadsEdition = TypedDict('ModelGoodreadsEdition', {
    'asin': NotRequired[str],
    'author_links': NotRequired[list[ModelGoodreadsAuthorLink]],
    'authors': NotRequired[list[str]],
    'average_rating': NotRequired[float],
    'book_id': NotRequired[str],
    'format': NotRequired[str],
    'image_url': NotRequired[str],
    'isbn': NotRequired[str],
    'isbn13': NotRequired[str],
    'language': NotRequired[str],
    'pages': NotRequired[int],
    'publication_date': NotRequired[str],
    'publisher': NotRequired[str],
    'ratings_count': NotRequired[int],
    'title': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelGoodreadsAuthorLink = TypedDict('ModelGoodreadsAuthorLink', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelGoodreadsBookResponseDoc = TypedDict('ModelGoodreadsBookResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoodreadsBookResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoodreadsBookResponse = TypedDict('ModelGoodreadsBookResponse', {
    'authors': NotRequired[list[ModelGoodreadsBookContributor]],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'format': NotRequired[str],
    'genres': NotRequired[list[str]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'isbn': NotRequired[str],
    'isbn13': NotRequired[str],
    'language': NotRequired[str],
    'pages': NotRequired[int],
    'publication_date': NotRequired[str],
    'publisher': NotRequired[str],
    'rating': NotRequired[ModelGoodreadsBookRating],
    'series': NotRequired[str],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelGoodreadsBookRating = TypedDict('ModelGoodreadsBookRating', {
    'average': NotRequired[float],
    'distribution': NotRequired[ModelGoodreadsBookRatingDistribution],
    'ratings_count': NotRequired[int],
    'reviews_count': NotRequired[int],
}, total=False)

ModelGoodreadsBookRatingDistribution = TypedDict('ModelGoodreadsBookRatingDistribution', {
    'five_star': NotRequired[int],
    'four_star': NotRequired[int],
    'one_star': NotRequired[int],
    'three_star': NotRequired[int],
    'two_star': NotRequired[int],
}, total=False)

ModelGoodreadsBookContributor = TypedDict('ModelGoodreadsBookContributor', {
    'name': NotRequired[str],
    'role': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelGoodreadsAuthorQuotesResponseDoc = TypedDict('ModelGoodreadsAuthorQuotesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoodreadsAuthorQuotesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoodreadsAuthorQuotesResponse = TypedDict('ModelGoodreadsAuthorQuotesResponse', {
    'author_id': NotRequired[str],
    'author_image_url': NotRequired[str],
    'author_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'has_next': NotRequired[bool],
    'page': NotRequired[int],
    'quotes': NotRequired[list[ModelGoodreadsQuote]],
    'source_url': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelGoodreadsQuote = TypedDict('ModelGoodreadsQuote', {
    'author': NotRequired[str],
    'book_id': NotRequired[str],
    'book_title': NotRequired[str],
    'id': NotRequired[str],
    'likes': NotRequired[int],
    'tags': NotRequired[list[str]],
    'text': NotRequired[str],
    'uri': NotRequired[str],
    'work_id': NotRequired[str],
}, total=False)

ModelGoodreadsAuthorBooksResponseDoc = TypedDict('ModelGoodreadsAuthorBooksResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoodreadsAuthorBooksResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoodreadsAuthorBooksResponse = TypedDict('ModelGoodreadsAuthorBooksResponse', {
    'author_id': NotRequired[str],
    'books': NotRequired[list[ModelGoodreadsBookListItem]],
    'extras': NotRequired[dict[str, Any]],
    'has_next': NotRequired[bool],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelGoodreadsAuthorResponseDoc = TypedDict('ModelGoodreadsAuthorResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGoodreadsAuthorResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGoodreadsAuthorResponse = TypedDict('ModelGoodreadsAuthorResponse', {
    'about': NotRequired[str],
    'average_rating': NotRequired[float],
    'birth_date': NotRequired[str],
    'birth_place': NotRequired[str],
    'death_date': NotRequired[str],
    'death_place': NotRequired[str],
    'distinct_works': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'followers_count': NotRequired[int],
    'genres': NotRequired[list[str]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'influences': NotRequired[list[ModelGoodreadsAuthorLink]],
    'member_since': NotRequired[str],
    'name': NotRequired[str],
    'photos_count': NotRequired[int],
    'ratings_count': NotRequired[int],
    'reviews_count': NotRequired[int],
    'source_url': NotRequired[str],
    'uri': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

GoodreadsAuthorResponse = ModelGoodreadsAuthorResponseDoc
GoodreadsAuthorParams = TypedDict('GoodreadsAuthorParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

GoodreadsAuthorBooksResponse = ModelGoodreadsAuthorBooksResponseDoc
GoodreadsAuthorBooksParams = TypedDict('GoodreadsAuthorBooksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsAuthorQuotesResponse = ModelGoodreadsAuthorQuotesResponseDoc
GoodreadsAuthorQuotesParams = TypedDict('GoodreadsAuthorQuotesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsBookResponse = ModelGoodreadsBookResponseDoc
GoodreadsBookParams = TypedDict('GoodreadsBookParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

GoodreadsBookEditionsResponse = ModelGoodreadsEditionsResponseDoc
GoodreadsBookEditionsParams = TypedDict('GoodreadsBookEditionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsBookReviewsResponse = ModelGoodreadsReviewsResponseDoc
GoodreadsBookReviewsParams = TypedDict('GoodreadsBookReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

GoodreadsGenreResponse = ModelGoodreadsGenreResponseDoc
GoodreadsGenreParams = TypedDict('GoodreadsGenreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'name': Required[str],
}, total=False)

GoodreadsListResponse = ModelGoodreadsListResponseDoc
GoodreadsListParams = TypedDict('GoodreadsListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsListsResponse = ModelGoodreadsListsResponseDoc
GoodreadsListsParams = TypedDict('GoodreadsListsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GoodreadsSearchResponse = ModelGoodreadsSearchResponseDoc
GoodreadsSearchParams = TypedDict('GoodreadsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

class GoodreadsGroup:
    @overload
    def author(self, **params: Unpack[GoodreadsAuthorStreamParams]) -> BinaryIO: ...
    @overload
    def author(self, **params: Unpack[GoodreadsAuthorTextResponseParams]) -> str: ...
    @overload
    def author(self, **params: Unpack[GoodreadsAuthorDefaultParams]) -> GoodreadsAuthorResponse: ...
    @overload
    def author_books(self, **params: Unpack[GoodreadsAuthorBooksStreamParams]) -> BinaryIO: ...
    @overload
    def author_books(self, **params: Unpack[GoodreadsAuthorBooksTextResponseParams]) -> str: ...
    @overload
    def author_books(self, **params: Unpack[GoodreadsAuthorBooksDefaultParams]) -> GoodreadsAuthorBooksResponse: ...
    @overload
    def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesStreamParams]) -> BinaryIO: ...
    @overload
    def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesTextResponseParams]) -> str: ...
    @overload
    def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesDefaultParams]) -> GoodreadsAuthorQuotesResponse: ...
    @overload
    def book(self, **params: Unpack[GoodreadsBookStreamParams]) -> BinaryIO: ...
    @overload
    def book(self, **params: Unpack[GoodreadsBookTextResponseParams]) -> str: ...
    @overload
    def book(self, **params: Unpack[GoodreadsBookDefaultParams]) -> GoodreadsBookResponse: ...
    @overload
    def book_editions(self, **params: Unpack[GoodreadsBookEditionsStreamParams]) -> BinaryIO: ...
    @overload
    def book_editions(self, **params: Unpack[GoodreadsBookEditionsTextResponseParams]) -> str: ...
    @overload
    def book_editions(self, **params: Unpack[GoodreadsBookEditionsDefaultParams]) -> GoodreadsBookEditionsResponse: ...
    @overload
    def book_reviews(self, **params: Unpack[GoodreadsBookReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def book_reviews(self, **params: Unpack[GoodreadsBookReviewsTextResponseParams]) -> str: ...
    @overload
    def book_reviews(self, **params: Unpack[GoodreadsBookReviewsDefaultParams]) -> GoodreadsBookReviewsResponse: ...
    @overload
    def genre(self, **params: Unpack[GoodreadsGenreStreamParams]) -> BinaryIO: ...
    @overload
    def genre(self, **params: Unpack[GoodreadsGenreTextResponseParams]) -> str: ...
    @overload
    def genre(self, **params: Unpack[GoodreadsGenreDefaultParams]) -> GoodreadsGenreResponse: ...
    @overload
    def list(self, **params: Unpack[GoodreadsListStreamParams]) -> BinaryIO: ...
    @overload
    def list(self, **params: Unpack[GoodreadsListTextResponseParams]) -> str: ...
    @overload
    def list(self, **params: Unpack[GoodreadsListDefaultParams]) -> GoodreadsListResponse: ...
    @overload
    def lists(self, **params: Unpack[GoodreadsListsStreamParams]) -> BinaryIO: ...
    @overload
    def lists(self, **params: Unpack[GoodreadsListsTextResponseParams]) -> str: ...
    @overload
    def lists(self, **params: Unpack[GoodreadsListsDefaultParams]) -> GoodreadsListsResponse: ...
    @overload
    def search(self, **params: Unpack[GoodreadsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[GoodreadsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[GoodreadsSearchDefaultParams]) -> GoodreadsSearchResponse: ...

OperationId = Literal[
    'goodreads-author',
    'goodreads-author-books',
    'goodreads-author-quotes',
    'goodreads-book',
    'goodreads-book-editions',
    'goodreads-book-reviews',
    'goodreads-genre',
    'goodreads-list',
    'goodreads-lists',
    'goodreads-search',
]

class CrawloraClient:
    goodreads: GoodreadsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goodreads-author'],
        params: GoodreadsAuthorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsAuthorResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goodreads-author-books'],
        params: GoodreadsAuthorBooksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsAuthorBooksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goodreads-author-quotes'],
        params: GoodreadsAuthorQuotesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsAuthorQuotesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goodreads-book'],
        params: GoodreadsBookParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsBookResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goodreads-book-editions'],
        params: GoodreadsBookEditionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsBookEditionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goodreads-book-reviews'],
        params: GoodreadsBookReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsBookReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goodreads-genre'],
        params: GoodreadsGenreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsGenreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goodreads-list'],
        params: GoodreadsListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goodreads-lists'],
        params: GoodreadsListsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsListsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['goodreads-search'],
        params: GoodreadsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['goodreads-author'],
        params: GoodreadsAuthorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsAuthorResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goodreads-author-books'],
        params: GoodreadsAuthorBooksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsAuthorBooksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goodreads-author-quotes'],
        params: GoodreadsAuthorQuotesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsAuthorQuotesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goodreads-book'],
        params: GoodreadsBookParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsBookResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goodreads-book-editions'],
        params: GoodreadsBookEditionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsBookEditionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goodreads-book-reviews'],
        params: GoodreadsBookReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsBookReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goodreads-genre'],
        params: GoodreadsGenreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsGenreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goodreads-list'],
        params: GoodreadsListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goodreads-lists'],
        params: GoodreadsListsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsListsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['goodreads-search'],
        params: GoodreadsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GoodreadsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class GoodreadsClient(CrawloraClient):
    def __enter__(self) -> GoodreadsClient: ...
    @overload
    def author(self, **params: Unpack[GoodreadsAuthorStreamParams]) -> BinaryIO: ...
    @overload
    def author(self, **params: Unpack[GoodreadsAuthorTextResponseParams]) -> str: ...
    @overload
    def author(self, **params: Unpack[GoodreadsAuthorDefaultParams]) -> GoodreadsAuthorResponse: ...
    @overload
    def author_books(self, **params: Unpack[GoodreadsAuthorBooksStreamParams]) -> BinaryIO: ...
    @overload
    def author_books(self, **params: Unpack[GoodreadsAuthorBooksTextResponseParams]) -> str: ...
    @overload
    def author_books(self, **params: Unpack[GoodreadsAuthorBooksDefaultParams]) -> GoodreadsAuthorBooksResponse: ...
    @overload
    def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesStreamParams]) -> BinaryIO: ...
    @overload
    def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesTextResponseParams]) -> str: ...
    @overload
    def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesDefaultParams]) -> GoodreadsAuthorQuotesResponse: ...
    @overload
    def book(self, **params: Unpack[GoodreadsBookStreamParams]) -> BinaryIO: ...
    @overload
    def book(self, **params: Unpack[GoodreadsBookTextResponseParams]) -> str: ...
    @overload
    def book(self, **params: Unpack[GoodreadsBookDefaultParams]) -> GoodreadsBookResponse: ...
    @overload
    def book_editions(self, **params: Unpack[GoodreadsBookEditionsStreamParams]) -> BinaryIO: ...
    @overload
    def book_editions(self, **params: Unpack[GoodreadsBookEditionsTextResponseParams]) -> str: ...
    @overload
    def book_editions(self, **params: Unpack[GoodreadsBookEditionsDefaultParams]) -> GoodreadsBookEditionsResponse: ...
    @overload
    def book_reviews(self, **params: Unpack[GoodreadsBookReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def book_reviews(self, **params: Unpack[GoodreadsBookReviewsTextResponseParams]) -> str: ...
    @overload
    def book_reviews(self, **params: Unpack[GoodreadsBookReviewsDefaultParams]) -> GoodreadsBookReviewsResponse: ...
    @overload
    def genre(self, **params: Unpack[GoodreadsGenreStreamParams]) -> BinaryIO: ...
    @overload
    def genre(self, **params: Unpack[GoodreadsGenreTextResponseParams]) -> str: ...
    @overload
    def genre(self, **params: Unpack[GoodreadsGenreDefaultParams]) -> GoodreadsGenreResponse: ...
    @overload
    def list(self, **params: Unpack[GoodreadsListStreamParams]) -> BinaryIO: ...
    @overload
    def list(self, **params: Unpack[GoodreadsListTextResponseParams]) -> str: ...
    @overload
    def list(self, **params: Unpack[GoodreadsListDefaultParams]) -> GoodreadsListResponse: ...
    @overload
    def lists(self, **params: Unpack[GoodreadsListsStreamParams]) -> BinaryIO: ...
    @overload
    def lists(self, **params: Unpack[GoodreadsListsTextResponseParams]) -> str: ...
    @overload
    def lists(self, **params: Unpack[GoodreadsListsDefaultParams]) -> GoodreadsListsResponse: ...
    @overload
    def search(self, **params: Unpack[GoodreadsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[GoodreadsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[GoodreadsSearchDefaultParams]) -> GoodreadsSearchResponse: ...

class AsyncGoodreadsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncGoodreadsClient: ...
    goodreads: _AsyncGoodreadsGroup
    @overload
    async def author(self, **params: Unpack[GoodreadsAuthorStreamParams]) -> BinaryIO: ...
    @overload
    async def author(self, **params: Unpack[GoodreadsAuthorTextResponseParams]) -> str: ...
    @overload
    async def author(self, **params: Unpack[GoodreadsAuthorDefaultParams]) -> GoodreadsAuthorResponse: ...
    @overload
    async def author_books(self, **params: Unpack[GoodreadsAuthorBooksStreamParams]) -> BinaryIO: ...
    @overload
    async def author_books(self, **params: Unpack[GoodreadsAuthorBooksTextResponseParams]) -> str: ...
    @overload
    async def author_books(self, **params: Unpack[GoodreadsAuthorBooksDefaultParams]) -> GoodreadsAuthorBooksResponse: ...
    @overload
    async def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesStreamParams]) -> BinaryIO: ...
    @overload
    async def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesTextResponseParams]) -> str: ...
    @overload
    async def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesDefaultParams]) -> GoodreadsAuthorQuotesResponse: ...
    @overload
    async def book(self, **params: Unpack[GoodreadsBookStreamParams]) -> BinaryIO: ...
    @overload
    async def book(self, **params: Unpack[GoodreadsBookTextResponseParams]) -> str: ...
    @overload
    async def book(self, **params: Unpack[GoodreadsBookDefaultParams]) -> GoodreadsBookResponse: ...
    @overload
    async def book_editions(self, **params: Unpack[GoodreadsBookEditionsStreamParams]) -> BinaryIO: ...
    @overload
    async def book_editions(self, **params: Unpack[GoodreadsBookEditionsTextResponseParams]) -> str: ...
    @overload
    async def book_editions(self, **params: Unpack[GoodreadsBookEditionsDefaultParams]) -> GoodreadsBookEditionsResponse: ...
    @overload
    async def book_reviews(self, **params: Unpack[GoodreadsBookReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def book_reviews(self, **params: Unpack[GoodreadsBookReviewsTextResponseParams]) -> str: ...
    @overload
    async def book_reviews(self, **params: Unpack[GoodreadsBookReviewsDefaultParams]) -> GoodreadsBookReviewsResponse: ...
    @overload
    async def genre(self, **params: Unpack[GoodreadsGenreStreamParams]) -> BinaryIO: ...
    @overload
    async def genre(self, **params: Unpack[GoodreadsGenreTextResponseParams]) -> str: ...
    @overload
    async def genre(self, **params: Unpack[GoodreadsGenreDefaultParams]) -> GoodreadsGenreResponse: ...
    @overload
    async def list(self, **params: Unpack[GoodreadsListStreamParams]) -> BinaryIO: ...
    @overload
    async def list(self, **params: Unpack[GoodreadsListTextResponseParams]) -> str: ...
    @overload
    async def list(self, **params: Unpack[GoodreadsListDefaultParams]) -> GoodreadsListResponse: ...
    @overload
    async def lists(self, **params: Unpack[GoodreadsListsStreamParams]) -> BinaryIO: ...
    @overload
    async def lists(self, **params: Unpack[GoodreadsListsTextResponseParams]) -> str: ...
    @overload
    async def lists(self, **params: Unpack[GoodreadsListsDefaultParams]) -> GoodreadsListsResponse: ...
    @overload
    async def search(self, **params: Unpack[GoodreadsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[GoodreadsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[GoodreadsSearchDefaultParams]) -> GoodreadsSearchResponse: ...

class _AsyncGoodreadsGroup:
    @overload
    async def author(self, **params: Unpack[GoodreadsAuthorStreamParams]) -> BinaryIO: ...
    @overload
    async def author(self, **params: Unpack[GoodreadsAuthorTextResponseParams]) -> str: ...
    @overload
    async def author(self, **params: Unpack[GoodreadsAuthorDefaultParams]) -> GoodreadsAuthorResponse: ...
    @overload
    async def author_books(self, **params: Unpack[GoodreadsAuthorBooksStreamParams]) -> BinaryIO: ...
    @overload
    async def author_books(self, **params: Unpack[GoodreadsAuthorBooksTextResponseParams]) -> str: ...
    @overload
    async def author_books(self, **params: Unpack[GoodreadsAuthorBooksDefaultParams]) -> GoodreadsAuthorBooksResponse: ...
    @overload
    async def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesStreamParams]) -> BinaryIO: ...
    @overload
    async def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesTextResponseParams]) -> str: ...
    @overload
    async def author_quotes(self, **params: Unpack[GoodreadsAuthorQuotesDefaultParams]) -> GoodreadsAuthorQuotesResponse: ...
    @overload
    async def book(self, **params: Unpack[GoodreadsBookStreamParams]) -> BinaryIO: ...
    @overload
    async def book(self, **params: Unpack[GoodreadsBookTextResponseParams]) -> str: ...
    @overload
    async def book(self, **params: Unpack[GoodreadsBookDefaultParams]) -> GoodreadsBookResponse: ...
    @overload
    async def book_editions(self, **params: Unpack[GoodreadsBookEditionsStreamParams]) -> BinaryIO: ...
    @overload
    async def book_editions(self, **params: Unpack[GoodreadsBookEditionsTextResponseParams]) -> str: ...
    @overload
    async def book_editions(self, **params: Unpack[GoodreadsBookEditionsDefaultParams]) -> GoodreadsBookEditionsResponse: ...
    @overload
    async def book_reviews(self, **params: Unpack[GoodreadsBookReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def book_reviews(self, **params: Unpack[GoodreadsBookReviewsTextResponseParams]) -> str: ...
    @overload
    async def book_reviews(self, **params: Unpack[GoodreadsBookReviewsDefaultParams]) -> GoodreadsBookReviewsResponse: ...
    @overload
    async def genre(self, **params: Unpack[GoodreadsGenreStreamParams]) -> BinaryIO: ...
    @overload
    async def genre(self, **params: Unpack[GoodreadsGenreTextResponseParams]) -> str: ...
    @overload
    async def genre(self, **params: Unpack[GoodreadsGenreDefaultParams]) -> GoodreadsGenreResponse: ...
    @overload
    async def list(self, **params: Unpack[GoodreadsListStreamParams]) -> BinaryIO: ...
    @overload
    async def list(self, **params: Unpack[GoodreadsListTextResponseParams]) -> str: ...
    @overload
    async def list(self, **params: Unpack[GoodreadsListDefaultParams]) -> GoodreadsListResponse: ...
    @overload
    async def lists(self, **params: Unpack[GoodreadsListsStreamParams]) -> BinaryIO: ...
    @overload
    async def lists(self, **params: Unpack[GoodreadsListsTextResponseParams]) -> str: ...
    @overload
    async def lists(self, **params: Unpack[GoodreadsListsDefaultParams]) -> GoodreadsListsResponse: ...
    @overload
    async def search(self, **params: Unpack[GoodreadsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[GoodreadsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[GoodreadsSearchDefaultParams]) -> GoodreadsSearchResponse: ...

GoodreadsAuthorDefaultParams = TypedDict('GoodreadsAuthorDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

GoodreadsAuthorTextResponseParams = TypedDict('GoodreadsAuthorTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

GoodreadsAuthorStreamParams = TypedDict('GoodreadsAuthorStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

GoodreadsAuthorBooksDefaultParams = TypedDict('GoodreadsAuthorBooksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsAuthorBooksTextResponseParams = TypedDict('GoodreadsAuthorBooksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsAuthorBooksStreamParams = TypedDict('GoodreadsAuthorBooksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsAuthorQuotesDefaultParams = TypedDict('GoodreadsAuthorQuotesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsAuthorQuotesTextResponseParams = TypedDict('GoodreadsAuthorQuotesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsAuthorQuotesStreamParams = TypedDict('GoodreadsAuthorQuotesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsBookDefaultParams = TypedDict('GoodreadsBookDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

GoodreadsBookTextResponseParams = TypedDict('GoodreadsBookTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

GoodreadsBookStreamParams = TypedDict('GoodreadsBookStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

GoodreadsBookEditionsDefaultParams = TypedDict('GoodreadsBookEditionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsBookEditionsTextResponseParams = TypedDict('GoodreadsBookEditionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsBookEditionsStreamParams = TypedDict('GoodreadsBookEditionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsBookReviewsDefaultParams = TypedDict('GoodreadsBookReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

GoodreadsBookReviewsTextResponseParams = TypedDict('GoodreadsBookReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

GoodreadsBookReviewsStreamParams = TypedDict('GoodreadsBookReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

GoodreadsGenreDefaultParams = TypedDict('GoodreadsGenreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'name': Required[str],
}, total=False)

GoodreadsGenreTextResponseParams = TypedDict('GoodreadsGenreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'name': Required[str],
}, total=False)

GoodreadsGenreStreamParams = TypedDict('GoodreadsGenreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'name': Required[str],
}, total=False)

GoodreadsListDefaultParams = TypedDict('GoodreadsListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsListTextResponseParams = TypedDict('GoodreadsListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsListStreamParams = TypedDict('GoodreadsListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

GoodreadsListsDefaultParams = TypedDict('GoodreadsListsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GoodreadsListsTextResponseParams = TypedDict('GoodreadsListsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GoodreadsListsStreamParams = TypedDict('GoodreadsListsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GoodreadsSearchDefaultParams = TypedDict('GoodreadsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

GoodreadsSearchTextResponseParams = TypedDict('GoodreadsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

GoodreadsSearchStreamParams = TypedDict('GoodreadsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)
