from selenium.webdriver.common.by import By

class CalendarPage:
    def __init__(self, driver):
        self.driver = driver
        # Button to navigate to Tasks
        self.tasks_button = (By.ID, "ember76")
        self.calendar_container = (By.CSS_SELECTOR, ".button-group.A-Lop.ember-view")


    def go_to_tasks(self):
        self.driver.find_element(*self.tasks_button).click()
