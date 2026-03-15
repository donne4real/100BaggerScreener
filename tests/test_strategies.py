"""
Tests for 100-Bagger Investment Strategies Module
"""

import pytest
from src.strategies import HundredBaggerStrategies, STRATEGY_NAMES


class TestLynchScore:
    """Tests for the Lynch Score strategy."""

    def test_excellent_peg(self):
        """Test stock with excellent PEG ratio."""
        stock_data = {
            "peg_ratio": 0.5,
            "earnings_growth": 0.25,
            "pe_ratio": 12,
        }
        score, reason = HundredBaggerStrategies.score_lynch(stock_data)
        assert score >= 7  # Excellent PEG + growth

    def test_high_peg(self):
        """Test stock with high PEG ratio."""
        stock_data = {
            "peg_ratio": 3.5,
            "earnings_growth": 0.05,
            "pe_ratio": 50,
        }
        score, reason = HundredBaggerStrategies.score_lynch(stock_data)
        assert score <= 3  # High PEG penalty


class TestGrowth:
    """Tests for the Growth Score strategy."""

    def test_strong_growth(self):
        """Test stock with strong revenue/earnings growth."""
        stock_data = {
            "revenue_growth": 0.35,
            "earnings_growth": 0.40,
            "revenue_per_share_growth": 0.30,
        }
        score, reason = HundredBaggerStrategies.score_growth(stock_data)
        assert score >= 8  # Strong growth

    def test_declining_growth(self):
        """Test stock with declining revenue/earnings."""
        stock_data = {
            "revenue_growth": -0.10,
            "earnings_growth": -0.20,
            "revenue_per_share_growth": -0.15,
        }
        score, reason = HundredBaggerStrategies.score_growth(stock_data)
        assert score <= 3  # Declining growth


class TestValue:
    """Tests for the Value Score strategy."""

    def test_low_valuations(self):
        """Test stock with low P/E, P/B, P/S."""
        stock_data = {
            "pe_ratio": 8,
            "pb_ratio": 1.2,
            "ps_ratio": 1.5,
        }
        score, reason = HundredBaggerStrategies.score_value(stock_data)
        assert score >= 6  # Low valuations

    def test_high_valuations(self):
        """Test stock with high valuations."""
        stock_data = {
            "pe_ratio": 60,
            "pb_ratio": 15,
            "ps_ratio": 20,
        }
        score, reason = HundredBaggerStrategies.score_value(stock_data)
        assert score <= 3  # High valuations


class TestFinancialHealth:
    """Tests for the Financial Health strategy."""

    def test_strong_balance_sheet(self):
        """Test stock with strong balance sheet."""
        stock_data = {
            "debt_to_equity": 0.1,
            "current_ratio": 3.0,
            "quick_ratio": 2.5,
            "total_debt": 100e6,
            "total_cash": 500e6,
        }
        score, reason = HundredBaggerStrategies.score_financial_health(stock_data)
        assert score >= 8  # Strong balance sheet

    def test_weak_balance_sheet(self):
        """Test stock with weak balance sheet."""
        stock_data = {
            "debt_to_equity": 3.0,
            "current_ratio": 0.8,
            "quick_ratio": 0.3,
            "total_debt": 1e9,
            "total_cash": 50e6,
        }
        score, reason = HundredBaggerStrategies.score_financial_health(stock_data)
        assert score <= 3  # Weak balance sheet


class TestProfitability:
    """Tests for the Profitability Score strategy."""

    def test_high_profitability(self):
        """Test stock with high margins and returns."""
        stock_data = {
            "profit_margin": 0.30,
            "gross_margin": 0.70,
            "operating_margin": 0.25,
            "roe": 0.35,
            "roic": 0.28,
        }
        score, reason = HundredBaggerStrategies.score_profitability(stock_data)
        assert score >= 9  # High profitability

    def test_low_profitability(self):
        """Test stock with low margins and returns."""
        stock_data = {
            "profit_margin": 0.02,
            "gross_margin": 0.15,
            "operating_margin": 0.01,
            "roe": 0.03,
            "roic": 0.02,
        }
        score, reason = HundredBaggerStrategies.score_profitability(stock_data)
        assert score <= 4  # Low profitability


class TestMoat:
    """Tests for the Moat Score strategy."""

    def test_strong_moat(self):
        """Test stock with strong competitive advantages."""
        stock_data = {
            "gross_margin": 0.75,
            "roic": 0.30,
            "sector": "Technology",
            "industry": "Software",
        }
        score, reason = HundredBaggerStrategies.score_moat(stock_data)
        assert score >= 7  # Strong moat

    def test_weak_moat(self):
        """Test stock with weak competitive advantages."""
        stock_data = {
            "gross_margin": 0.20,
            "roic": 0.05,
            "sector": "Industrial",
            "industry": "Commodity Chemicals",
        }
        score, reason = HundredBaggerStrategies.score_moat(stock_data)
        assert score <= 4  # Weak moat


class TestInsider:
    """Tests for the Insider Score strategy."""

    def test_high_insider_ownership(self):
        """Test stock with high insider ownership."""
        stock_data = {
            "insider_ownership": 0.35,
            "institutional_ownership": 0.50,
        }
        score, reason = HundredBaggerStrategies.score_insider(stock_data)
        assert score >= 7  # High insider ownership

    def test_low_insider_ownership(self):
        """Test stock with low insider ownership."""
        stock_data = {
            "insider_ownership": 0.01,
            "institutional_ownership": 0.95,
        }
        score, reason = HundredBaggerStrategies.score_insider(stock_data)
        assert score <= 3  # Low insider ownership


