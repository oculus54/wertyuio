import os
from flask import Flask, request, jsonify, render_template_string
import google.generativeai as genai
from dotenv import load_dotenv

# Load the variables from the .env file into the app's local memory
load_dotenv()

app = Flask(__name__)

# 1. Configure the API using the key loaded from .env
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable not set. Please check your .env file.")

genai.configure(api_key=api_key)

# 2. Initialize the agent 
model = genai.GenerativeModel('gemini-2.5-flash')

# 3. Define the Agent's behavior
AGENT_PROMPT = """
You are an expert Application Security Engineer and code reviewer.
Your task is to analyze the following code snippet for security vulnerabilities, bugs, and anti-patterns.

Format your response exactly as follows:
- **Vulnerability**: [Name of the issue]
- **Severity**: [Low, Medium, High, Critical]
- **Description**: [Brief explanation of the risk]
- **Remediation**: [How to fix it, including a brief code snippet if applicable]

If the code is completely secure, explicitly state that no vulnerabilities were found.

Code to analyze:
"""

# 4. A simple HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Vulnerability Analyzer</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f4f4f9; }
        textarea { width: 100%; height: 200px; font-family: monospace; margin-bottom: 10px; padding: 10px; }
        button { padding: 10px 20px; background-color: #007bff; color: white; border: none; cursor: pointer; border-radius: 5px; }
        button:hover { background-color: #0056b3; }
        pre { background: #2d2d2d; color: #f8f8f2; padding: 15px; white-space: pre-wrap; word-wrap: break-word; border-radius: 5px; }
    </style>
</head>
<body>
    <h2>Agentic AI Code Vulnerability Analyzer</h2>
    <textarea id="code" placeholder="Paste your Python, C, C++, or Java code here..."></textarea><br>
    <button onclick="analyzeCode()">Analyze Code</button>
    <h3>Agent Analysis:</h3>
    <pre id="result">Awaiting input...</pre>

    <script>
        async function analyzeCode() {
            const code = document.getElementById('code').value;
            if (!code.trim()) return;
            
            document.getElementById('result').innerText = "Analyzing... (this may take a few seconds)";
            
            try {
                const response = await fetch('/api/analyze', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ code: code })
                });
                
                const data = await response.json();
                if (data.error) {
                    document.getElementById('result').innerText = "Error: " + data.error;
                } else {
                    document.getElementById('result').innerText = data.analysis;
                }
            } catch (err) {
                document.getElementById('result').innerText = "Failed to connect to the API.";
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.json
    code = data.get('code', '').strip()
    
    if not code:
        return jsonify({'error': 'No code provided.'}), 400
        
    try:
        full_prompt = f"{AGENT_PROMPT}\n\n{code}"
        response = model.generate_content(full_prompt)
        return jsonify({'analysis': response.text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True, port=5000)