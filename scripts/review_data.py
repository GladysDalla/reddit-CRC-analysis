"""
Quick review of collected Reddit data
Shows statistics and sample posts
"""

import json
import pandas as pd
from collections import Counter

# Load the most recent data file
import glob
import os

# Find most recent JSON file
data_files = glob.glob('data/raw/reddit_data_*.json')
latest_file = max(data_files, key=os.path.getctime)

print(f"📂 Loading: {latest_file}\n")

# Load data
with open(latest_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=" * 60)
print("DATA OVERVIEW")
print("=" * 60)

# Basic stats
print(f"Total items: {len(data)}")
print(f"Posts: {sum(1 for item in data if item['type'] == 'post')}")
print(f"Comments: {sum(1 for item in data if item['type'] == 'comment')}")

# Subreddit breakdown
subreddits = Counter(item['subreddit'] for item in data)
print(f"\nBy subreddit:")
for sub, count in subreddits.items():
    print(f"  r/{sub}: {count}")

# Search term breakdown (top 10)
search_terms = Counter(item['search_term'] for item in data)
print(f"\nTop search terms:")
for term, count in search_terms.most_common(10):
    print(f"  '{term}': {count}")

# Date range
dates = [item['created_utc'][:10] for item in data]
print(f"\nDate range: {min(dates)} to {max(dates)}")

# Sample posts
print("\n" + "=" * 60)
print("SAMPLE POSTS (Top 5 by score)")
print("=" * 60)

# Sort by score and show top 5
sorted_data = sorted(data, key=lambda x: x['score'], reverse=True)

for i, item in enumerate(sorted_data[:5], 1):
    print(f"\n{i}. [{item['type'].upper()}] r/{item['subreddit']}")
    print(f"   Title: {item['title']}")
    print(f"   Score: {item['score']} | Comments: {item['num_comments']}")
    text_preview = item['text'][:150] + "..." if len(item['text']) > 150 else item['text']
    print(f"   Text: {text_preview}")
    print(f"   Search term: '{item['search_term']}'")

print("\n" + "=" * 60)
print("Review complete! Check data/raw/ for full CSV")
print("=" * 60)