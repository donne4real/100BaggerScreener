# 🚀 100-Bagger Stock Screener

A comprehensive stock screening application that identifies stocks with **100x return potential** using Peter Lynch's investment philosophy and other proven 100-bagger strategies.

## Features

### 10 Investment Strategies (Peter Lynch Inspired)

1. **Lynch Score (PEG + Growth)** - Core Lynch metric combining PEG ratio and earnings growth
2. **Growth Score** - Revenue and earnings growth sustainability
3. **Value Score** - P/E, P/B, P/S relative to growth (GARP approach)
4. **Financial Health** - Debt levels, cash position, liquidity
5. **Profitability Score** - Margins, ROE, ROIC
6. **Moat Score** - Competitive advantages, pricing power
7. **Insider Score** - Management alignment with shareholders
8. **Momentum Score** - Price trends, relative strength
9. **Small-Cap Potential** - Market cap room to grow
10. **Business Story** - Simple, understandable business model

### Screening Criteria

- **Market Cap Filter** - Focus on small-caps ($100M - $10B) with room to grow
- **Revenue Growth** - Minimum 10-15% annual growth
- **P/E Ratio** - Reasonable valuation (avoid overpaying)
- **Debt/Equity** - Low debt levels (Lynch's preference)
- **Insider Ownership** - Management skin in the game

### Stock Universes

- **All Stocks** - Comprehensive screening across all categories
- **Small-Cap Focus** - Micro and small-cap stocks with maximum growth potential
- **Growth Stocks** - High revenue/earnings growth companies
- **Lynch-Style** - Simple, boring businesses Lynch would love
- **Custom Tickers** - Screen your own watchlist

### Web Interface
- Clean Streamlit UI with interactive tables
- Real-time filtering and sorting
- Detailed stock analysis views
- Export to Excel/CSV with color-coded scores

### Rate Limit Handling
- Intelligent caching (24h) reduces API calls
- Rate limiting (1 second between requests)
- Batch processing with progress tracking

## Installation

```bash
# Navigate to project directory
cd 100BaggerScreener

# Install dependencies
pip install -r requirements.txt
```

### Requirements
- Python 3.8+
- yfinance >= 0.2.31
- pandas >= 2.0.0
- openpyxl >= 3.1.0
- streamlit >= 1.28.0
- numpy >= 1.24.0

## Usage

### Web Interface

```bash
# Run the Streamlit app
streamlit run app.py
```

This opens a web interface at `http://localhost:8501` where you can:

1. Select stock universe (Small-Cap, Growth, Lynch-Style, or Custom)
2. Set screening criteria:
   - Max market cap
   - Min revenue growth
   - Max P/E ratio
   - Max debt/equity
3. Click "Run Screen"
4. View results with 100-bagger scores
5. Export top candidates to Excel

### CLI Mode

```bash
python src/data_fetcher.py
```

## Peter Lynch's 100-Bagger Principles

### What is a 100-Bagger?

A **100-bagger** is a stock that returns **100x your original investment** (10,000% gain). The term was popularized by Peter Lynch in *"One Up on Wall Street"* (1989).

### Famous 100-Baggers

| Stock | Period | Return |
|-------|--------|--------|
| Monster Beverage (MNST) | 1995-2015 | 200,000%+ |
| Home Depot (HD) | 1982-2000 | 500x |
| Microsoft (MSFT) | 1986-2000 | 400x |
| Apple (AAPL) | 2003-2024 | 300x+ |
| Amazon (AMZN) | 1997-2021 | 100x+ |

### Lynch's Key Criteria

1. **PEG Ratio < 1.5** - Growth at a reasonable price
2. **Earnings Growth > 15%** - Consistent annual growth
3. **Revenue Growth > 15%** - Top-line expansion
4. **Low Debt (D/E < 0.5)** - Strong balance sheet
5. **Insider Ownership > 10%** - Management alignment
6. **Simple Business** - Understandable model
7. **Small-Cap** - Room to grow (market cap < $2B ideal)
8. **High Gross Margins** - Pricing power (>40%)
9. **Share Buybacks** - Reducing share count
10. **"Invest in What You Know"** - Personal research advantage

### Lynch's Favorite Categories

| Category | Examples | Why Lynch Loved Them |
|----------|----------|---------------------|
| **Boring Businesses** | Waste management, funeral homes | Less competition |
| **Simple Businesses** | Restaurants, retail | Easy to understand |
| **Spin-offs** | Corporate divestitures | Hidden value |
| **Small-Cap Growth** | Emerging companies | Room to grow |
| **Turnarounds** | Beaten-down stocks | Recovery potential |

## Scoring System

Each strategy scores stocks from **0-10**:

- 🟢 **8-10:** Strong 100-bagger potential
- 🟡 **5-7:** Moderate potential  
- 🔴 **0-4:** Low potential

**Total Score = Sum of all 10 strategies (max 100)**

### Recommendation Guide

| Total Score | Recommendation | Meaning |
|-------------|---------------|---------|
| 70-100 | 🚀 Strong 100-Bagger Potential | Meets most Lynch criteria |
| 50-69 | ⭐ Good Potential | Solid candidate, some concerns |
| 30-49 | ⚠️ Moderate Potential | Watch list material |
| 0-29 | ❌ Low Potential | Doesn't meet key criteria |

## Project Structure

```
100BaggerScreener/
├── app.py                 # Streamlit web interface
├── requirements.txt       # Python dependencies
├── README.md             # This documentation
├── src/
│   ├── __init__.py
│   ├── data_fetcher.py   # Stock data with caching
│   ├── strategies.py     # 10 Lynch-inspired strategies
│   └── exporter.py       # Excel/CSV export
├── tests/
│   ├── __init__.py
│   └── test_strategies.py
├── cache/                # Auto-created cache directory
└── output/               # Exported spreadsheets
```

## Strategy Details

### Lynch Score (PEG + Growth)
Peter Lynch's favorite metric. PEG ratio combines P/E with growth rate.
- PEG < 0.5: Excellent (5 points)
- PEG < 1.0: Great (4 points)
- PEG < 1.5: Good (3 points)
- Earnings growth > 30%: Bonus points

### Growth Score
Focuses on sustainable revenue and earnings expansion.
- Revenue growth > 30%: 4 points
- Earnings growth > 25%: 4 points
- Revenue per share growth: Bonus points

### Value Score (GARP)
Growth at a Reasonable Price - Lynch's core philosophy.
- P/E < 10: 3 points
- P/B < 1.5: 2 points
- P/S < 2: 2 points

### Financial Health
Lynch avoided companies with dangerous debt.
- D/E < 0.3: 4 points
- Current ratio > 2: 2 points
- Net cash position: 2 points

### Profitability Score
100-baggers have expanding margins and high returns.
- Profit margin > 25%: 3 points
- Gross margin > 60%: 3 points
- ROE > 25%: 2 points
- ROIC > 20%: 2 points

### Moat Score
Competitive advantages protect long-term returns.
- Gross margin > 70%: 4 points (pricing power)
- ROIC > 25%: 3 points
- Moat-friendly industry: 2 points

### Insider Score
Management should have skin in the game.
- Insider ownership > 30%: 5 points
- Insider ownership > 10%: 3 points
- Reasonable institutional ownership: 2 points

### Momentum Score
Lynch bought stocks going up, not down.
- Near 52-week high: 3 points
- Above 50-day MA: 2 points
- Above 200-day MA: 2 points

### Small-Cap Potential
Small caps have the most room to grow.
- Market cap < $500M: 5 points
- Market cap < $1B: 4 points
- Market cap < $2B: 3 points

### Business Story
"Invest in what you know" - Lynch's famous advice.
- Simple consumer business: 2 points
- Boring industry: 3 points
- Understandable tech: 1 point

## Example Output

The Excel export includes:
- **Summary Sheet:** Top stocks with scores and recommendations
- **Details Sheet:** All metrics for each stock
- **Strategy Scores:** Individual strategy breakdowns
- **Sector Analysis:** Sector-wise performance

Color coding:
- 🟢 Green: High scores (8-10)
- 🟡 Amber: Medium scores (5-7)
- 🔴 Red: Low scores (0-4)

## Configuration

Edit cache settings in `src/data_fetcher.py`:

```python
CACHE_EXPIRY_HOURS = 24  # Cache validity
RATE_LIMIT_DELAY = 1.0   # Seconds between requests
```

## Tips for Finding 100-Baggers

1. **Look small** - Most 100-baggers start as small-caps
2. **Think boring** - Waste management > AI hype
3. **Check insider buying** - Management should buy too
4. **Avoid hot sectors** - Competition kills returns
5. **Hold long-term** - 100-baggers take 5-10+ years
6. **Understand the business** - If you can't explain it, skip it
7. **Watch for buybacks** - Reducing shares = more ownership
8. **Strong balance sheet** - Debt kills compounders
9. **Consistent growth** - 15-25% annually for years
10. **Be patient** - Lynch held some stocks for 10+ years

## Disclaimer

⚠️ **For educational purposes only.** This is not financial advice. Always do your own research before making investment decisions. Past performance does not guarantee future results. Stock investing involves risk including possible loss of principal.

## License

MIT License

## Recommended Reading

1. **"One Up on Wall Street"** - Peter Lynch (1989)
2. **"Beating the Street"** - Peter Lynch (1993)
3. **"Learn to Earn"** - Peter Lynch (1995)
4. **"The Little Book That Still Beats the Market"** - Joel Greenblatt
5. **"Common Stocks and Uncommon Profits"** - Philip Fisher

## Changelog

### Version 1.0.0
- Initial release with 10 Peter Lynch-inspired strategies
- 100-bagger screening based on Lynch criteria
- Stock universes: Small-Cap, Growth, Lynch-Style
- Excel/CSV export with color-coded scores
- 24-hour caching for fast repeat queries
- Interactive Streamlit web interface
