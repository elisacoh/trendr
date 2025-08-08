import os
import praw
import json
from datetime import datetime
from dotenv import load_dotenv
from datetime import datetime, UTC

# Import environment variables:
load_dotenv()

# Reddit initialization using PRAW:
reddit = praw.Reddit(
    client_id=os.getenv("REDDIT_CLIENT_ID"),
    client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
    username=os.getenv("REDDIT_USERNAME"),
    password=os.getenv("REDDIT_PASSWORD"),
    user_agent=os.getenv("REDDIT_USER_AGENT")
)

# function to fetch the reddit posts:
def fetch_reddit_posts(subbredit_name="Sneakers", limit=100):
    print(f"Fetching r/{subbredit_name} posts")
    subreddit = reddit.subreddit(subbredit_name)
    posts = []

    for post in subreddit.new(limit=limit):
        posts.append({
            "id": post.id,
            "title": post.title,
            "selftext": post.selftext,
            "author": str(post.author),
            "score": post.score,
            "upvote_ratio": post.upvote_ratio,
            "num_comments": post.num_comments,
            "created_utc": int(post.created_utc),
            "permalink": f"https:www.reddit.com{post.permalink}",
            "url": post.url,
            "subreddit": subbredit_name
        })

        # file name creation with date/hour
    today = datetime.now(UTC).strftime("%Y%m%d")
    outputh_path = f"data/raw/reddit_{subbredit_name}_{today}.json"

    os.makedirs(os.path.dirname(outputh_path), exist_ok=True)
    with open(outputh_path, "w", encoding="utf-8") as f:
        json.dump(posts,f,indent=2, ensure_ascii=False)

    print(f"Wrote {len(posts)} posts to {outputh_path}")


if __name__ == "__main__":
    fetch_reddit_posts()