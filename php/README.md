# Crawlora Goodreads API client for PHP (`crawlora/goodreads`)

This PHP package calls Crawlora's hosted Goodreads API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering book search, editions, reviews, authors, genres, and curated lists. It does not call or scrape Goodreads directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-php-pricing)

## Install

```sh
composer require crawlora/goodreads
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Goodreads\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("goodreads-search", ['q' => 'Pride and Prejudice', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 10 API operations.

## Supported Goodreads API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-goodreads/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-goodreads). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-goodreads/blob/main/docs/usage.md).
