# Crawlora Goodreads Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| goodreads | `goodreads.author` | `goodreads-author` | `GET /goodreads/author/{id}` | `id` (path String required) | `ApiKeyAuth` | `GoodreadsAuthorResponse` |  |
| goodreads | `goodreads.author_books` | `goodreads-author-books` | `GET /goodreads/author/{id}/books` | `id` (path String required)<br>`page` (query i64) | `ApiKeyAuth` | `GoodreadsAuthorBooksResponse` |  |
| goodreads | `goodreads.author_quotes` | `goodreads-author-quotes` | `GET /goodreads/author/{id}/quotes` | `id` (path String required)<br>`page` (query i64) | `ApiKeyAuth` | `GoodreadsAuthorQuotesResponse` |  |
| goodreads | `goodreads.book` | `goodreads-book` | `GET /goodreads/book/{id}` | `id` (path String required) | `ApiKeyAuth` | `GoodreadsBookResponse` |  |
| goodreads | `goodreads.book_editions` | `goodreads-book-editions` | `GET /goodreads/book/{id}/editions` | `id` (path String required)<br>`page` (query i64) | `ApiKeyAuth` | `GoodreadsBookEditionsResponse` |  |
| goodreads | `goodreads.book_reviews` | `goodreads-book-reviews` | `GET /goodreads/book/{id}/reviews` | `id` (path String required)<br>`limit` (query i64) | `ApiKeyAuth` | `GoodreadsBookReviewsResponse` |  |
| goodreads | `goodreads.genre` | `goodreads-genre` | `GET /goodreads/genre/{name}` | `name` (path String required) | `ApiKeyAuth` | `GoodreadsGenreResponse` |  |
| goodreads | `goodreads.list` | `goodreads-list` | `GET /goodreads/list/{id}` | `id` (path String required)<br>`page` (query i64) | `ApiKeyAuth` | `GoodreadsListResponse` |  |
| goodreads | `goodreads.lists` | `goodreads-lists` | `GET /goodreads/lists` | none | `ApiKeyAuth` | `GoodreadsListsResponse` |  |
| goodreads | `goodreads.search` | `goodreads-search` | `GET /goodreads/search` | `q` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `GoodreadsSearchResponse` |  |
