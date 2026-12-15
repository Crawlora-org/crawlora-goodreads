# @crawlora-org/goodreads — Goodreads API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Goodreads API.
It exposes 10 API endpoints for book search, editions, reviews, authors, genres, and curated lists through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-javascript-homepage). It does not run a browser or scrape Goodreads locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Goodreads or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-javascript-pricing)

## Install

```sh
npm install @crawlora-org/goodreads
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { GoodreadsClient } from "@crawlora-org/goodreads";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new GoodreadsClient({ apiKey });
const result1 = await client.search({ q: "Pride and Prejudice", limit: 3 });
console.log(result1);
const result2 = await client.book({ id: "1885" });
console.log(result2);
```

The client also exports `Client` as an alias for `GoodreadsClient`. Operation
methods are available directly in camelCase and through the `goodreads`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-goodreads/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-goodreads/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Goodreads API endpoints

This package exposes each route below as a direct method and through the `goodreads` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-goodreads/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
