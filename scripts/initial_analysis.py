"""
Initial thematic analysis - helps identify common themes
"""

import json
import pandas as pd
from collections import Counter
import re

# Load filtered data
with open('data/processed/relevant_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=" * 60)
print("INITIAL THEMATIC ANALYSIS")
print("=" * 60)
print(f"Analyzing {len(data)} relevant posts/comments\n")

# Combine all text
all_text = []
for item in data:
    text = item['title'] + ' ' + item['text']
    all_text.append(text.lower())

combined_text = ' '.join(all_text)

# Common words analysis (simple approach)
# Remove common stop words
stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
              'of', 'with', 'is', 'was', 'are', 'were', 'be', 'been', 'being',
              'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
              'should', 'may', 'might', 'can', 'this', 'that', 'these', 'those',
              'i', 'you', 'we', 'they', 'my', 'your', 'our', 'their', 'it', 'its'}

words = re.findall(r'\b\w+\b', combined_text)
word_freq = Counter(word for word in words if word not in stop_words and len(word) > 3)

print("Top 30 Most Common Words:")
print("-" * 60)
for word, count in word_freq.most_common(30):
    print(f"  {word:20s} : {count:4d}")

# Common phrases (bigrams)
print("\n" + "=" * 60)
print("Common Phrases (2-word combinations):")
print("-" * 60)

bigrams = []
for i in range(len(words) - 1):
    if words[i] not in stop_words and words[i+1] not in stop_words:
        bigram = f"{words[i]} {words[i+1]}"
        bigrams.append(bigram)

bigram_freq = Counter(bigrams)
for phrase, count in bigram_freq.most_common(20):
    print(f"  {phrase:30s} : {count:4d}")

# Key themes to look for (manual inspection needed)
print("\n" + "=" * 60)
print("POTENTIAL THEMES TO EXPLORE:")
print("-" * 60)

theme_keywords = {
    'Ambiguity/Unclear Language': ['unclear', 'confus', 'vague', 'ambiguous', 'interpret'],
    'Complexity': ['complex', 'complicated', 'difficult', 'overwhelm'],
    'Tools/Systems': ['system', 'software', 'tool', 'document', 'pdf'],
    'Communication': ['sponsor', 'clarif', 'ask', 'question', 'contact'],
    'Training/Support': ['train', 'learn', 'understand', 'help', 'support'],
    'Amendments': ['amendment', 'change', 'update', 'version'],
    'Eligibility': ['eligib', 'inclusion', 'exclusion', 'criteria', 'screen'],
}

print("\nPotential themes based on keyword frequency:")
for theme, keywords in theme_keywords.items():
    count = sum(combined_text.count(keyword) for keyword in keywords)
    print(f"\n{theme}: {count} mentions")
    print(f"  Keywords: {', '.join(keywords)}")

# Sample posts for each theme
print("\n" + "=" * 60)
print("SAMPLE POSTS BY THEME")
print("=" * 60)

for theme, keywords in theme_keywords.items():
    print(f"\n{'='*60}")
    print(f"Theme: {theme}")
    print('='*60)
    
    # Find posts mentioning these keywords
    matching_posts = []
    for item in data:
        text = (item['title'] + ' ' + item['text']).lower()
        if any(keyword in text for keyword in keywords):
            matching_posts.append(item)
    
    # Show top 2 by score
    matching_posts.sort(key=lambda x: x['score'], reverse=True)
    
    for i, post in enumerate(matching_posts[:2], 1):
        print(f"\n{i}. {post['title']}")
        text_preview = post['text'][:200] + "..." if len(post['text']) > 200 else post['text']
        print(f"   {text_preview}")
        print(f"   (Score: {post['score']}, r/{post['subreddit']})")

print("\n" + "=" * 60)
print("Analysis complete!")
print("=" * 60)
print("\nNext steps:")
print("1. Review the themes above")
print("2. Read through sample posts in each theme")
print("3. Refine themes based on actual content")
print("4. Begin formal coding in Excel/Google Sheets")