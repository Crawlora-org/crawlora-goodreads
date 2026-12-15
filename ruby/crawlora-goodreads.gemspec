require_relative "lib/crawlora/goodreads/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-goodreads"
  spec.version = Crawlora::Goodreads::VERSION
  spec.summary = "Goodreads API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Goodreads API. Access book search, editions, reviews, authors, genres, and curated lists. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=goodreads-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-goodreads", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-goodreads/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
