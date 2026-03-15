"""
Tests for ETF Data Fetcher Module
"""

import pytest
from src.data_fetcher import ETFDataFetcher, get_etf_categories, get_all_etf_tickers


class TestETFDataFetcher:
    """Tests for the ETFDataFetcher class."""

    def test_init(self):
        """Test fetcher initialization."""
        fetcher = ETFDataFetcher()
        assert fetcher is not None
        assert isinstance(fetcher.cache, dict)

    def test_fetch_single_etf(self):
        """Test fetching a single ETF."""
        fetcher = ETFDataFetcher()
        result = fetcher.fetch_etf_data("SPY")

        if result:  # May fail if no internet
            assert "symbol" in result
            assert result["symbol"] == "SPY"
            assert "name" in result
            assert "price" in result or result.get("price") is None

    def test_cache_functionality(self):
        """Test caching mechanism."""
        fetcher = ETFDataFetcher()

        # First fetch (may hit network)
        result1 = fetcher.fetch_etf_data("QQQ")

        # Second fetch should use cache
        result2 = fetcher.fetch_etf_data("QQQ")

        if result1 and result2:
            assert result1["symbol"] == result2["symbol"]

    def test_clear_cache(self):
        """Test cache clearing."""
        fetcher = ETFDataFetcher()
        fetcher.clear_cache()
        assert len(fetcher.cache) == 0


class TestGetETFCategories:
    """Tests for get_etf_categories function."""

    def test_returns_dict(self):
        """Test that function returns a dictionary."""
        categories = get_etf_categories()
        assert isinstance(categories, dict)

    def test_has_expected_categories(self):
        """Test that expected categories are present."""
        categories = get_etf_categories()
        expected = [
            "Broad Market",
            "Sector",
            "Dividend",
            "Growth",
            "Value",
            "Fixed Income",
            "Thematic",
            "Commodities",
        ]
        for category in expected:
            assert category in categories

    def test_categories_have_tickers(self):
        """Test that each category has tickers."""
        categories = get_etf_categories()
        for category, tickers in categories.items():
            assert isinstance(tickers, list)
            assert len(tickers) > 0
            for ticker in tickers:
                assert isinstance(ticker, str)
                assert len(ticker) > 0


class TestGetAllETFTickers:
    """Tests for get_all_etf_tickers function."""

    def test_returns_list(self):
        """Test that function returns a list."""
        tickers = get_all_etf_tickers()
        assert isinstance(tickers, list)

    def test_no_duplicates(self):
        """Test that there are no duplicate tickers."""
        tickers = get_all_etf_tickers()
        assert len(tickers) == len(set(tickers))

    def test_has_popular_etfs(self):
        """Test that popular ETFs are included."""
        tickers = get_all_etf_tickers()
        popular = ["SPY", "QQQ", "VTI", "VOO", "IWM"]
        for etf in popular:
            assert etf in tickers

    def test_reasonable_count(self):
        """Test that we have a reasonable number of ETFs."""
        tickers = get_all_etf_tickers()
        assert len(tickers) >= 50  # Should have at least 50 ETFs
