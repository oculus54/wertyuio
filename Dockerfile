# 1. Start with a lightweight version of Python
FROM python:3.11-slim

# 2. Set the working directory inside the container
WORKDIR /test

# 3. Copy the requirements file into the container
COPY requirements.txt .

# 4. Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of your application code into the container
COPY test.py .

# 6. Expose the port that Flask runs on
EXPOSE 5000

# 7. Define the command to run your app
CMD ["python", "test.py"]