import os
import re

html_files = [
    "c:/Users/DELL/Downloads/cezentech_website/templates/index.html",
    "c:/Users/DELL/Downloads/cezentech_website/templates/about.html",
    "c:/Users/DELL/Downloads/cezentech_website/templates/solutions.html",
    "c:/Users/DELL/Downloads/cezentech_website/templates/sales_oem.html",
    "c:/Users/DELL/Downloads/cezentech_website/templates/contact.html"
]

patterns = [
    (r'href="#"([^>]*>About(?: Us)?<)', r'href="/about"\1'),
    (r'href="#"([^>]*>(?:Our )?Solutions<)', r'href="/solutions"\1'),
    (r'href="#"([^>]*>Sales<)', r'href="/sales-oem"\1'),
    (r'href="#"([^>]*>OEM(?: Partnership)?<)', r'href="/sales-oem"\1'),
    (r'href="#"([^>]*>Contact(?: Us)?<)', r'href="/contact"\1'),
    (r'href="#"([^>]*>Home<)', r'href="/"\1')
]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    for pattern, replacement in patterns:
        content = re.sub(pattern, replacement, content)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
    
print("Updated links in all files")
