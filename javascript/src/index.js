import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class GoodreadsClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-goodreads-js/0.1.0" });
    this["author"] = (...args) => this.request("goodreads-author", ...args);
    this["authorBooks"] = (...args) => this.request("goodreads-author-books", ...args);
    this["authorQuotes"] = (...args) => this.request("goodreads-author-quotes", ...args);
    this["book"] = (...args) => this.request("goodreads-book", ...args);
    this["bookEditions"] = (...args) => this.request("goodreads-book-editions", ...args);
    this["bookReviews"] = (...args) => this.request("goodreads-book-reviews", ...args);
    this["genre"] = (...args) => this.request("goodreads-genre", ...args);
    this["list"] = (...args) => this.request("goodreads-list", ...args);
    this["lists"] = (...args) => this.request("goodreads-lists", ...args);
    this["search"] = (...args) => this.request("goodreads-search", ...args);
  }
}

export { GoodreadsClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default GoodreadsClient;
