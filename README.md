# 🔗 Prompt Chaining for Summarization

A simple, beginner-friendly LLM application demonstrating the **Prompt Chaining** workflow for text summarization using **Python**, **Flask**, **HTML/CSS/JS**, and local models powered by **Ollama** (e.g., Llama 3, Llama 3.2, Mistral).

---

## 📌 Concept & Workflow

**Prompt Chaining** decomposes a complex task into sequential, specialized steps. Each step takes the output from the previous step as its context, ensuring higher factual accuracy and superior linguistic refinement.

```
+-------------------------------------------------------------+
|                     Original Long Text                      |
+-------------------------------------------------------------+
                              │
                              ▼
             [ Prompt 1: Extraction Prompt ]
  "Extract the 4 to 6 most important key points as bullet points"
                              │
                              ▼
+-------------------------------------------------------------+
|                 Step 1: Key Bullet Points                   |
+-------------------------------------------------------------+
                              │
                              ▼
             [ Prompt 2: Synthesis Prompt ]
   "Based ONLY on these key points, write a draft summary"
                              │
                              ▼
+-------------------------------------------------------------+
|                 Step 2: Draft Summary                       |
+-------------------------------------------------------------+
                              │
                              ▼
             [ Prompt 3: Polish & Refine Prompt ]
 "Improve language, flow, tone, and conciseness of the draft"
                              │
                              ▼
+-------------------------------------------------------------+
|                 Step 3: Final Polished Summary              |
+-------------------------------------------------------------+
```

---

## 📁 Repository Structure

```
prompt_chaining/
│
├── app.py                  # Flask backend with 3-stage prompt chain & Ollama API caller
├── requirements.txt        # Minimal Python dependencies (Flask, requests)
├── .gitignore              # Standard Python gitignore
├── README.md               # Project documentation
│
├── templates/
│   └── index.html          # Web UI with model selector, progress bar, & result cards
│
└── static/
    └── style.css           # Modern, responsive styling with step badges & dark theme
```

---

## 🚀 Quick Start Guide

### 1. Clone the Repository
```bash
git clone https://github.com/deepakcheripally/APPLIED-AGENTIC-AI-lab-3.git
cd APPLIED-AGENTIC-AI-lab-3
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup Local LLM with Ollama
Make sure [Ollama](https://ollama.com) is installed on your system.

```bash
# Pull your desired model (e.g., Llama 3)
ollama pull llama3

# Start Ollama server (if not already running as a service)
ollama serve
```

### 4. Run the Application
```bash
python app.py
```

Open your browser and navigate to:
👉 **`http://127.0.0.1:5000`**

---

## 🧪 Testing with Sample Paragraph

You can click the **"Sample Text"** button in the web application or paste the following text:

> *Artificial Intelligence (AI) has rapidly transitioned from a theoretical computer science discipline into one of the most transformative technologies of the 21st century. At its core, AI refers to computational systems engineered to perform tasks that traditionally require human cognitive capabilities, such as visual perception, natural language understanding, pattern recognition, and multi-step decision-making. Modern advances in machine learning, particularly deep neural networks and transformer architectures, have enabled models to analyze massive datasets, automate complex analytical workflows, and generate human-like text and media. In healthcare, machine learning algorithms assist radiologists in detecting anomalies in medical scans earlier and with higher precision. In finance, automated algorithms identify fraudulent transactions within milliseconds and assist with risk modeling. Furthermore, autonomous vehicles rely on continuous computer vision streams and predictive algorithms to safely navigate dynamic urban environments. However, the widespread deployment of AI also introduces significant ethical and societal challenges that require careful governance. Critical issues include algorithmic bias in automated hiring or lending tools, privacy concerns regarding large-scale data collection, potential workforce displacement across knowledge-based sectors, and the existential need for alignment and safety verification. As artificial intelligence continues to evolve toward higher autonomy, creating interdisciplinary regulatory frameworks and robust evaluation standards will be paramount to ensure that AI systems remain beneficial, safe, and transparent for society.*

---

## 📋 Features

- 🎯 **3-Stage Sequential Prompting**: Clearly displays Step 1 (Key Points), Step 2 (Draft Summary), and Step 3 (Final Polished Summary).
- ⚡ **Local LLM via Ollama**: Runs 100% locally with no paid API keys required.
- 🎨 **Modern Dark UI**: Designed with glassmorphism, responsive cards, copy-to-clipboard buttons, and live step progress animations.
- 🔄 **Model Agnostic**: Compatible with `llama3`, `llama3.2`, `mistral`, `phi3`, `gemma2`, etc.
- 🛡️ **Robust Error Handling**: Friendly alerts if Ollama is offline or model is missing.
