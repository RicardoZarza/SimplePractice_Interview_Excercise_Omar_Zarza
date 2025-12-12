from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TasksPage:
    def __init__(self, driver):
        self.driver = driver
        self.create_task_button = (By.CSS_SELECTOR, "a.button.primary")
        self.create_task_title = (By.ID, "ember282")
        self.task_name_input = (By.ID, "title")
        self.save_task_button = (By.CSS_SELECTOR, "#tasks-edit-flyout button.button.primary")
        self.tasks_list_container = (By.CSS_SELECTOR, "div.list-items.top")

    # ---------------- UI Actions ---------------- #

    def is_create_task_visible(self):
        return self.driver.find_element(*self.create_task_button).is_displayed()

    def open_create_task(self):
        self.driver.find_element(*self.create_task_button).click()

    def is_create_task_opened(self):
        return self.driver.find_element(*self.create_task_title).is_displayed()

    def fill_task_name(self, name):
        self.driver.find_element(*self.task_name_input).send_keys(name)

    def save_task(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.save_task_button)).click()

    # ---------------- Validations ---------------- #

    def is_task_in_list(self, task_name, timeout=10):
        """
        Wait until a task with the given name appears in the list.
        """
        wait = WebDriverWait(self.driver, timeout)
        try:
            wait.until(
                lambda d: any(
                    btn.text.strip() == task_name
                    for btn in d.find_elements(
                        By.CSS_SELECTOR,
                        "div.list-items.top button[aria-label='Edit task']"
                    )
                )
            )
            return True
        except:
            return False

    # ---------------- Complete Task ---------------- #

    def complete_task(self, task_name, timeout=10):
        """
        Marks the task matching task_name as completed.
        The visible circle element is clicked instead of the hidden checkbox.
        """
        wait = WebDriverWait(self.driver, timeout)

        wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "div.list-items.top div.list-item")
            )
        )

        task_items = self.driver.find_elements(
            By.CSS_SELECTOR, "div.list-items.top div.list-item"
        )

        for item in task_items:
            buttons = item.find_elements(
                By.CSS_SELECTOR, "button[aria-label='Edit task']"
            )

            if not buttons:
                continue

            button = buttons[0]

            if button.text.strip() == task_name:
                # Click the visible circle instead of the hidden checkbox
                circle = item.find_element(
                    By.CSS_SELECTOR, "label .checkable-circle"
                )
                circle.click()
                return True

        return False

    def is_task_completed(self, task_name, timeout=10):
        """
        Returns True if the task checkbox is selected.
        """
        wait = WebDriverWait(self.driver, timeout)

        wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "div.list-items.top div.list-item")
            )
        )

        task_items = self.driver.find_elements(
            By.CSS_SELECTOR, "div.list-items.top div.list-item"
        )

        for item in task_items:
            buttons = item.find_elements(
                By.CSS_SELECTOR, "button[aria-label='Edit task']"
            )

            if not buttons:
                continue

            btn = buttons[0]

            if btn.text.strip() == task_name:
                checkbox = item.find_element(
                    By.CSS_SELECTOR, "input[type='checkbox']"
                )
                return checkbox.is_selected()

        return False

    