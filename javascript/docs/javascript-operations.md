# Crawlora Goodreads JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| goodreads | `goodreads.author` | `goodreads-author` | `GET /goodreads/author/{id}` | `id` (path string required) | `ApiKeyAuth` | `GoodreadsAuthorResponse` |  |
| goodreads | `goodreads.authorBooks` | `goodreads-author-books` | `GET /goodreads/author/{id}/books` | `id` (path string required)<br>`page` (query number) | `ApiKeyAuth` | `GoodreadsAuthorBooksResponse` |  |
| goodreads | `goodreads.authorQuotes` | `goodreads-author-quotes` | `GET /goodreads/author/{id}/quotes` | `id` (path string required)<br>`page` (query number) | `ApiKeyAuth` | `GoodreadsAuthorQuotesResponse` |  |
| goodreads | `goodreads.book` | `goodreads-book` | `GET /goodreads/book/{id}` | `id` (path string required) | `ApiKeyAuth` | `GoodreadsBookResponse` |  |
| goodreads | `goodreads.bookEditions` | `goodreads-book-editions` | `GET /goodreads/book/{id}/editions` | `id` (path string required)<br>`page` (query number) | `ApiKeyAuth` | `GoodreadsBookEditionsResponse` |  |
| goodreads | `goodreads.bookReviews` | `goodreads-book-reviews` | `GET /goodreads/book/{id}/reviews` | `id` (path string required)<br>`limit` (query number) | `ApiKeyAuth` | `GoodreadsBookReviewsResponse` |  |
| goodreads | `goodreads.genre` | `goodreads-genre` | `GET /goodreads/genre/{name}` | `name` (path string required) | `ApiKeyAuth` | `GoodreadsGenreResponse` |  |
| goodreads | `goodreads.list` | `goodreads-list` | `GET /goodreads/list/{id}` | `id` (path string required)<br>`page` (query number) | `ApiKeyAuth` | `GoodreadsListResponse` |  |
| goodreads | `goodreads.lists` | `goodreads-lists` | `GET /goodreads/lists` | none | `ApiKeyAuth` | `GoodreadsListsResponse` |  |
| goodreads | `goodreads.search` | `goodreads-search` | `GET /goodreads/search` | `q` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `GoodreadsSearchResponse` |  |
