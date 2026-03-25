#!/usr/bin/env python3
"""ClinicalTrials.gov Search Tool — Search 500K+ clinical trials"""

import requests
import argparse
import json
import csv
import sys

BASE_URL = 'https://clinicaltrials.gov/api/v2/studies'

def search_trials(query, status=None, phase=None, limit=10):
    params = {
        'query.term': query,
        'pageSize': min(limit, 100),
        'format': 'json'
    }
    if status:
        params['filter.overallStatus'] = status
    if phase:
        params['filter.advanced'] = f'AREA[Phase]{phase}'
    
    resp = requests.get(BASE_URL, params=params)
    resp.raise_for_status()
    studies = resp.json().get('studies', [])
    
    results = []
    for study in studies:
        p = study.get('protocolSection', {})
        id_mod = p.get('identificationModule', {})
        status_mod = p.get('statusModule', {})
        desc_mod = p.get('descriptionModule', {})
        design_mod = p.get('designModule', {})
        
        results.append({
            'nct_id': id_mod.get('nctId', ''),
            'title': id_mod.get('briefTitle', ''),
            'status': status_mod.get('overallStatus', ''),
            'phase': ', '.join(design_mod.get('phases', [])),
            'start_date': status_mod.get('startDateStruct', {}).get('date', ''),
            'summary': desc_mod.get('briefSummary', '')[:300]
        })
    return results

def main():
    parser = argparse.ArgumentParser(description='Search ClinicalTrials.gov')
    parser.add_argument('query', help='Search query')
    parser.add_argument('--status', help='Filter by status (RECRUITING, COMPLETED, etc.)')
    parser.add_argument('--phase', help='Filter by phase (PHASE1, PHASE2, PHASE3)')
    parser.add_argument('--limit', type=int, default=10, help='Number of results')
    parser.add_argument('--format', choices=['text', 'json', 'csv'], default='text')
    parser.add_argument('--output', help='Output file path')
    args = parser.parse_args()
    
    trials = search_trials(args.query, args.status, args.phase, args.limit)
    
    if args.format == 'json':
        output = json.dumps(trials, indent=2)
        if args.output:
            with open(args.output, 'w') as f: f.write(output)
        else:
            print(output)
    elif args.format == 'csv':
        out = open(args.output, 'w', newline='') if args.output else sys.stdout
        writer = csv.DictWriter(out, fieldnames=['nct_id','title','status','phase','start_date','summary'])
        writer.writeheader()
        writer.writerows(trials)
        if args.output: out.close()
    else:
        for t in trials:
            print(f"[{t['nct_id']}] {t['title']}")
            print(f"  Status: {t['status']} | Phase: {t['phase']} | Started: {t['start_date']}")
            print(f"  {t['summary'][:150]}...\n")
    
    print(f"\nFound {len(trials)} trials", file=sys.stderr)

if __name__ == '__main__':
    main()
