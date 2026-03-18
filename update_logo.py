import os
import glob
import re

directory = r"c:\Users\DELL\Downloads\cezentech_website\templates"
html_files = glob.glob(os.path.join(directory, "*.html"))

for file_path in html_files:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Replace base64 image tag with static path
    new_content = re.sub(r'src="data:image/png;base64,[^"]+"', 'src="/static/logo.png"', content)
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(new_content)
print("done")
