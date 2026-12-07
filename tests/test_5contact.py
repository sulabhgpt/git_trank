

import pytest

from pages.contact_form import contact_form

@pytest.mark.smoke
def test_form_fill(page):
    form_obj=contact_form(page)
    form_obj.form_fill()