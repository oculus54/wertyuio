🛡️ Agentic AI Code Vulnerability Analyzer

An intelligent, lightweight web application that acts as your personal Application Security Engineer. Powered by a Python Flask backend and Google's Gemini API, this tool analyzes your code snippets to detect security vulnerabilities, bugs, and anti-patterns in real-time.

✨ Features
- AI-Powered Analysis: Leverages the speed and accuracy of Gemini to act as an agentic security reviewer.
- Multi-Language Support: Paste code in Python, C, C++, Java, JavaScript, and more.
- Detailed Reporting: Identifies the vulnerability, assigns a severity level, explains the risk, and provides remediation steps.
- Simple Web Interface: Clean, browser-based UI for pasting code and reading analysis.
- Containerized: Fully Dockerized for seamless deployment.

📋 Prerequisites
- A free Google AI Studio API Key (https://aistudio.google.com/)
- For local execution: Python 3.8+ installed.
- For Docker execution: Docker installed and running.

🚀 How to Run Locally

1. Clone the repository:
   git clone https://github.com/yourusername/your-repo-name.git
   cd your-repo-name

2. Create a Virtual Environment:
   On Windows:
   python -m venv venv
   venv\Scripts\activate
   
   On Mac/Linux:
   python3 -m venv venv
   source venv/bin/activate

3. Install Dependencies:
   pip install -r requirements.txt

4. Set up your Environment Variable:
   Create a file named .env in the root directory and add your API key:
   GEMINI_API_KEY=your_actual_api_key_here

5. Start the Application:
   python app.py

6. Open in Browser:
   Navigate to http://localhost:5000

How to Run using Docker

1. Build the Docker Image:
   docker build -t vuln-analyzer .

2. Run the Docker Container:
   docker run -p 5000:5000 --env-file .env vuln-analyzer

3. Open in Browser:
   Navigate to http://localhost:5000