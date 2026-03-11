from pathlib import Path
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
@pytest.fixture(scope="function")
def driver(request):
    project_root = Path(__file__).resolve().parent
    # safer username extraction
    username = "default_user"
    if hasattr(request.node, "callspec"):
        username = request.node.callspec.params.get("username", "default_user")
    download_dir = project_root / "downloads" / username
    download_dir.mkdir(parents=True, exist_ok=True)
    chrome_options = webdriver.ChromeOptions()
    prefs = {
        "download.default_directory": str(download_dir),
        "download.prompt_for_download": False,
        "plugins.always_open_pdf_externally": True
    }
    chrome_options.add_experimental_option("prefs", prefs)
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    driver.maximize_window()
    driver.get("https://bstackdemo.com")
    yield driver
    # Capture screenshot if test failed
    if request.node.rep_call.failed:
        screenshots_dir = project_root / "screenshots"
        screenshots_dir.mkdir(exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_name = f"{request.node.name}_{timestamp}.png"
        driver.save_screenshot(str(screenshots_dir / screenshot_name))
    driver.quit()
# Hook to get test result
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)