"""
Test Reddit API connection
"""

import os
from dotenv import load_dotenv
import praw

# Load environment variables
load_dotenv()

# Get credentials from .env
CLIENT_ID = os.getenv('REDDIT_CLIENT_ID')
CLIENT_SECRET = os.getenv('REDDIT_CLIENT_SECRET')
USER_AGENT = os.getenv('REDDIT_USER_AGENT')

print("Testing Reddit API connection...")
print(f"Client ID: {CLIENT_ID[:10]}... (hidden)")
print(f"User Agent: {USER_AGENT}")

# Initialize Reddit instance
try:
    reddit = praw.Reddit(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        user_agent=USER_AGENT
    )
    
    # Test by getting info about r/ClinicalResearch
    subreddit = reddit.subreddit('ClinicalResearch')
    print(f"\n✅ Successfully connected!")
    print(f"Subreddit: r/{subreddit.display_name}")
    print(f"Subscribers: {subreddit.subscribers:,}")
    print(f"Description: {subreddit.public_description[:100]}...")
    
    # Test search
    print("\n🔍 Testing search...")
    search_results = subreddit.search("protocol", limit=3)
    print("Sample posts found:")
    for i, post in enumerate(search_results, 1):
        print(f"  {i}. {post.title[:60]}...")
    
    print("\n✅ API test successful! Ready to collect data.")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\nCheck your credentials in .env file!")