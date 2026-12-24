from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>AWS DevOps Mini Project by VENKAT</h1>
    <h2>Application Running Successfully - CI/CD Deployment Test #2!</h2>
    <p>Deployment using Docker, Jenkins and AWS EC2.</p>

    <h1>🚀 LET'S BEGIN THE SHOW 🚀</h1>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)