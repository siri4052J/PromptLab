# PromptLab — AI Prompt Engineering & Evaluation Studio

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLM-orange)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Version](https://img.shields.io/badge/Version-1.1-blue)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## Overview

PromptLab is an AI-powered prompt engineering and evaluation
workspace designed to generate, optimize, compare and evaluate
prompts using large language models.

It combines structured prompt engineering, automated response
evaluation and performance analytics into a unified interface.

## Key Features

- AI-powered prompt generation and optimization
- Zero-shot and few-shot prompting techniques
- Structured role-based prompt engineering
- Original vs. optimized response comparison
- LLM-as-a-judge evaluation
- Clarity, correctness, completeness and relevance scoring
- Token consumption and response latency tracking
- Persistent experiment history using SQLite
- JSON export for further analysis

## Application Screenshots

### Prompt Engineering Studio

![Prompt Studio](screenshots/prompt-studio.png)

### Evaluation Dashboard

![Evaluation](screenshots/evaluation.png)

### Experiment History

![History](screenshots/history.png)

## System Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Streamlit Interface]
    B --> C[Prompt Engineering Engine]
    C --> D[Groq LLM API]
    D --> E[Original and Optimized Responses]
    E --> F[AI Evaluation Engine]
    F --> G[Quality and Performance Metrics]
    G --> H[Evaluation Dashboard]
    G --> I[(SQLite Database)]
    I --> J[History and JSON Export]
```

## Sample Benchmark

The following results were observed during a sample binary
search prompt comparison using PromptLab v1.1.

| Metric | Result |
|---|---:|
| Token consumption reduction | 28.5% |
| Response latency reduction | 32.4% |
| Original response quality | 10/10 |
| Optimized response quality | 9.5/10 |

These results represent a single experiment and are not
guaranteed across models or prompts. Quality scores are
AI-generated estimates. Latency and token metrics cover
answer generation rather than the entire evaluation pipeline.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| AI Inference | Groq API |
| Database | SQLite |
| Testing | Python unittest |
| Version Control | Git and GitHub |

## Installation

Clone the repository:

```bash
git clone https://github.com/siri4052J/PromptLab.git
cd PromptLab
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables:

```bash
cp .env.example .env
```

Add your Groq API key to the `.env` file:

```env
GROQ_API_KEY=your_api_key_here
GROQ_MODEL=openai/gpt-oss-20b
```

Obtain an API key from https://console.groq.com/

## Run the Application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Testing

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

## Project Structure

```text
PromptLab/
├── app.py
├── ai_engine.py
├── database.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── .streamlit/
├── screenshots/
└── tests/
```

## Security

API credentials are managed through environment variables.
Local credentials, virtual environments and experiment
databases are excluded from version control.

## Future Enhancements

- Multi-model benchmarking
- Custom evaluation rubrics
- Batch prompt evaluation
- Prompt version management
- Advanced experiment analytics

## Author

Developed by Shreyansh.

GitHub: https://github.com/siri4052J

