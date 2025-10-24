# Sentiment-Aware Chatbot (FastAPI/Streamlit + HF Transformers)

A production-ready sentiment-aware chatbot that detects user emotions (Positive / Negative / Neutral) and responds appropriately in real-time. The system integrates Hugging Face transformers for sentiment detection and a Streamlit UI for interactive chat.

---

## Features

* Real-time sentiment classification using `distilbert-base-uncased-finetuned-sst-2`
* Rule-based empathetic responses conditioned on sentiment
* Modular architecture (`src/` — analyzer + chatbot logic)
* Streamlit frontend for testing
* Easily extendable for memory, logging, deployment

---

## Project Structure

```
sentiment_chatbot/
├─ .gitignore
├─ .venv
├─ README.md
├─ requirements.txt
├─ data/
├─ models/
├─ notebooks/
│  ├─ 01_sentiment_baseline.ipynb
│  └─ 
├─ src/
│  ├─ sentiment_analyzer.py
│  ├─ chatbot.py
│  └
├─ app/
│  └─ streamlit_app.py
```

---

##  Installation & Setup

```bash
# clone
 git clone <repo-url>
 cd sentiment_chatbot

# create venv (recommended)
 python -m venv .venv
 source .venv/Scripts/activate  # Windows

# install deps
 pip install -r requirements.txt
```

---

##  Run the App

```bash
streamlit run app/streamlit_app.py
```

Then open the browser link shown in terminal.

---

##  How It Works (High-Level)

1. User sends a message
2. Sentiment analyzer → returns POSITIVE / NEGATIVE / NEUTRAL
3. Chatbot selects an empathetic template reply
4. Streamlit displays both sentiment & bot reply

---

##  Future Upgrades

* Add Neutral sentiment model (3-class)
* Logging conversations to CSV/DB
* Memory-based contextual replies
* REST API layer with FastAPI for backend use
* Deployment (Render / HF Spaces / Docker)

---

##  License

Open-source for learning & research purposes.

---

##  Contributions

PRs and suggestions are welcome. Fork → Feature → PR.

---

##  Contact

For queries or improvements — open an issue in the repo.
