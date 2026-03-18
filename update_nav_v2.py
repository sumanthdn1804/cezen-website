import os
import glob

directory = r"c:\Users\DELL\Downloads\cezentech_website\templates"
html_files = glob.glob(os.path.join(directory, "*.html"))

target_string = '<a class="text-slate-600 dark:text-slate-300 hover:text-primary dark:hover:text-primary text-sm font-medium transition-colors" href="/contact">Contact Us</a>'
new_link = '<a class="text-slate-600 dark:text-slate-300 hover:text-primary dark:hover:text-primary text-sm font-medium transition-colors" href="/educate">Educate</a>'

for file_path in html_files:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Check if target string exists and educate link is not already pointing to /educate
    if target_string in content and 'href="/educate"' not in content:
        # If there's an existing placeholder Educate link, replace it
        if 'href="#"' in content and '>Educate</a>' in content:
            content = content.replace('<a class="text-slate-600 dark:text-slate-300 hover:text-primary dark:hover:text-primary text-sm font-medium transition-colors" href="#">Educate</a>', new_link)
        else:
            content = content.replace(target_string, f"{new_link}\n{target_string}")
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
print("done")
