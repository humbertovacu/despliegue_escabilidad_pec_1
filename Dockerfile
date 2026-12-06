# Use the official Python image as the base image
FROM python:3.12.16-slim

# Set environment variable to ensure Python output is not buffered
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Copy the Python script into the container at /app
COPY count_to_ten.py /app

# Run the Python script when the container starts
CMD ["python", "count_to_ten.py"]