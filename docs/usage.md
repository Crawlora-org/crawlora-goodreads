# Goodreads API endpoint reference and client usage

This reference lists all 10 public Goodreads API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/goodreads`, `crawlora-goodreads`, and `crawlora-goodreads` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Goodreads locally; Crawlora is independent from and not endorsed by Goodreads or its owners.

The package tracks the public API contract revision `sha256:d486617bf26d432541ec92dcea69c25ae318f8edc96f37186e5becdf6a26f316` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `goodreads`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `author` | `author` | `goodreads.author` | `GET /goodreads/author/{id}` | `id` (path, required) | Get a Goodreads author |
| `authorBooks` | `author_books` | `goodreads.author_books` | `GET /goodreads/author/{id}/books` | `id` (path, required), `page` (query, optional) | List a Goodreads author's books |
| `authorQuotes` | `author_quotes` | `goodreads.author_quotes` | `GET /goodreads/author/{id}/quotes` | `id` (path, required), `page` (query, optional) | List a Goodreads author's attributed quotes |
| `book` | `book` | `goodreads.book` | `GET /goodreads/book/{id}` | `id` (path, required) | Get a Goodreads book |
| `bookEditions` | `book_editions` | `goodreads.book_editions` | `GET /goodreads/book/{id}/editions` | `id` (path, required), `page` (query, optional) | List a Goodreads book's editions |
| `bookReviews` | `book_reviews` | `goodreads.book_reviews` | `GET /goodreads/book/{id}/reviews` | `id` (path, required), `limit` (query, optional) | Get a Goodreads book's featured reviews |
| `genre` | `genre` | `goodreads.genre` | `GET /goodreads/genre/{name}` | `name` (path, required) | Get a Goodreads genre shelf |
| `list` | `list` | `goodreads.list` | `GET /goodreads/list/{id}` | `id` (path, required), `page` (query, optional) | Get a Goodreads Listopia list |
| `lists` | `lists` | `goodreads.lists` | `GET /goodreads/lists` | — | List curated Goodreads Listopia lists |
| `search` | `search` | `goodreads.search` | `GET /goodreads/search` | `q` (query, required), `limit` (query, optional) | Search Goodreads books |

## Client forms

- JavaScript: import `GoodreadsClient` (also exported as `Client`) from `@crawlora-org/goodreads`; use `new GoodreadsClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `GoodreadsClient` (also exported as `Client`) from `crawlora_goodreads`; use `with GoodreadsClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncGoodreadsClient`, used with `async with` and `await`.
- Rust: add `crawlora-goodreads` with Cargo; import `Client` and the generated operation parameter struct, then call `client.goodreads.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-goodreads/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
