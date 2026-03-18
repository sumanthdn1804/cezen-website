import os
import glob

directory = r"c:\Users\DELL\Downloads\cezentech_website\templates"
html_files = glob.glob(os.path.join(directory, "*.html"))

target_string = '<a class="text-slate-600 dark:text-slate-300 hover:text-primary dark:hover:text-primary text-sm font-medium transition-colors" href="/contact">Contact Us</a>'
new_link = '<a class="text-slate-600 dark:text-slate-300 hover:text-primary dark:hover:text-primary text-sm font-medium transition-colors" href="/educate">Educate</a>\n'

for file_path in html_files:
    if os.path.basename(file_path) == "educate.html":
        continue
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    if new_link in content:
        new_content = content.replace(new_link, "")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)
print("done")

