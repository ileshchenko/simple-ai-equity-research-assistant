# 🧠 AI Equity Research Assistant (Learning Project)

> **Disclaimer:**  
> This project is created **for learning and educational purposes only**.  
> It is **not intended for financial advice, real investment use, or commercial deployment**.  
> Data sources, models, and outputs may be incomplete or inaccurate.  
> Use at your own discretion for research and experimentation.

---

## 📘 Overview

The **AI Equity Research Assistant** is a modular **multi-agent system** built using **LangGraph** and **LangChain**.  
It simulates how AI agents can collaborate to perform **equity research**, **financial data analysis**, and **report generation**.

View an example report: [Example AAPL report](EXAMPLE_REPORT.md)

Each agent handles a specialized task:

- 📊 **DataRetrievalAgent** – Fetches fundamental company data via _Yahoo Finance (yfinance)_.
- 🕵️‍♂️ **PeerFinderAgent** – Uses an LLM to find similar public companies.
- 📰 **DocumentRetrievalAgent** – Fetches the latest related news from _Exa Search API_.
- 📈 **AnalysisAgent** – Analyzes financials and textual data.
- ⚖️ **ComparisonAgent** – Compares a company with its peers.
- 🧾 **ReportGeneratorAgent** – Produces a Markdown summary report.

The agents are orchestrated by a **LangGraph** workflow, making the system modular and explainable.

---

## 🧩 Technologies Used

| Component              | Technology                                             |
| ---------------------- | ------------------------------------------------------ |
| **Agent Framework**    | [LangGraph](https://github.com/langchain-ai/langgraph) |
| **LLM Interface**      | [LangChain + Ollama](https://python.langchain.com)     |
| **Data Source**        | [yfinance](https://pypi.org/project/yfinance/)         |
| **Document Retrieval** | [Exa API](https://exa.ai/)                             |
| **Data Analysis**      | pandas                                                 |
| **Language**           | Python 3.10+                                           |

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/ileshchenko/simple-ai-equity-research-assistant.git
cd ai-equity-research-assistant
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Create a .env file

NOTE: For this demo project, I used `llama3.2`, but it’s up to you which model to use.

```
PEER_FINDER_MODEL=llama3.2:latest
DOCUMENT_SUMMARY_MODEL=llama3.2:latest
REPORT_GENERATOR_MODEL=llama3.2:latest
EXA_API_KEY=exa...
```

🚀 Example Run

```bash
python main.py AAPL
```

🧠 Learning Objectives

This project demonstrates:

- Building multi-agent workflows with LangGraph
- Integrating LLMs
- Combining structured + unstructured data sources
- Using external APIs to fetch data
- Orchestrating AI pipelines for domain tasks (finance)

📚 Future Extensions

- Finetune LLM model for sentimental analysis for finance domain
- Use timeseries models for forecasting
- Integrate vector embeddings for document recall
- Extend report generation with charts and risk metrics
- Introduce a proper rist management agent
- Make a better formating

⚠️ Warning

This project is not a real financial analysis tool.
It should never be used for investment decisions or commercial purposes.
Outputs are AI-generated and may contain inaccuracies, omissions, or biases.
