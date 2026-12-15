# Crawlora Goodreads API client for Ruby (`crawlora-goodreads`)

This Ruby gem calls Crawlora's hosted Goodreads API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering book search, editions, reviews, authors, genres, and curated lists; it does not call or scrape Goodreads directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-ruby-pricing)

## Install

```ruby
gem "crawlora-goodreads"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/goodreads"

client = Crawlora::Goodreads::Client.new
result = client.request("goodreads-search", JSON.parse("{\"q\": \"Pride and Prejudice\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Goodreads::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Goodreads API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-goodreads/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-goodreads) for account setup, the API operation reference, and release history.
