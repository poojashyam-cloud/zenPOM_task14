from selenium.webdriver.common.by import By
from pages.BasePage import BasePage
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage(BasePage):
        PROFILE_ICON = (By.XPATH, "//div[@class='user-name-div']")
        LOGOUT_BUTTON = (By.XPATH, "//div[normalize-space()='Log out']")

        def click_profile_icon(self):
            self.click(self.PROFILE_ICON)

        def click_logout(self):
            self.click(self.LOGOUT_BUTTON)

        def logout(self):
            self.click_profile_icon()
            self.click_logout()