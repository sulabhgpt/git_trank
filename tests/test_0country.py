

import pytest

from pages.country import country

@pytest.mark.smoke
def test_country_selction(page):
    country_obj=country(page)
    country_obj.country_option_clicking()
    