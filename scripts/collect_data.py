"""
Reddit Data Collector for Clinical Research Coordinator Protocol Discussions
Collects posts and comments from r/ClinicalResearch and r/clinicaltrials
"""

import os
import json
import csv
from datetime import datetime
from dotenv import load_dotenv
import praw
from tqdm import tqdm

# Load environment variables
load_dotenv()

# Reddit API credentials
CLIENT_ID = os.getenv('REDDIT_CLIENT_ID')
CLIENT_SECRET = os.getenv('REDDIT_CLIENT_SECRET')
USER_AGENT = os.getenv('REDDIT_USER_AGENT')

# Configuration
SUBREDDITS = ['ClinicalResearch', 'clinicaltrials']
SEARCH_TERMS = [
    'protocol',
    'protocol complexity',
    'protocol interpretation',
    'protocol confusion',
    'protocol amendment',
    'unclear protocol',
    'protocol deviation',
    'protocol questions',
    'protocol clarification',
    'eligibility criteria',
    'inclusion exclusion',
    'coordinator protocol'
]

# Date range (focus on recent discussions)
TIME_FILTER = 'year'  # Options: 'all', 'year', 'month', 'week', 'day'
LIMIT_PER_SEARCH = 25  # Posts per search term per subreddit

# Output settings
OUTPUT_DIR = 'data/raw'
TIMESTAMP = datetime.now().strftime('%Y%m%d_%H%M%S')

class RedditCollector:
    """Collects Reddit posts and comments about clinical trial protocols"""
    
    def __init__(self):
        """Initialize Reddit API connection"""
        self.reddit = praw.Reddit(
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET,
            user_agent=USER_AGENT
        )
        self.collected_ids = set()  # Track to avoid duplicates
        self.posts_data = []
        
    def collect_posts(self, subreddit_name, search_term, limit=25):
        """
        Collect posts from a subreddit based on search term
        
        Args:
            subreddit_name: Name of subreddit
            search_term: Search query
            limit: Max posts to collect
        """
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            posts = subreddit.search(
                search_term,
                time_filter=TIME_FILTER,
                limit=limit,
                sort='relevance'
            )
            
            count = 0
            for post in posts:
                # Skip if already collected
                if post.id in self.collected_ids:
                    continue
                
                # Collect post data
                post_data = {
                    'id': post.id,
                    'subreddit': subreddit_name,
                    'title': post.title,
                    'text': post.selftext,
                    'author': str(post.author) if post.author else '[deleted]',
                    'created_utc': datetime.fromtimestamp(post.created_utc).isoformat(),
                    'score': post.score,
                    'num_comments': post.num_comments,
                    'url': post.url,
                    'search_term': search_term,
                    'type': 'post'
                }
                
                self.posts_data.append(post_data)
                self.collected_ids.add(post.id)
                count += 1
                
                # Also collect top comments
                post.comments.replace_more(limit=0)  # Don't fetch "more comments"
                for comment in post.comments.list()[:5]:  # Top 5 comments
                    if comment.id not in self.collected_ids:
                        comment_data = {
                            'id': comment.id,
                            'subreddit': subreddit_name,
                            'title': f"Comment on: {post.title[:50]}...",
                            'text': comment.body,
                            'author': str(comment.author) if comment.author else '[deleted]',
                            'created_utc': datetime.fromtimestamp(comment.created_utc).isoformat(),
                            'score': comment.score,
                            'num_comments': 0,
                            'url': f"https://reddit.com{comment.permalink}",
                            'search_term': search_term,
                            'type': 'comment',
                            'parent_post_id': post.id
                        }
                        self.posts_data.append(comment_data)
                        self.collected_ids.add(comment.id)
            
            return count
            
        except Exception as e:
            print(f"   ❌ Error with r/{subreddit_name} + '{search_term}': {e}")
            return 0
    
    def collect_all(self):
        """Run the full data collection process"""
        print("=" * 60)
        print("REDDIT DATA COLLECTION - CLINICAL COORDINATOR PROTOCOLS")
        print("=" * 60)
        print(f"Subreddits: {', '.join(SUBREDDITS)}")
        print(f"Search terms: {len(SEARCH_TERMS)}")
        print(f"Time filter: {TIME_FILTER}")
        print(f"Limit per search: {LIMIT_PER_SEARCH}")
        print("=" * 60)
        
        total_searches = len(SUBREDDITS) * len(SEARCH_TERMS)
        
        with tqdm(total=total_searches, desc="Collecting data") as pbar:
            for subreddit in SUBREDDITS:
                for term in SEARCH_TERMS:
                    pbar.set_description(f"r/{subreddit}: '{term}'")
                    count = self.collect_posts(subreddit, term, LIMIT_PER_SEARCH)
                    pbar.update(1)
        
        print(f"\n✅ Collection complete!")
        print(f"   Total items collected: {len(self.posts_data)}")
        print(f"   Unique items: {len(self.collected_ids)}")
        
    def save_data(self):
        """Save collected data to files"""
        # Create output directory if needed
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        
        # Save as JSON (full data)
        json_file = f"{OUTPUT_DIR}/reddit_data_{TIMESTAMP}.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(self.posts_data, f, indent=2, ensure_ascii=False)
        print(f"\n💾 Saved JSON: {json_file}")
        
        # Save as CSV (for easier viewing in Excel)
        csv_file = f"{OUTPUT_DIR}/reddit_data_{TIMESTAMP}.csv"
        if self.posts_data:
            keys = self.posts_data[0].keys()
            with open(csv_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=keys)
                writer.writeheader()
                writer.writerows(self.posts_data)
            print(f"💾 Saved CSV: {csv_file}")
        
        # Save summary statistics
        self._save_summary()
        
    def _save_summary(self):
        """Save collection summary"""
        summary = {
            'collection_date': datetime.now().isoformat(),
            'total_items': len(self.posts_data),
            'unique_items': len(self.collected_ids),
            'subreddits': SUBREDDITS,
            'search_terms': SEARCH_TERMS,
            'time_filter': TIME_FILTER,
            'posts_count': sum(1 for item in self.posts_data if item['type'] == 'post'),
            'comments_count': sum(1 for item in self.posts_data if item['type'] == 'comment'),
        }
        
        summary_file = f"{OUTPUT_DIR}/collection_summary_{TIMESTAMP}.json"
        with open(summary_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2)
        
        print(f"📊 Collection Summary:")
        print(f"   Posts: {summary['posts_count']}")
        print(f"   Comments: {summary['comments_count']}")
        print(f"   Saved to: {summary_file}")

def main():
    """Main execution"""
    print("\n🚀 Starting Reddit data collection...\n")
    
    # Create collector and run
    collector = RedditCollector()
    collector.collect_all()
    collector.save_data()
    
    print("\n" + "=" * 60)
    print("✅ DATA COLLECTION COMPLETE!")
    print("=" * 60)
    print(f"\nNext steps:")
    print(f"1. Review data in: {OUTPUT_DIR}/")
    print(f"2. Check for relevance (some results may be off-topic)")
    print(f"3. Begin coding/analysis")
    print()

if __name__ == "__main__":
    main()