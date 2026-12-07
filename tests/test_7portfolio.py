

import pytest

from pages.portfolio import portfolio

@pytest.mark.smoke
def test_vm_clicking(page):
    vm_obj=portfolio(page)
    vm_obj.portfolio_view_more_option_clicking()