import os

from crawlora_goodreads import GoodreadsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with GoodreadsClient(api_key=api_key) as client:
    search = client.search(q='Pride and Prejudice', limit=3)
    print('search', search)
    book = client.book(id='1885')
    print('book', book)
