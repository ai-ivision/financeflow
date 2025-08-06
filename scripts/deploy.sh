#!/bin/bash

# Deployment script for Financial Dashboard
set -e

echo "🚀 Deploying Financial Dashboard..."

# Check if required files exist
required_files=("src/main.py" "requirements.txt" ".env.example")
for file in "${required_files[@]}"; do
    if [ ! -f "$file" ]; then
        echo "❌ Required file $file not found"
        exit 1
    fi
done

# Run tests before deployment
echo "🧪 Running tests..."
pytest tests/ -v

if [ $? -ne 0 ]; then
    echo "❌ Tests failed. Deployment aborted."
    exit 1
fi

# Check code quality
echo "🔍 Checking code quality..."
flake8 src/ --max-line-length=88 --extend-ignore=E203,W503

if [ $? -ne 0 ]; then
    echo "❌ Code quality checks failed. Please fix issues."
    exit 1
fi

# Build Docker image
echo "🐳 Building Docker image..."
docker build -t financial-dashboard:latest .

if [ $? -ne 0 ]; then
    echo "❌ Docker build failed"
    exit 1
fi

# Test Docker container
echo "🧪 Testing Docker container..."
docker run -d -p 8501:8501 --name test-dashboard financial-dashboard:latest
sleep 30

# Check if container is running
if ! curl -f http://localhost:8501/_stcore/health; then
    echo "❌ Docker container health check failed"
    docker stop test-dashboard
    docker rm test-dashboard
    exit 1
fi

echo "✅ Docker container test passed"
docker stop test-dashboard
docker rm test-dashboard

# Tag for production (if needed)
if [ "$1" = "production" ]; then
    echo "🏷️  Tagging for production..."
    docker tag financial-dashboard:latest financial-dashboard:production
fi

echo "✅ Deployment ready!"
echo "🐳 To run: docker run -p 8501:8501 financial-dashboard:latest"
