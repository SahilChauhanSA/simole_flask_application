from flask import Flask, jsonify, render_template, send_file
import json
from flask import request
import io

app = Flask(__name__)

# Sample internship data
internships = [
    {
        "id": 1,
        "title": "Python Developer Intern",
        "company": "WeInterns",
        "location": "Remote",
        "stipend": "₹2,000 / month",
        "duration": "3 Months"
    },
    {
        "id": 2,
        "title": "UI/UX Designer Intern",
        "company": "DesignHub Studio",
        "location": "Ahmedabad",
        "stipend": "₹6,000 / month",
        "duration": "2 Months"
    },
    {
        "id": 3,
        "title": "Web Development Intern",
        "company": "WeInterns",
        "location": "Mumbai",
        "stipend": "₹2,000 / month",
        "duration": "3 Months"
    }
]


# API endpoint with filtering
@app.route("/api/internships")
def get_internships():

    # Get filters from query params
    location = request.args.get("location")
    title = request.args.get("title")
    company = request.args.get("company")

    filtered_data = internships

    # Filtering logic
    if location:
        filtered_data = [i for i in filtered_data if i["location"].lower() == location.lower()]

    if title:
        filtered_data = [i for i in filtered_data if title.lower() in i["title"].lower()]

    if company:
        filtered_data = [i for i in filtered_data if company.lower() in i["company"].lower()]

    return jsonify(filtered_data)


# DOWNLOAD JSON FILE ENDPOINT
@app.route("/download/internships")
def download_internship_json():
    # Convert Python list → JSON string
    json_data = json.dumps(internships, indent=4)

    # Wrap data in memory buffer so no file is stored on disk
    buffer = io.BytesIO()
    buffer.write(json_data.encode())
    buffer.seek(0)

    # Send as downloadable file
    return send_file(
        buffer,
        mimetype="application/json",
        as_attachment=True,
        download_name="internships.json"
    )


# User interface Frontend Page
@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
