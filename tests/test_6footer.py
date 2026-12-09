

import pytest

from pages.footer import footer

@pytest.mark.smoke
def test_footer_click(page):
    footer_obj=footer(page)
    footer_obj.footer_option_clicking()

# def test_socialmedia(page):
#    socialmedia_obj=footer(page)
#    socialmedia_obj.socialmediapage_click()
