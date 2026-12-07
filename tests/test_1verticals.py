

import pytest

from pages.verticals import verticals

@pytest.mark.smoke
def test_trading(page):
    trading_obj=verticals(page)
    trading_obj.trading_options_clicking()

@pytest.mark.smoke
def test_retail(page):
    retail_obj=verticals(page)
    retail_obj.retail_options_clicking()

@pytest.mark.smoke
def test_health(page):
    health_obj=verticals(page)
    health_obj.health_options_clicking()

@pytest.mark.smoke
def test_fintech(page):
    fintech_obj=verticals(page)
    fintech_obj.fintech_options_clicking()

@pytest.mark.smoke
def test_custom(page):
    custom_obj=verticals(page)
    custom_obj.custom_options_clicking()