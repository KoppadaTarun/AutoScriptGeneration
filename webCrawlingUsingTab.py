from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helperFunctions import generate_xpath_from_lxml, get_direct_text
from lxml import html
import json
import time


# ---------------------------
# Initialize browser
# ---------------------------
driver = webdriver.Chrome()
driver.get("https://redbus.in")

# ---------------------------
# Wait until page loads (wait for <body>)
# ---------------------------
WebDriverWait(driver, 20).until(
    EC.presence_of_element_located((By.TAG_NAME, "body"))
)

time.sleep(2)

body = driver.find_element(By.TAG_NAME, "body")
body.click()
time.sleep(0.5)

# JSON storage
data = {}
element_count = 1

# ---------------------------
# LOOP THROUGH TAB FOCUS
# ---------------------------
while(True):
    # Press TAB
    webdriver.ActionChains(driver).send_keys(Keys.TAB).perform()
    time.sleep(0.5)

    # Get focused element
    active = driver.execute_script("return document.activeElement;")

    if not active:
        continue

    # if active.tag_name == 'body':
    #     continue

    # Get outerHTML
    outer_html = active.get_attribute("outerHTML")

    text = get_direct_text(outer_html)

    # ---------------------------
    # Generate XPath using lxml
    # ---------------------------
    try:
        xpath = generate_xpath_from_lxml(outer_html)
    except Exception as e:
        xpath = f"FAILED: {e}"

    # ---------------------------
    # Collect child outerHTML list
    # ---------------------------
    children = active.find_elements(By.XPATH, "./*")
    children_html_list = []

    for child in children:
        try:
            children_html_list.append(child.get_attribute("outerHTML"))
        except:
            pass

    # ---------------------------
    # Save to JSON structure
    # ---------------------------
    key = f"element{element_count}"

    data[key] = {
        "tag": active.tag_name,
        "text": text,
        "xpath": xpath,
        "outer_html": outer_html,
        "children": children_html_list
    }

    element_count += 1

    

# ---------------------------
# WRITE TO JSON FILE
# ---------------------------
with open("elements_output.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("\n✔ JSON saved as elements_output.json")

driver.quit()
