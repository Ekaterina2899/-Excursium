import uuid
from pages.registration_page import RegistrationPage

def test_register_new_user(browser):
    page = RegistrationPage(browser)
    page.open()
    email = f"autotest+{uuid.uuid4().hex[:8]}@example.com"
    page.register(email=email, password='Password123!', first_name='Auto', last_name='Tester')
    msg = page.get_success_message()
    assert msg is not None
