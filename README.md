# ESG Report Copilot

An AI-powered assistant that automatically fills ESG (Environmental, Social, and Governance) assessment forms using semantic search and GPT-based answer generation.

---

## Overview

This copilot system helps companies complete ESG questionnaires by:

- Performing semantic search on company data to find relevant information
- Using OpenAI GPT to generate contextually appropriate answers
- Supporting multiple question types (boolean, text, multiple choice, dropdown)
- Exposing functionality via a Flask REST API

---

## Project Structure

```
copilot/
├── Copilot/
│   ├── __pycache__/
│   ├── config.ini              # Configuration file (API keys, model settings)
│   ├── rw_copilot.py           # Main copilot orchestration
│   └── semantic_search.py      # Semantic search and GPT integration
├── main.py                     # Flask API server
├── temp.py                     # Sample assessment JSON
└── venv/                       # Virtual environment
```

---

## How It Works

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  ESG Assessment │────▶│  Semantic Search │────▶│   OpenAI GPT    │
│      JSON       │     │  (TF Hub + KNN)  │     │  Answer Gen     │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                                                          │
                                                          ▼
                                                 ┌─────────────────┐
                                                 │  Filled Answers │
                                                 │      JSON       │
                                                 └─────────────────┘
```

1. **Input** — Receives ESG questionnaire in JSON format
2. **Semantic Search** — Finds relevant company data using TensorFlow Hub embeddings
3. **Answer Generation** — GPT generates answers based on retrieved context
4. **Output** — Returns completed assessment with answers

---

## Supported Question Types

| Type | Description | Example Response |
|------|-------------|------------------|
| `boolean` | Yes/No questions | `true` / `false` |
| `text` | Open-ended or numeric | `"42"`, `"Description..."` |
| `radiogroup` | Single choice from options | Selected option |
| `dropdown` | Single choice from dropdown | Selected option |

---

## Tech Stack

- **Flask** — REST API framework
- **OpenAI GPT** — Answer generation
- **TensorFlow Hub** — Sentence embeddings for semantic search
- **scikit-learn** — Nearest neighbors for similarity matching
- **pandas** — Data handling

---

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd copilot

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install flask openai tensorflow tensorflow-hub pandas scikit-learn
```

---

## Configuration

Create `Copilot/config.ini`:

```ini
[OpenAI]
api_key = your-openai-api-key

[SemanticSearch]
model_dir = models/
model_name = default
em_url = https://tfhub.dev/google/universal-sentence-encoder/4
que_loc = data/questions.csv
gptModel = gpt-3.5-turbo
```

---

## Usage

### Run the API Server

```bash
python main.py
```

### API Endpoint

**POST** `/ai-services/copilot_svc`

**Request Body:**
```json
{
  "title": "Electricity",
  "pages": [{
    "name": "page1",
    "elements": [
      {
        "type": "text",
        "name": "fossil",
        "title": "Percentage of fossil sources in total energy consumption?"
      },
      {
        "type": "boolean",
        "name": "question1",
        "title": "Does the company use fossil fuels?"
      }
    ]
  }]
}
```

**Response:**
```json
[
  {"fossil": "35"},
  {"question1": true}
]
```

### Direct Usage

```python
from Copilot.rw_copilot import rwCopilot

copilot = rwCopilot()
copilot.load()
answers = copilot.processJson(assessment_json)
```

---

## Data Requirements

Prepare a CSV file with company data for semantic search:

| Column | Description |
|--------|-------------|
| Column 1 | ID |
| Column 2 | Question/Information |
| Column 3 | Category |
| Column 4 | Value/Answer |

---

## Example Assessment

See `temp.py` for a sample ESG electricity assessment with various question types.

---

## License

This project is for internal use and educational purposes.
