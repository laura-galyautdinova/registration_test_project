import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import random
import string


class RegistrationTest(unittest.TestCase):
    def setUp(self):
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 10)
        self.base_url = "https://demo.sellingo.pl/rejestracja"

    def generate_random_email(self):
        prefix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        return f"{prefix}@example.com"

    def test_successful_registration(self):
        driver = self.driver
        wait = self.wait
        driver.get(self.base_url)

        # Krok 1: Załaduj stronę rejestracji
        wait.until(EC.presence_of_element_located((By.NAME, "email")))

        # Krok 2: Uzupełnij formularz
        email = self.generate_random_email()
        password = "Test1234!"

        driver.find_element(By.NAME, "email").send_keys(email)
        driver.find_element(By.NAME, "password").send_keys(password)
        driver.find_element(By.NAME, "password_confirm").send_keys(password)
        driver.find_element(By.CLASS_NAME, "c-checkbox-field__checkmark").click()

        # Zapisz dane
        print("Dane rejestracji:")
        print(f"Email: {email}")
        print(f"Hasło: {password}")

        # Krok 3: Kliknij Zarejestruj się
        driver.find_element(By.XPATH, "//button[contains(text(),'Zarejestruj się')]").click()

        # Krok 4: Weryfikacja rejestracji
        success_message = wait.until(EC.presence_of_element_located(
            (By.XPATH, "//*[contains(text(),'Dziękujemy, zostałeś automatycznie zalogowany')]")
        ))
        self.assertIn("Dziękujemy", success_message.text)

        # Krok 5: Wylogowanie
        try:
            close_icon = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "l-popup__message-close")))
            close_icon.click()
        except TimeoutException:
            print("Popup się nie pojawił lub nie był klikalny.")

            # Kliknięcie w ikonę konta, by otworzyć menu
            account_button = wait.until(EC.element_to_be_clickable((By.ID, "header-account")))
            account_button.click()

            logout_button = wait.until(EC.element_to_be_clickable((
                By.LINK_TEXT, "Wyloguj się"
            )))
            logout_button.click()

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
