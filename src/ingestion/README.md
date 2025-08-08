# Ingestion – Data Collection Modules

This folder contains data ingestion logic for each platform.

## Files
- `reddit.py`: Fetches data from Reddit (via PRAW or Pushshift).
- `twitter.py`: Collects tweets using snscrape or Twitter API.
- `google_trends.py`: Extracts trend interest over time via pytrends.

## Goal
To collect raw, timestamped, and structured data for downstream processing.

## Design
Each module exposes a `fetch()` function that returns a list of posts or documents as dictionaries.

## Next Sources (Planned)
- TikTok
- Discord
- YouTube

