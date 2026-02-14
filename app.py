from flask import Flask, render_template, request
from scanner.sql_injection import sql_test
from scanner.xss import xss_test

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None

    if request.method == 'POST':
        url = request.form.get('url')

        # Basic validation
        if not url.startswith("http"):
            error = "Please enter a valid URL (starting with http or https)"
        else:
            result = {
                "SQL Injection": sql_test(url),
                "XSS": xss_test(url)
            }

    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)
