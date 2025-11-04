# Clinical Research Coordinator Protocol Interpretation Analysis

## 📋 Project Overview

This repository contains an exploratory analysis of clinical research coordinator (CRC) discussions on Reddit to systematically document recurring challenges in clinical trial protocol interpretation. This research validates firsthand observations from clinical practice and provides preliminary evidence for a doctoral research proposal investigating human-AI collaboration in protocol-intensive work.

## 🎯 Research Question

**What are the recurring themes in how clinical research coordinators discuss protocol complexity and interpretation challenges in online communities?**

## 🔬 Methodology

**Data Collection:**
- Platform: Reddit (r/ClinicalResearch, r/clinicaltrials)
- Time period: 2022-2025
- Collection method: Reddit API (PRAW)
- Search terms: 12 protocol-related keywords
- Total collected: 586 posts and comments
- Relevant posts: 262 (after filtering)

**Analysis Approach:**
- Thematic analysis using open coding
- Iterative theme identification and refinement
- Representative quote extraction
- Frequency analysis of key themes

## 📊 Key Findings

Analysis revealed **three recurring themes:**

1. **Protocol Deviation Management as Cognitive Burden** (108 mentions)
   - Uncertainty about what constitutes a deviation
   - Documentation requirements detracting from patient care
   - Balancing compliance with clinical responsibilities

2. **Heavy Reliance on Sponsor Clarification** (231 mentions)
   - Protocols provide insufficient guidance for day-to-day decisions
   - Delays waiting for sponsor responses
   - Communication overhead impacting workflow

3. **Eligibility Criteria Interpretation Challenges** (170 mentions)
   - Experienced coordinators making eligibility errors
   - Ambiguous inclusion/exclusion criteria
   - High-stakes decisions with inadequate support

## 📁 Repository Structure
```
reddit-CRC-analysis/
├── README.md                  # This file
├── requirements.txt           # Python dependencies
├── .gitignore                # Git ignore rules
├── .env                      # API credentials (NOT committed)
│
├── data/
│   ├── raw/                  # Raw collected data (NOT committed)
│   ├── processed/            # Filtered relevant data
│   └── coded/                # Manually coded data
│
├── scripts/
│   ├── test_reddit_api.py           # Test API connection
│   ├── collect_data.py              # Main data collector
│   ├── review_data.py               # Quick data overview
│   ├── filter_relevant.py           # Filter relevant posts
│   ├── initial_analysis.py          # Thematic analysis
│   └── create_coding_sheet.py       # Generate coding spreadsheet
│
├── notebooks/
│   └── exploratory_analysis.ipynb   # Jupyter notebook analysis
│
├── outputs/
│   └── (Analysis results, visualizations)
│
└── docs/
    └── (Methodology notes, findings)
```
## 🚀 Getting Started

### Prerequisites

- **Python 3.11+**
- **Conda or Miniconda** (recommended)
- **Reddit Account** (for API access)

### Installation

#### 1. Clone the Repository
```bash
# HTTPS
git clone https://github.com/YOUR_USERNAME/reddit-clinical-coordinator-analysis.git

# SSH
git clone git@github.com:YOUR_USERNAME/reddit-clinical-coordinator-analysis.git

# Navigate to project
cd reddit-clinical-coordinator-analysis
```
## 📈 Results & Applications

**Research Applications:**
- Preliminary evidence for PhD research proposals
- Validation of clinical observations
- Identification of research gaps
- Systematic documentation of practitioner challenges

**Key Insights:**
- Protocol interpretation challenges are widespread and systematic
- Current tools (static PDFs) inadequate for complex decision-making
- Heavy communication overhead with sponsors
- Documentation burden competes with patient care

## 🔒 Privacy & Ethics

**Data Privacy:**
- All Reddit data is from public subreddits
- Usernames anonymized in analysis
- No personally identifiable information collected
- Quotes used in publications are paraphrased or anonymized

**Ethical Considerations:**
- Reddit posts analyzed are publicly available
- Analysis follows standard qualitative research ethics
- No IRB approval required for public social media analysis
- Attribution avoided to protect user privacy

## 📝 Citation

If you use this code or methodology, please cite:
```
Dalla, G. M. (2024). Clinical Research Coordinator Protocol Interpretation Analysis: 
An Exploratory Study of Reddit Discussions. GitHub repository. 
https://github.com/YOUR_USERNAME/reddit-clinical-coordinator-analysis
```
## 📜 License

This project is for academic research purposes.

**Data:** Reddit data used under Reddit's API Terms of Service  
**Code:** Available for educational and research use

## 🙏 Acknowledgments

- r/ClinicalResearch and r/clinicaltrials communities
- Reddit API (PRAW)
- UWM Information Science program