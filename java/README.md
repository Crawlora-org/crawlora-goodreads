# Crawlora Goodreads API client for Java

The official Java client for Crawlora's hosted Goodreads API. It exposes 10 endpoints covering book search, editions, reviews, authors, genres, and curated lists. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-goodreads</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-java-console) to get an API key.

```java
import net.crawlora.goodreads.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "Pride and Prejudice"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Goodreads API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-goodreads/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-goodreads)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-java-api-docs)
