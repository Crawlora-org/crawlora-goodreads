import { GoodreadsClient } from "../src/index.js";

const client = new GoodreadsClient({ apiKey: "test-key" });
void client.author({"id": "sample"});
void client.request("goodreads-author", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("goodreads-author", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("goodreads-author", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.author({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("goodreads-author", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("goodreads-author", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.lists();
void client.request("goodreads-lists");
// @ts-expect-error The selected operation requires its documented params.
void client.author();
