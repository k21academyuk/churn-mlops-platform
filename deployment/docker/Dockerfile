FROM python:3.11-slim
WORKDIR /app

# Install Python deps first (this layer caches unless requirements.txt changes)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project in
COPY . .

# Default command: run the batch scorer. Override at `docker run` time to train instead.
CMD ["python", "src/pipelines/score.py"]
