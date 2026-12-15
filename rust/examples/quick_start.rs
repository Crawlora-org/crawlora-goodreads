use crawlora_goodreads::{Client, GoodreadsSearchParams, ModelGoodreadsSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .goodreads
        .search(GoodreadsSearchParams {
            q: Some("Pride and Prejudice".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelGoodreadsSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
