

import pytest

from pages.weblinks import weblinks


@pytest.mark.smoke
def test_weblinks1_click(page):
    weblink1_obj=weblinks(page)
    weblink1_obj.weblink1_options_clicking()

@pytest.mark.smoke
def test_weblinks2_click(page):
    weblink2_obj=weblinks(page)
    weblink2_obj.weblink2_options_clicking()

@pytest.mark.smoke
def test_weblinks3_click(page):
    weblink3_obj=weblinks(page)
    weblink3_obj.weblink3_options_clicking()

@pytest.mark.smoke
def test_weblinks4_click(page):
    weblink4_obj=weblinks(page)
    weblink4_obj.weblink4_options_clicking()

def test_review_click(page):
    review_obj=weblinks(page)
    review_obj.review_clicking()

