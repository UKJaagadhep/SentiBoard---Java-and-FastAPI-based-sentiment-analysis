# SentiBoard

<div align="center">

**A Java-powered sentiment dashboard backed by a FastAPI and ONNX Runtime inference service.**

![Java](https://img.shields.io/badge/Java-17+-ED8B00?logo=openjdk&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![ONNX](https://img.shields.io/badge/ONNX_Runtime-CPU-005CED?logo=onnx&logoColor=white)

</div>

SentiBoard lets users submit feedback through an interactive Java command-line dashboard and receive an immediate `positive` or `negative` sentiment prediction.

The project combines a Java 17+ client, a FastAPI REST API, and a quantized DistilBERT ONNX model to deliver a complete local sentiment-analysis workflow.

---

## Why SentiBoard

- Analyze individual feedback entries or entire CSV files
- Use a bundled ONNX model for local CPU inference
- Track feedback history and sentiment trends
- Export reports in CSV, TXT, or JSON format
- Register and manage local CLI users
- Explore the API through Swagger or ReDoc

---

## Architecture

```text
Java CLI
   |
   | HTTP POST /analyze
   v
FastAPI
   |
   | ONNX Runtime
   v
xtremedistill_quantized.onnx
```

The Java client collects feedback and sends each text value to the FastAPI service. The service tokenizes the text, runs the bundled ONNX model, and returns the predicted emotion.

---

## Project Structure

```text
SentiBoard/
├── fastapi/
│   ├── main.py
│   ├── api/
│   │   ├── api.py
│   │   └── endpoints/
│   │       ├── detect.py
│   │       └── test.py
│   └── core/
│       ├── logic/
│       │   └── inference_onnx.py
│       └── schemas/
│           ├── input.py
│           └── output.py
├── java_app/
│   └── new/
│       ├── SentimentClient.java
│       ├── SentimentService.java
│       ├── FeedbackManager.java
│       ├── FeedbackRepository.java
│       ├── ReportExporter.java
│       ├── Feedback.java
│       ├── UserManager.java
│       ├── users_db.csv
│       ├── feedback_db.json
│       └── sample.csv
├── xtremedistill_quantized.onnx
└── Sentiment_Analysis_with_Transfer_Learning_and_ONNX (2).ipynb
```

---

## Features

### Java Dashboard

- Interactive login and registration
- Manual feedback entry
- CSV feedback batch upload
- Sentiment report history
- Sentiment trend counts
- CSV, TXT, and JSON report exports

### FastAPI Service

- REST endpoint for sentiment analysis
- Pydantic request and response schemas
- Swagger UI and ReDoc documentation
- CPU-based ONNX Runtime inference

---

## Requirements

- Python 3.9 or newer
- Java 17 or newer
- Internet access for the first tokenizer download

---

## Getting Started

### 1. Start the Sentiment API

Create a virtual environment:

**Linux/macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install fastapi uvicorn onnxruntime transformers numpy
```

Start the API:

```bash
cd fastapi
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

### 2. Run the Java Dashboard

Open another terminal and compile the application:

```bash
cd java_app/new
javac *.java
java SentimentClient
```

Keep the FastAPI server running while using the Java dashboard.

### 3. Log In

Use the seeded account:

```text
Username: admin
Password: admin123
```

A new account can also be registered from the login menu.

---

## Java Dashboard

After login, the dashboard offers:

| Option | Description |
| --- | --- |
| 1 | Upload feedback from a CSV file |
| 2 | Enter feedback manually |
| 3 | View the feedback and sentiment history |
| 4 | View sentiment trend totals |
| 5 | Export reports as CSV, TXT, or JSON |
| 6 | Logout |

To try batch analysis, run the dashboard from `java_app/new` and enter:

```text
sample.csv
```

when prompted for a CSV file path.

---

## API Reference

### Test the API

```bash
curl http://127.0.0.1:8000/test
```

### Analyze Sentiment

**Endpoint**

```http
POST /analyze
```

**Request**

```json
{
  "text": "The interface is easy to use."
}
```

**Response**

```json
{
  "emotion": "positive"
}
```

**Example**

```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text":"The interface is easy to use."}'
```

---

## How It Works

1. The Java client sends feedback text to `/analyze`.
2. FastAPI validates the text with a Pydantic schema.
3. `BertTokenizerFast` converts the text into model input tensors.
4. ONNX Runtime processes the tensors with `xtremedistill_quantized.onnx`.
5. The model logits determine whether the result is `positive` or `negative`.
6. Java stores the result and adds it to the local report history.

---

## Model

The repository includes the quantized ONNX model:

```text
xtremedistill_quantized.onnx
```

It is based on `microsoft/xtremedistil-l6-h256-uncased` and runs through ONNX Runtime's CPU execution provider.

The included Jupyter notebook contains the model transfer-learning and ONNX conversion workflow.
