from flask import Flask, render_template, request, redirect, url_for
import csv
import logging
from jinja2 import TemplateNotFound
import os

app = Flask(__name__)
print(__name__)

@app.route("/")
@app.route("/index.html")
def home():
    return render_template("index.html")

@app.route("/book.html")
def book_page():
    return render_template("book.html")

@app.route("/pass.html")
def pass_page():
    return render_template("pass.html")

@app.route("/portfo.html")
def portfo_page():
    return render_template("portfo.html")

@app.route("/prime-pet.html")
def prime_pet_page():
    return render_template("prime-pet.html")

@app.route("/thank.html")
def thank_you():
    sender_name = request.args.get('sender_name')
    return render_template('thank.html', sender_name=sender_name)

@app.route('/submit_form', methods=['POST'])
def submit_form():
    data = request.form.to_dict()
    try:
        write_to_csv(data)
        # Redirect to thank page with sender_name as query param
        return redirect(url_for('thank_you', sender_name=data.get("name")))
    except Exception as e:
        logging.error(f"Error saving form data: {e}")
        return 'Did not save to database.'

def write_to_csv(data):
    file_exists = os.path.isfile('database2.csv')
    with open('database2.csv', mode='a', newline='', encoding='utf-8') as database2:
        csv_writer = csv.writer(database2, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)

        if not file_exists:
            csv_writer.writerow(["name", "email", "subject", "message"])

        csv_writer.writerow([data.get("name"), data["email"], data["subject"], data["message"]])

@app.route("/<string:page_name>")
def html_page(page_name):
    try:
        return render_template(page_name)
    except TemplateNotFound:
        return "Page not found", 404

if __name__ == "__main__":
    app.run(debug=True)
