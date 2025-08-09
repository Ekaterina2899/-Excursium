from pages.excursion_detail_page import ExcursionDetailPage
from pages.excursions_page import ExcursionsPage

def test_calculator_rounding_and_limits(browser):
    excursions = ExcursionsPage(browser)
    excursions.open()
    cards = excursions.get_cards()
    if not cards:
        pytest.skip('No excursions found to test calculator')
    # open first card
    cards[0].click()
    detail = ExcursionDetailPage(browser)
    mn, mx = detail.get_min_max()
    # mn/mx may be strings like '2'/'30' - do basic check
    assert mn is not None and mx is not None
    # test setting out-of-range value (example)
    detail.set_persons(9999)
    err = detail.get_error()
    assert err is not None or detail.get_price() is None
