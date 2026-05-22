from flask import Flask, jsonify, send_from_directory
import os

app = Flask(__name__, static_folder='.')

PROFILE = {
    "name": "Vishal Kumar Sharma",
    "title": "Accountant and IT Support Executive",
    "bio": "Versatile accounting and IT support executive with a proven track record in financial management, compliance, and technical operations. Skilled at delivering accurate reporting, optimizing workflow efficiency, and supporting users across desktop and network environments.",
    "contact": {
        "email": "mrvishu785@outlook.com",
        "phone": "+91 9523390785",
        "location": "Barauli, Gopalganj, Bihar, India",
        "website": "https://www.instagram.com/mr_vishu785?utm_source=qr&igsh=bmkxNzFpNGNhemU="
    },
    "skills": [
        "Tally and Accounting Systems",
        "Advanced Excel and Data Analysis",
        "GST Compliance and Tax Planning",
        "Financial Reporting and Bookkeeping",
        "Accounting Software",
        "IT Support and Technical Troubleshooting",
        "Network Support",
        "System Administration",
        "Customer Service",
        "Inventory Management",
        "Client Communication"
    ],
    "social": {
        "linkedin": "https://www.linkedin.com/posts/vishal-kumar-sharma-58339822b_im-happy-to-share-that-ive-completed-my-ugcPost-7230991300416700416-nYBZ?utm_source=share&utm_medium=member_desktop&rcm=ACoAADmLJjMBEQZ-sL8f1jk9vaUUt60bK-FUW4k",
        "github": "https://github.com/mrvishu785",
        "instagram": "https://instagram.com/mr_vishu785"
    },
    "education": [
        {
            "degree": "Bachelor of Science (B.Sc)",
            "institution": "Baba Saheb Bhimrao Ambedkar University, Muzaffarpur",
            "year": "2024"
        },
        {
            "degree": "Higher Secondary (12th)",
            "institution": "Bihar Examination Board, Patna",
            "year": "2021"
        },
        {
            "degree": "Advanced Diploma in Computer Applications",
            "institution": "ICT Computer Institute, Barauli",
            "year": "2020"
        },
        {
            "degree": "Tally Course",
            "institution": "ICT Computer Institute, Barauli",
            "year": "2021"
        }
    ]
}

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/api/profile')
def get_profile():
    return jsonify(PROFILE)

@app.route('/<path:path>')
def static_file(path):
    if os.path.exists(path):
        return send_from_directory('.', path)
    return jsonify({"error": "Not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
