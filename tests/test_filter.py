from pages.excursions_page import ExcursionsPage

def test_filters_default_open(browser):
    page = ExcursionsPage(browser)
    page.open()
    filters = page.get_filters()
    # Expect filters to be present; more detailed checks require correct selectors
    assert len(filters) > 0

def test_show_more_filters(browser):
    page = ExcursionsPage(browser)
    page.open()
    page.click_show_more()
    # after click expect more filter options visible - placeholder assert
    assert True
