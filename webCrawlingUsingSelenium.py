from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ---------------------------
# Initialize browser
# ---------------------------
driver = webdriver.Chrome()
driver.get("https://redbus.in")

# ---------------------------
# Wait until page loads (wait for <body> to be present)
# ---------------------------
WebDriverWait(driver, 20).until(
    EC.presence_of_element_located((By.TAG_NAME, "body"))
)

# ---------------------------
# XPath to get all elements that have text or icons/images
# ---------------------------
xpath_query = """
    .//*[normalize-space(text()) and not(*)]
    | .//input
    | .//a
    | .//img
    | .//i
    | .//svg
    | .//picture
    | .//canvas
    | .//video
    | .//link[@rel='icon']
    | .//use
"""

# Search from the document root
elements = driver.find_elements(By.XPATH, xpath_query)

# Filter only displayed elements
visible_elements = [el for el in elements if el.is_displayed()]

# ---------------------------
# Print results
# ---------------------------
print("Total visible elements found:", len(visible_elements))

for idx, el in enumerate(visible_elements, 1):
    try:
        print(f"\n[{idx}] {el.tag_name}")
        print(el.get_attribute("outerHTML"))
    except:
        continue

driver.quit()
