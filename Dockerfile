# Use a slim Python 3.10 base image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy all files into the container
COPY . .

# Install dependencies
RUN pip3 install --no-cache-dir -r requirements.txt

# Expose port 7860 (required by Hugging Face Spaces)
EXPOSE 7860

# Launch the Flask app via Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:7860", "app:app"]
