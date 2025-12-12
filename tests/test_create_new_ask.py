import datetime
from utils.driver_factory import create_driver
from pages.login_page import LoginPage
from pages.calendar_page import CalendarPage
from pages.tasks_page import TasksPage
from config import credentials
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_create_and_complete_task():
    driver = create_driver()

    # Login
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(credentials.EMAIL, credentials.PASSWORD)

    # Wait for the calendar page
    calendar_page = CalendarPage(driver)
    wait = WebDriverWait(driver, 20)
    wait.until(EC.visibility_of_element_located(calendar_page.calendar_container))

    # Go to Tasks page
    calendar_page.go_to_tasks()

    tasks_page = TasksPage(driver)
    wait.until(EC.visibility_of_element_located(tasks_page.create_task_button))
    assert tasks_page.is_create_task_visible(), "Create Task button is not visible"

    # Open Create Task modal
    tasks_page.open_create_task()
    wait.until(EC.visibility_of_element_located(tasks_page.create_task_title))
    assert tasks_page.is_create_task_opened(), "Create Task modal did not open"

    # Create a unique task
    task_name = f"Test Task {datetime.datetime.now().strftime('%Y%m%d%H%M%S')}"
    tasks_page.fill_task_name(task_name)
    tasks_page.save_task()

    # Verify task appears
    assert tasks_page.is_task_in_list(task_name), f"Task '{task_name}' did not appear in the list"

    # Complete the task
    assert tasks_page.complete_task(task_name), f"Could not complete task '{task_name}'"

    # Verify completed
    assert tasks_page.is_task_completed(task_name), f"Task '{task_name}' was not marked as completed"

    driver.quit()
