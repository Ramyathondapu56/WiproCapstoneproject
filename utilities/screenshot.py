import os
from datetime import datetime
def capture_screenshot(driver, name):
    folder = "screenshots"
    if not os.path.exists(folder):
        os.makedirs(folder)
    file_name = f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    driver.save_screenshot(os.path.join(folder, file_name))