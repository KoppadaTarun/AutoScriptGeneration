from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from lxml import html
import time

def generate_xpath_from_outerhtml(outer_html: str):
    """
    Creates an XPath using lxml from an element's outerHTML.
    The XPath is unique within its parsed snippet.
    """
    tree = html.fromstring(outer_html)

    # get the root element (the actual element)
    root = tree

    def build_xpath(el):
        """
        Recursively build xpath like lxml does internally.
        """
        parent = el.getparent()
        if parent is None:
            return f"/{el.tag}"

        # Position among siblings of the same tag
        same_tag_siblings = [sib for sib in parent if sib.tag == el.tag]
        if len(same_tag_siblings) == 1:
            pos = ""
        else:
            pos = f"[{same_tag_siblings.index(el) + 1}]"

        return build_xpath(parent) + f"/{el.tag}{pos}"

    return build_xpath(root)


# ---------- MAIN SELENIUM FLOW ----------
driver = webdriver.Chrome()
driver.get("https://redbus.in")
time.sleep(2)

for i in range(40):
    # Press TAB
    webdriver.ActionChains(driver).send_keys(Keys.TAB).perform()
    time.sleep(0.2)

    # Get focused element
    active = driver.execute_script("return document.activeElement;")

    if not active:
        continue

    # Get outerHTML
    outer_html = active.get_attribute("outerHTML")

    # Parse with lxml to generate XPath
    try:
        xpath = generate_xpath_from_outerhtml(outer_html)
    except Exception as e:
        xpath = f"FAILED: {e}"

    print("\n====================")
    print(f"FOCUSED ELEMENT #{i+1}")
    print("Tag:", active.tag_name)
    print("Generated XPath:", xpath)
    print("====================\n")

driver.quit()
