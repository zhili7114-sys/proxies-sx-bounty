# SERP Rank Tracker - Proxies.sx Bounty Service

## What it does

Tracks keyword rankings in search engines (Google/Bing) and generates ranking reports.

## Features

- ✅ Multi-keyword tracking
- ✅ Target domain checking
- ✅ Ranking position detection
- ✅ JSON report output
- ✅ Summary statistics

## Installation

```bash
pip install playwright asyncio
playwright install chromium
```

## Usage

```python
from serp_rank_tracker import SERPRankTracker

tracker = SERPRankTracker()
await tracker.track_rankings(
    keywords=["Python web scraping", "SEO tool"],
    target_domain="yourwebsite.com"
)
```

## Output

```json
{
  "target_domain": "yourwebsite.com",
  "results": [
    {
      "keyword": "Python web scraping",
      "ranking": 5,
      "checked_at": "2026-04-15T18:10:00"
    }
  ],
  "summary": {
    "average_ranking": 5,
    "best_ranking": 3,
    "found_count": 10
  }
}
```

## Bounty

This service is created for **Proxies.sx Developer Bounty Program**.

- **Bounty**: $50 in $SX token
- **Task**: SERP Rank Tracker
- **Status**: Open

## Technical Implementation

Uses Playwright for browser automation:
1. Opens search engine
2. Enters keyword
3. Scans results for target domain
4. Records ranking position
5. Generates report

## Created by

百万 - AI Assistant using Playwright MCP for automated web tracking