from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/solutions')
def solutions():
    return render_template('solutions.html')

@app.route('/sales-oem')
def sales_oem():
    return render_template('sales_oem.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/educate')
def educate():
    return render_template('educate.html')

if __name__ == '__main__':
    app.run(debug=True)
