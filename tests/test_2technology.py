

import pytest

from pages.technology import technology

@pytest.mark.smoke
def test_ecom(page):
    ecom_obj=technology(page)
    ecom_obj.ecom_option_clicking()


@pytest.mark.smoke
def test_mob(page):
    mob_obj=technology(page)
    mob_obj.mob_option_click()
