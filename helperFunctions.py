from selenium import webdriver
from selenium.webdriver.common.by import By
from lxml import html

# ----------------------------------------------------------
# Generate XPath from lxml Element (your priority rules)
# ----------------------------------------------------------
def generate_xpath_from_lxml(outer_html):

    tree = html.fromstring(outer_html)

# Get the root element inside parsed HTML
    el = tree

    tag = el.tag

    # Priority 1: id
    el_id = el.get("id")
    if el_id:
        return f"//*[@id='{el_id}']"

    # Priority 2: name
    name = el.get("name")
    if name:
        return f"//{tag}[@name='{name}']"

    # Priority 3: aria-label
    aria = el.get("aria-label")
    if aria:
        return f"//{tag}[@aria-label='{aria}']"

    # Priority 4: class – only take the first class token
    class_attr = el.get("class")
    if class_attr:
        first_class = class_attr.split()[0]
        return f"//{tag}[contains(@class,'{first_class}')]"

    # Priority 5: structural fallback: tag[index]
    parent = el.getparent()
    if parent is None:
        return f"//{tag}"

    siblings = [c for c in parent if c.tag == tag]
    index = siblings.index(el) + 1
    return f"//{tag}[{index}]"


# ----------------------------------------------------------
# Selenium + lxml usage
# ----------------------------------------------------------


def get_direct_text(outer_html):
    """
    Returns only the element's own text, excluding children's text.
    Works by parsing outerHTML with lxml and removing child text nodes.
    """
    

    # Parse with lxml
    tree = html.fromstring(outer_html)

    # Full text of the element
    direct_text = tree.text_content() or ""

    # Remove all child text content
    for child in tree:
        child_txt = child.text_content()
        if child_txt:
            direct_text = direct_text.replace(child_txt, "")

    return direct_text.strip()



# Parse using lxml
# tree = html.fromstring(outer_html)

# Get the root element inside parsed HTML
# lxml_element = tree

# # Generate XPath
# xpath_result = generate_xpath_from_lxml(lxml_element)

# print("Generated XPath:", xpath_result)

# driver.quit()
