# ClinicalTrials.gov Research Toolkit 🏥

> Search 500,000+ clinical trials worldwide using the free ClinicalTrials.gov API. No API key required.

## Why This Toolkit?

ClinicalTrials.gov is the world's largest clinical trial registry. This toolkit gives you Python scripts to:

- **Search trials** by condition, drug, sponsor, or location
- **Track trial status** (recruiting, completed, terminated)
- **Export structured data** (CSV, JSON) for analysis
- **Monitor new trials** in your research area
- **Analyze trends** in clinical research

## Quick Start

```bash
pip install requests
python search_trials.py "diabetes" --status recruiting --limit 10
```

## Features

### 1. Search Clinical Trials

```python
import requests

def search_trials(query, status=None, limit=10):
    """Search ClinicalTrials.gov API v2"""
    params = {
        'query.term': query,
        'pageSize': limit,
        'format': 'json'
    }
    if status:
        params['filter.overallStatus'] = status

    resp = requests.get(
        'https://clinicaltrials.gov/api/v2/studies',
        params=params
    )
    studies = resp.json().get('studies', [])
    
    results = []
    for study in studies:
        protocol = study.get('protocolSection', {})
        id_module = protocol.get('identificationModule', {})
        status_module = protocol.get('statusModule', {})
        desc_module = protocol.get('descriptionModule', {})
        
        results.append({
            'nct_id': id_module.get('nctId'),
            'title': id_module.get('briefTitle'),
            'status': status_module.get('overallStatus'),
            'start_date': status_module.get('startDateStruct', {}).get('date'),
            'summary': desc_module.get('briefSummary', '')[:200]
        })
    
    return results

# Example: Find recruiting cancer immunotherapy trials
trials = search_trials('cancer immunotherapy', status='RECRUITING', limit=5)
for t in trials:
    print(f"[{t['nct_id']}] {t['title']}")
    print(f"  Status: {t['status']} | Started: {t['start_date']}")
    print(f"  {t['summary'][:100]}...\n")
```

### 2. Get Trial Details

```python
def get_trial(nct_id):
    """Get full details of a specific trial"""
    resp = requests.get(
        f'https://clinicaltrials.gov/api/v2/studies/{nct_id}',
        params={'format': 'json'}
    )
    return resp.json()

# Example
trial = get_trial('NCT04368728')
protocol = trial.get('protocolSection', {})
print(f"Title: {protocol['identificationModule']['briefTitle']}")
print(f"Phase: {protocol.get('designModule', {}).get('phases', ['N/A'])}")
```

### 3. Search by Sponsor

```python
def search_by_sponsor(sponsor, limit=10):
    """Find all trials by a specific company/institution"""
    params = {
        'query.sponsor': sponsor,
        'pageSize': limit,
        'format': 'json'
    }
    resp = requests.get(
        'https://clinicaltrials.gov/api/v2/studies',
        params=params
    )
    return resp.json().get('studies', [])

# Example: Find Pfizer trials
pfizer_trials = search_by_sponsor('Pfizer', limit=5)
for study in pfizer_trials:
    title = study['protocolSection']['identificationModule']['briefTitle']
    print(f"  {title}")
```

### 4. Export to CSV

```python
import csv

def export_trials_csv(query, filename='trials.csv', limit=100):
    """Export trial search results to CSV"""
    trials = search_trials(query, limit=limit)
    
    with open(filename, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['nct_id', 'title', 'status', 'start_date', 'summary'])
        writer.writeheader()
        writer.writerows(trials)
    
    print(f"Exported {len(trials)} trials to {filename}")

export_trials_csv('Alzheimer', filename='alzheimer_trials.csv')
```

### 5. Monitor New Trials

```python
from datetime import datetime, timedelta

def get_recent_trials(query, days=7, limit=20):
    """Find trials posted in the last N days"""
    since = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
    params = {
        'query.term': query,
        'filter.advanced': f'AREA[StudyFirstPostDate]RANGE[{since}, MAX]',
        'pageSize': limit,
        'format': 'json'
    }
    resp = requests.get(
        'https://clinicaltrials.gov/api/v2/studies',
        params=params
    )
    return resp.json().get('studies', [])

# New AI-related trials this week
new_trials = get_recent_trials('artificial intelligence', days=7)
print(f"Found {len(new_trials)} new AI trials this week")
```

## Use Cases

| Use Case | Function | Example |
|----------|----------|---------|
| Drug research | `search_trials()` | Find all Phase 3 cancer trials |
| Competitive intelligence | `search_by_sponsor()` | Track what Pfizer is testing |
| Academic research | `export_trials_csv()` | Build a dataset for meta-analysis |
| Investment research | `get_recent_trials()` | Monitor biotech company pipelines |
| Patient advocacy | `search_trials()` | Find recruiting trials near you |

## API Reference

ClinicalTrials.gov API v2 is **completely free** with no authentication required.

- Base URL: `https://clinicaltrials.gov/api/v2/`
- Rate limit: ~3 requests/second (be respectful)
- Documentation: [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api)

## Part of the Research API Suite

This toolkit is part of a collection of free research API toolkits:

| Toolkit | Coverage |
|---------|----------|
| [OpenAlex](https://github.com/Spinov001/openalex-research-toolkit) | 250M+ academic works |
| [Crossref](https://github.com/Spinov001/crossref-research-toolkit) | 150M+ scholarly articles |
| [PubMed](https://github.com/Spinov001/pubmed-research-toolkit) | 36M+ medical papers |
| [Semantic Scholar](https://github.com/Spinov001/semantic-scholar-toolkit) | 200M+ papers with AI summaries |
| [arXiv](https://github.com/Spinov001/arxiv-research-toolkit) | 2.4M+ preprints |
| [CORE](https://github.com/Spinov001/core-research-toolkit) | 300M+ open access papers |
| [Unpaywall](https://github.com/Spinov001/unpaywall-toolkit) | Find free PDFs legally |
| **ClinicalTrials.gov** (this) | 500K+ clinical trials |
| [Full Collection](https://github.com/Spinov001/awesome-free-research-apis) | All toolkits |

## Need More?

- 🔧 **Custom scrapers**: [Apify actors](https://apify.com/spinov001) for any website
- 📊 **Data extraction**: Custom pipelines for research data
- 💬 **Questions?** Open an issue or DM me

## License

MIT — use freely for research, commercial, or personal projects.

---

*Built by [Aleksej Spinov](https://github.com/Spinov001) — making research data accessible to everyone.*
