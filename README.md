# Goodreads clients for Crawlora

Official Crawlora client packages for the hosted Goodreads API. Access 10 API endpoints covering book search, editions, reviews, authors, genres, and curated lists from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Goodreads locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Goodreads or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/goodreads`](javascript/README.md)
- Python: [`crawlora-goodreads`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-goodreads`](go.mod)
- Ruby: [`crawlora-goodreads`](ruby/README.md)
- Java: [`net.crawlora:crawlora-goodreads:0.1.0`](java/README.md)
- PHP: [`crawlora/goodreads`](php/README.md)
- Rust: [`crawlora-goodreads`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 10 selected public Goodreads API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/goodreads/author/{id}` | `goodreads-author` | Get a Goodreads author |
| `GET` | `/goodreads/author/{id}/books` | `goodreads-author-books` | List a Goodreads author's books |
| `GET` | `/goodreads/author/{id}/quotes` | `goodreads-author-quotes` | List a Goodreads author's attributed quotes |
| `GET` | `/goodreads/book/{id}` | `goodreads-book` | Get a Goodreads book |
| `GET` | `/goodreads/book/{id}/editions` | `goodreads-book-editions` | List a Goodreads book's editions |
| `GET` | `/goodreads/book/{id}/reviews` | `goodreads-book-reviews` | Get a Goodreads book's featured reviews |
| `GET` | `/goodreads/genre/{name}` | `goodreads-genre` | Get a Goodreads genre shelf |
| `GET` | `/goodreads/list/{id}` | `goodreads-list` | Get a Goodreads Listopia list |
| `GET` | `/goodreads/lists` | `goodreads-lists` | List curated Goodreads Listopia lists |
| `GET` | `/goodreads/search` | `goodreads-search` | Search Goodreads books |

## License

MIT. See [LICENSE](LICENSE).
