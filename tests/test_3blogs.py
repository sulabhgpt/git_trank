

import pytest

from pages.blogs import blogs

@pytest.mark.smoke
def test_blog(page):
    blog_obj=blogs(page)
    blog_obj.blog_option_clicking()
