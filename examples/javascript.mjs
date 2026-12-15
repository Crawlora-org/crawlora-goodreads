import { GoodreadsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new GoodreadsClient({ apiKey });

  const search = await client.search({ q: "Pride and Prejudice", limit: 3 });
  console.log("search", search);
  const book = await client.book({ id: "1885" });
  console.log("book", book);