class TestMomentum:
    """Tests for the Momentum Score strategy."""

    def test_strong_momentum(self):
        """Test stock with strong price momentum."""
        stock_data = {
            "price": 100,
            "52_week_high": 105,
            "52_week_low": 50,
            "50_day_avg": 90,
            "200_day_avg": 75,
            "year_ago_price": 60,
        }
        score, reason = HundredBaggerStrategies.score_momentum(stock_data)
        assert score >= 7  # Strong momentum

    def test_weak_momentum(self):
        """Test stock with weak price momentum."""
        stock_data = {
            "price": 55,
            "52_week_high": 100,
            "52_week_low": 50,
            "50_day_avg": 70,
            "200_day_avg": 80,
            "year_ago_price": 90,
        }
        score, reason = HundredBaggerStrategies.score_momentum(stock_data)
        assert score <= 3  # Weak momentum


class TestSmallCapPotential:
    """Tests for the Small-Cap Potential strategy."""

    def test_micro_cap(self):
        """Test micro-cap stock with maximum room to grow."""
        stock_data = {
            "market_cap": 200e6,  # $200M
        }
        score, reason = HundredBaggerStrategies.score_small_cap_potential(stock_data)
        assert score >= 5  # Micro-cap maximum points

    def test_large_cap(self):
        """Test large-cap stock with limited room."""
        stock_data = {
            "market_cap": 200e9,  # $200B
        }
        score, reason = HundredBaggerStrategies.score_small_cap_potential(stock_data)
        assert score <= 3  # Large-cap limited room


class TestBusinessStory:
    """Tests for the Business Story strategy."""

    def test_simple_business(self):
        """Test simple, understandable business."""
        stock_data = {
            "sector": "Consumer",
            "industry": "Restaurant",
            "name": "Joe's Pizza Chain",
        }
        score, reason = HundredBaggerStrategies.score_business_story(stock_data)
        assert score >= 5  # Simple business

    def test_boring_business(self):
        """Test boring business (Lynch's preference)."""
        stock_data = {
            "sector": "Industrial",
            "industry": "Waste Management",
            "name": "City Waste Services",
        }
        score, reason = HundredBaggerStrategies.score_business_story(stock_data)
        assert score >= 5  # Boring business bonus

    def test_complex_business(self):
        """Test complex business structure."""
        stock_data = {
            "sector": "Financial",
            "industry": "Diversified Holding Company",
            "name": "Global Capital Holdings",
        }
        score, reason = HundredBaggerStrategies.score_business_story(stock_data)
        assert score <= 5  # Complex business penalty


class TestAnalyzeStock:
    """Tests for the main analyze_stock function."""

    def test_complete_analysis(self):
        """Test complete 100-bagger analysis."""
        stock_data = {
            "symbol": "AAPL",
            "name": "Apple Inc.",
            "sector": "Technology",
            "industry": "Consumer Electronics",
            "market_cap": 50e9,
            "price": 150,
            "pe_ratio": 15,
            "peg_ratio": 1.2,
            "pb_ratio": 5,
            "ps_ratio": 4,
            "revenue_growth": 0.18,
            "earnings_growth": 0.20,
            "profit_margin": 0.25,
            "gross_margin": 0.42,
            "operating_margin": 0.28,
            "roe": 0.35,
            "roic": 0.28,
            "debt_to_equity": 0.8,
            "current_ratio": 1.5,
            "quick_ratio": 1.2,
            "insider_ownership": 0.05,
            "institutional_ownership": 0.60,
            "52_week_high": 160,
            "52_week_low": 120,
            "50_day_avg": 145,
            "200_day_avg": 140,
            "year_ago_price": 130,
        }
        result = HundredBaggerStrategies.analyze_stock(stock_data)

        assert "total_score" in result
        assert "average_score" in result
        assert result["total_score"] > 0
        assert result["average_score"] > 0

        # Check all strategies are present
        for strategy_name in STRATEGY_NAMES.keys():
            assert strategy_name in result
            assert "score" in result[strategy_name]
            assert "reason" in result[strategy_name]
            assert 0 <= result[strategy_name]["score"] <= 10

    def test_empty_data(self):
        """Test analysis with empty data."""
        result = HundredBaggerStrategies.analyze_stock({})
        assert "error" in result or result.get("total_score", 0) == 0

    def test_none_data(self):
        """Test analysis with None data."""
        result = HundredBaggerStrategies.analyze_stock(None)
        assert "error" in result


class TestStrategyNames:
    """Tests for STRATEGY_NAMES dictionary."""

    def test_all_strategies_named(self):
        """Test that all strategies have display names."""
        expected_strategies = [
            "lynch_score",
            "growth_score",
            "value_score",
            "financial_health",
            "profitability_score",
            "moat_score",
            "insider_score",
            "momentum_score",
            "small_cap_potential",
            "business_story",
        ]
        for strategy in expected_strategies:
            assert strategy in STRATEGY_NAMES
            assert isinstance(STRATEGY_NAMES[strategy], str)
            assert len(STRATEGY_NAMES[strategy]) > 0
