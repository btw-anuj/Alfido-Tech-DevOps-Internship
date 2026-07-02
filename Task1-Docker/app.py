from flask import Flask
from datetime import datetime
import socket
import platform

app = Flask(__name__)

@app.route("/")
def home():
    hostname = socket.gethostname()
    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps Internship - Task 1</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: linear-gradient(to right, #1e3c72, #2a5298);
                color: white;
                text-align: center;
                margin-top: 60px;
            }}
            .card {{
                width: 700px;
                margin: auto;
                background: rgba(255,255,255,0.1);
                padding: 30px;
                border-radius: 12px;
                box-shadow: 0px 5px 15px rgba(0,0,0,0.3);
            }}
            h1 {{
                color: #ffd700;
            }}
            table {{
                width: 100%;
                margin-top: 20px;
                border-collapse: collapse;
            }}
            td {{
                border: 1px solid white;
                padding: 10px;
            }}
        </style>
    </head>

    <body>

        <div class="card">

            <h1> DevOps Internship</h1>
            <h2>Task 1 - Dockerized Flask Web Application</h2>

            <table>
                <tr>
                    <td><b>Intern</b></td>
                    <td>Anuj Singh</td>
                </tr>

                <tr>
                    <td><b>Framework</b></td>
                    <td>Python Flask</td>
                </tr>

                <tr>
                    <td><b>Container</b></td>
                    <td>Docker</td>
                </tr>

                <tr>
                    <td><b>Operating System</b></td>
                    <td>{platform.system()}</td>
                </tr>

                <tr>
                    <td><b>Hostname</b></td>
                    <td>{hostname}</td>
                </tr>

                <tr>
                    <td><b>Current Time</b></td>
                    <td>{current_time}</td>
                </tr>

                <tr>
                    <td><b>Status</b></td>
                    <td>Application Running Successfully </td>
                </tr>

            </table>

        </div>

    </body>
    </html>
    """

@app.route("/health")
def health():
    return {
        "status": "healthy",
        "service": "Flask Docker App",
        "developer": "Anuj Singh"
    }, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
