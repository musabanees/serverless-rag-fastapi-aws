# Deploy OpenAI-Powered RAG App to AWS

## Introduction

This project is a **Retrieval-Augmented Generation (RAG)** application designed for high scalability and low cost on **AWS Serverless** infrastructure. It allows users to query their own PDF documents using a combination of a local vector database (**ChromaDB**) and **OpenAI's** cutting-edge language models.

By leveraging **AWS Lambda Function URLs**, this application provides a public API endpoint without the complexity or cost of a traditional API Gateway. The architecture is split into two phases: a synchronous API for immediate testing and an asynchronous worker pattern for production-grade, long-running AI generations.

---

## Brief Architecture

The application is built using a "Producer-Consumer" pattern to handle the potential latency of LLM responses.

* **API Lambda (FastAPI):** Acts as the entry point. It receives a user query, generates a unique ID, stores the initial request in **DynamoDB**, and triggers the Worker.
* **Worker Lambda:** The "brain" of the operation. It performs the similarity search against the **ChromaDB** index (bundled within the Docker image) and sends the context to **OpenAI** (GPT-4o-mini).
* **DynamoDB:** Acts as the state manager, storing the query, the retrieved sources, and the final AI-generated response.
* **ChromaDB:** A vector database embedded inside the Lambda's Docker container, providing fast, local document retrieval.

---

## Getting Started

### 1. Prerequisites

* **AWS CLI** configured with appropriate permissions.
* **Docker Desktop** installed and running (required for building the Lambda images).
* **Node.js & CDK** installed (`npm install -g aws-cdk`).
* **OpenAI API Key** with available credits.

### 2. Local Environment Setup

Before deploying, set your OpenAI credentials in your terminal. This allows the CDK to pass these values to the AWS Lambda environment during the build process.

```bash
# Set your OpenAI API Key
export OPENAI_API_KEY='sk-xxxx'

# Set your preferred models
export OPENAI_MODEL='gpt-4o-mini'
export OPENAI_EMBEDDING_MODEL='text-embedding-3-small'

```

### 3. Build the Vector Database

Place your source PDFs in `image/src/data/source/`. Then, populate the local ChromaDB index:

```bash
# Install Python dependencies
pip install -r image/requirements.txt

# Create the vector database
# Use "--reset" to clear an existing database
python populate_database.py --reset

```

### 4. Local Testing

You can run the FastAPI server locally to test the logic before pushing to AWS:

```bash
# Navigate to the source directory
cd image/src

# Start the server
python app_api_handler.py

```

Visit `http://localhost:8000/docs` to interact with the API via Swagger UI.

---

## Deployment to AWS

The infrastructure is managed via **AWS CDK**. Ensure your environment is bootstrapped for your target region (e.g., `eu-west-2` or `us-east-1`).

### Step 1: Install CDK Dependencies

```bash
cd rag-cdk-infra
npm install

```

### Step 2: Deploy

This command builds the Docker image, pushes it to ECR, and provisions the Lambda functions and DynamoDB table.

```bash
npx cdk deploy

```

### Step 3: Accessing the API

Once the deployment is complete, the terminal will output a `FunctionUrl`. You can test your live RAG app using `curl`:

```bash
curl -X 'POST' \
  'https://<YOUR_LAMBDA_URL>.lambda-url.<REGION>.on.aws/submit_query' \
  -H 'Content-Type: application/json' \
  -d '{ "query_text": "What is the price of a landing page?" }'

```

---

## Project Structure

* `image/src/rag_app/`: Core RAG logic (ChromaDB & OpenAI integration).
* `image/src/app_api_handler.py`: FastAPI entry point.
* `image/src/app_work_handler.py`: Background worker logic.
* `rag-cdk-infra/`: Infrastructure as Code (AWS CDK in TypeScript).
