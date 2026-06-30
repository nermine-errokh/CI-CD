# Start from an official Python image (like a pre-configured Linux machine)
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file first (this is a Docker optimization trick)
COPY requirements.txt .

# Install dependencies inside the container
RUN pip install -r requirements.txt

# Copy the rest of your code into the container
COPY . .

# Tell Docker which port the app uses
EXPOSE 5000

# The command to start the app when the container runs
CMD ["python", "app.py"]