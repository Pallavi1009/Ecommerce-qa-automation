
# Use Python as the base image
FROM python:3.12-slim

# Set working directory inside the container
WORKDIR /app

# Install system dependencies required by Playwright
RUN apt-get update && apt-get install -y \
    curl \
    libatomic1 \
    && rm -rf /var/lib/apt/lists/*


# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright Chromium browser and dependencies
RUN python -m playwright install --with-deps chromium

# Copy project files into the container
COPY . .

# Run the automation tests
CMD ["python", "-m", "pytest"]
