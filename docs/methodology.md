# Methodology Documentation

## Research Design

**Study Type:** Exploratory qualitative analysis  
**Platform:** Reddit (r/ClinicalResearch, r/clinicaltrials)  
**Time Period:** 2022-2025  
**Data Collection Method:** Reddit API (PRAW library)

---

## Data Collection Process

### Phase 1: Setup (November 3, 2024)

**Tools:**
- Python 3.11
- PRAW (Python Reddit API Wrapper) 7.7.1
- Pandas for data manipulation
- Reddit API credentials

**Subreddits Selected:**
- r/ClinicalResearch (primary)
- r/clinicaltrials (secondary)

**Rationale:** These are the main communities where clinical research coordinators discuss professional challenges.

---

### Phase 2: Search Strategy

**Search Terms (12 total):**
1. protocol
2. protocol complexity
3. protocol interpretation
4. protocol confusion
5. protocol amendment
6. unclear protocol
7. protocol deviation
8. protocol questions
9. protocol clarification
10. eligibility criteria
11. inclusion exclusion
12. coordinator protocol

**Search Parameters:**
- Time filter: Past year (2022-2025)
- Posts per search: 25
- Sort method: Relevance
- Total searches: 24 (12 terms × 2 subreddits)

**Comment Collection:**
- Top 5 comments per post collected
- Comments provide additional context and coordinator perspectives

---

### Phase 3: Data Collection Results

**Raw Collection:**
- Date: November 3, 2024
- Total items: 586
- Posts: ~240
- Comments: ~346
- Unique items: 586 (duplicates removed)

**Data Formats:**
- JSON (full structured data)
- CSV (for spreadsheet analysis)
- Summary statistics

---

## Data Filtering

### Relevance Criteria

**Included:**
- Posts discussing protocol interpretation challenges
- Coordinator experiences with protocol complexity
- Questions about protocol requirements
- Protocol deviation discussions
- Eligibility criteria challenges
- Communication with sponsors about protocols

**Excluded:**
- Job postings and recruitment ads
- Salary discussions
- General career advice
- Off-topic clinical research content
- Posts not mentioning protocols or related challenges

### Filtering Method

**Approach:** Keyword-based automated filtering with manual review

**Relevant Keywords:**
- protocol, unclear, confus*, interpret*, complex*, difficult
- understand*, amendment, deviation, eligibility, inclusion, exclusion
- criteria, sponsor, clarif*

**Irrelevant Keywords:**
- salary, pay, job, hiring, resume, interview, career

**Results:**
- Filtered dataset: 262 relevant posts/comments
- Retention rate: 45%
- Quality check: Manual review of sample posts confirmed accuracy

---

## Thematic Analysis

### Phase 1: Initial Reading

**Process:**
1. Read through all 262 filtered posts
2. Note recurring patterns
3. Identify preliminary themes
4. No formal coding at this stage

**Tools:**
- Python scripts for word frequency analysis
- Manual reading and note-taking

---

### Phase 2: Theme Development

**Method:** Open coding with inductive approach

**Word Frequency Analysis:**
- Top words: protocol (258), comment (209), site (138), study (137)
- Key phrases: "protocol deviations" (40), "don't" (70), "exclusion criteria" (20)

**Initial Theme Candidates:**
1. Ambiguity/Unclear Language (8 mentions)
2. Complexity (27 mentions)
3. Tools/Systems (123 mentions)
4. Communication (231 mentions)
5. Training/Support (129 mentions)
6. Amendments (69 mentions)
7. Eligibility (170 mentions)

---

### Phase 3: Theme Refinement

**Final Themes (3 major):**

**Theme 1: Protocol Deviation Management**
- Mentions: 108 (protocol deviation/deviations)
- Focus: Documentation burden, uncertainty about what constitutes deviation
- Coordinator challenge: Balancing compliance with patient care

**Theme 2: Sponsor Communication Dependency**
- Mentions: 231 (sponsor, clarification, questions)
- Focus: Protocols insufficient for day-to-day decisions
- Coordinator challenge: Delays and communication overhead

**Theme 3: Eligibility Criteria Interpretation**
- Mentions: 170 (eligibility, inclusion, exclusion, criteria)
- Focus: Ambiguous criteria leading to errors
- Coordinator challenge: High-stakes decisions with inadequate guidance

---

## Data Quality & Limitations

### Strengths

✅ **Large sample:** 262 relevant posts provide substantial data  
✅ **Recent data:** 2022-2025 captures current challenges  
✅ **Authentic voices:** Direct coordinator perspectives  
✅ **Systematic:** Reproducible search and filtering process  
✅ **Multiple sources:** Two complementary subreddits

### Limitations

⚠️ **Self-selection bias:** Only coordinators active on Reddit  
⚠️ **Platform constraints:** Reddit format may filter certain topics  
⚠️ **Anonymous data:** Cannot verify coordinator credentials  
⚠️ **Keyword limitations:** May miss relevant posts with different terminology  
⚠️ **Temporal snapshot:** Represents specific time period

---

## Ethical Considerations

**Public Data:**
- All data from public subreddits
- No IRB approval required (per institutional guidelines for public social media)
- Standard practice in digital ethnography research

**Privacy Protection:**
- Usernames anonymized in analysis
- Direct quotes paraphrased or anonymized for publication
- No personally identifiable information collected
- No attempt to identify real-world identities

**Reddit Terms of Service:**
- Data collected via official API
- Within rate limits
- For academic research purposes
- Compliant with Reddit Developer Terms

---

## Reproducibility

**Code Availability:**
- All scripts available in GitHub repository
- Documented installation and usage instructions
- Requirements.txt for dependency management

**Data Availability:**
- Raw data not shared (privacy protection)
- Processed/coded data available upon request
- Sufficient detail provided for replication

**Replication Steps:**
1. Follow README installation instructions
2. Configure Reddit API credentials
3. Run collection script with same parameters
4. Apply filtering criteria
5. Conduct thematic analysis

---

## Analysis Tools

**Software:**
- Python 3.11
- PRAW 7.7.1
- Pandas 2.1.3
- Visual Studio Code
- Excel/Google Sheets (for manual coding)

**Analytical Approach:**
- Quantitative: Word frequency analysis
- Qualitative: Thematic analysis
- Mixed methods: Combining frequency counts with interpretive analysis

---

**Last Updated:** November 3, 2024