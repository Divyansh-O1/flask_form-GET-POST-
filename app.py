from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = "secret123"

submissions = []

@app.route('/')
def home():
    return render_template('index.html', submissions=submissions)

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'GET':
        name = request.args.get('name')
        email = request.args.get('email')

        if not name or not email:
            flash("All fields are required", "error")
            return redirect(url_for('home'))

        submissions.append({
            "name": name,
            "email": email,
            "method": "GET",
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        return redirect(url_for('home'))

    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')

        if not name or not email:
            flash("All fields are required", "error")
            return redirect(url_for('home'))

        submissions.append({
            "name": name,
            "email": email,
            "method": "POST",
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        flash("Form submitted successfully", "success")
        return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)