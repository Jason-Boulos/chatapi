# Start from a Python image — like getting a fresh computer with Python already installed
FROM python:3.12-slim

# Set the working directory inside the container
# Everything after this happens inside /code
WORKDIR /code

# Copy JUST the requirements first (we'll create this file next)
# Docker caches this step — if requirements don't change, it skips reinstalling
COPY requirements.txt .

# Install the Python packages
RUN pip install --no-cache-dir -r requirements.txt

# Now copy your actual code into the container
COPY ./app ./app

# Tell Docker this container listens on port 8000
EXPOSE 8000

# The command to run when the container starts
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]