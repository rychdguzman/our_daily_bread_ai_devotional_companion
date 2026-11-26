from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

class WebScrape:
    def __init__(self) -> None:
        self.devotion = []
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 10)

        self.get_daily_devotion()

    def get_daily_devotion(self):
        self.driver.get("https://www.odbm.org/en/")

        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='devotional-category']"))).click()

        paragraphs = self.wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.pt-8.flex.flex-col.space-y-4.border-t p")))
        print(len(paragraphs))
        devotion = paragraphs[0:3]
        self.devotion = [ item.text for item in devotion]
        self.driver.quit()