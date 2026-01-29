# Public Infrastructure Sentiment Analysis System

A multi-agent AI system that analyzes public infrastructure projects from three key perspectives: Government Officials, Investors/Developers, and Local Communities. The system uses CrewAI to orchestrate specialized agents that gather data from multiple sources, perform sentiment analysis, and generate comprehensive reports with quantified risk scores and actionable insights.

Currently implements the **Government Officials Perspective** with four specialized agents: Regulatory Compliance Analyst, Budget & Fiscal Auditor, Public Service Analyst, and Political & Governance Analyst.

## Features

- 🏛️ **Government Perspective Analysis**: Regulatory compliance, budget efficiency, public service delivery, and political governance assessment
- 🤖 **Multi-Agent System**: Specialized AI agents with distinct roles and expertise
- 📊 **Structured Outputs**: JSON-formatted reports with quantified scores (1-100 scale)
- 🔍 **Real-time Data**: Web scraping and search capabilities for current information
- 🎯 **Comprehensive Scoring**: Multi-dimensional analysis with red flags and strengths identification

## Prerequisites

- Python 3.10 or higher
- Ollama (for local LLM)
- API keys for Serper, Gemini, and OpenAI (optional)

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/SomeOrdinaryDev/infrastructure-sentiment-analysis.git
cd infrastructure-sentiment-analysis
```

### 2. Create Virtual Environment
```bash
python -m venv .venv

# On macOS/Linux:
source .venv/bin/activate

# On Windows:
.venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Local LLM (Ollama)

**Install Ollama:**

- **macOS/Linux:**
```bash
  curl -fsSL https://ollama.com/install.sh | sh
```

- **Windows:** Download from [https://ollama.com/download](https://ollama.com/download)

**Pull the Qwen3 Model:**
```bash
ollama pull qwen3:8b
```

**Verify Installation:**
```bash
ollama list
# You should see qwen3:8b in the list

# Test the model
ollama run qwen3:8b
```

**Ensure Ollama is Running:**

The Ollama server should be running on `http://localhost:11434`. It typically starts automatically, but you can verify:
```bash
curl http://localhost:11434/api/tags
```

### 5. Set Up API Keys

Create a `.env` file in the project root directory:
```bash
touch .env
```

Add the following API keys to your `.env` file:
```env
# Required: Serper API for web search
SERPER_API_KEY=your_serper_api_key_here

# Optional: Gemini API (if using Gemini models)
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: OpenAI API (set to dummy value if not using)
OPENAI_API_KEY=not-needed
```

**Getting API Keys:**

- **Serper API**: Sign up at [https://serper.dev](https://serper.dev) (free tier available)
- **Gemini API**: Get from [https://ai.google.dev](https://ai.google.dev)
- **OpenAI API**: Get from [https://platform.openai.com](https://platform.openai.com) (optional)



Create the `output` directory if it doesn't exist:
```bash
mkdir -p output
```

## Usage

### Run Government Perspective Analysis
```bash
streamlit run streamlit_app.py
```

The system will analyze the specified infrastructure project (default: "California High-Speed Rail Project") and generate comprehensive reports.

### Customize Analysis

Edit the `inputs` dictionary in `government_crew.py`:
```python
inputs = {
    'topic': 'Your Infrastructure Project Name',
}
```