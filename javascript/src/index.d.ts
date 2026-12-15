import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class GoodreadsClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  author(params: OperationParamsMap["goodreads-author"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  authorBooks(params: OperationParamsMap["goodreads-author-books"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  authorQuotes(params: OperationParamsMap["goodreads-author-quotes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  book(params: OperationParamsMap["goodreads-book"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  bookEditions(params: OperationParamsMap["goodreads-book-editions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  bookReviews(params: OperationParamsMap["goodreads-book-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  genre(params: OperationParamsMap["goodreads-genre"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  list(params: OperationParamsMap["goodreads-list"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  lists(params?: OperationParamsMap["goodreads-lists"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["goodreads-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  author(params: OperationParamsMap["goodreads-author"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  authorBooks(params: OperationParamsMap["goodreads-author-books"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  authorQuotes(params: OperationParamsMap["goodreads-author-quotes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  book(params: OperationParamsMap["goodreads-book"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  bookEditions(params: OperationParamsMap["goodreads-book-editions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  bookReviews(params: OperationParamsMap["goodreads-book-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  genre(params: OperationParamsMap["goodreads-genre"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  list(params: OperationParamsMap["goodreads-list"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  lists(params?: OperationParamsMap["goodreads-lists"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["goodreads-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  author(...args: OperationRequestArgs<"goodreads-author">): Promise<OperationResponseMap["goodreads-author"]>;
  authorBooks(...args: OperationRequestArgs<"goodreads-author-books">): Promise<OperationResponseMap["goodreads-author-books"]>;
  authorQuotes(...args: OperationRequestArgs<"goodreads-author-quotes">): Promise<OperationResponseMap["goodreads-author-quotes"]>;
  book(...args: OperationRequestArgs<"goodreads-book">): Promise<OperationResponseMap["goodreads-book"]>;
  bookEditions(...args: OperationRequestArgs<"goodreads-book-editions">): Promise<OperationResponseMap["goodreads-book-editions"]>;
  bookReviews(...args: OperationRequestArgs<"goodreads-book-reviews">): Promise<OperationResponseMap["goodreads-book-reviews"]>;
  genre(...args: OperationRequestArgs<"goodreads-genre">): Promise<OperationResponseMap["goodreads-genre"]>;
  list(...args: OperationRequestArgs<"goodreads-list">): Promise<OperationResponseMap["goodreads-list"]>;
  lists(...args: OperationRequestArgs<"goodreads-lists">): Promise<OperationResponseMap["goodreads-lists"]>;
  search(...args: OperationRequestArgs<"goodreads-search">): Promise<OperationResponseMap["goodreads-search"]>;
}
export { GoodreadsClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default GoodreadsClient;
