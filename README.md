# 🛒 E-Commerce Chatbot

An intelligent **hybrid chatbot** capable of answering general customer service questions using **RAG** and querying a product database using **Text-to-SQL**, powered by **Semantic Routing**.

![Application Screenshot](assets/screenshot.png)


---

## 🏗️ Architecture

The system uses a **Semantic Router** as a decision layer to route user queries to the most appropriate backend:

* **FAQ Route (RAG)** → Policy, support, and static questions
* **SQL Route (Text-to-SQL)** → Product price, stock, ratings, etc.

![Architecture Diagram](assets/architecture_diagram.png)

---

## ✨ Features

* **Hybrid Semantic Routing**
  Uses `semantic-router` (local encoder) to intelligently switch between FAQ-based RAG and live database queries.

* **Retrieval-Augmented Generation (RAG)**
  Answers policy and support questions using **ChromaDB** and **Llama-3 (Groq)**.

* **Text-to-SQL Agent**
  Converts natural language (e.g., *"Show me Nike shoes under $50"*) into SQL queries and fetches real-time results from **SQLite**.

* **Interactive UI**
  Streamlit-based chat interface for a smooth conversational experience.

---

## 🛠️ Prerequisites

Ensure the following are installed before proceeding:

* **Python 3.10+**
* **Groq API Key** (for LLM inference)
* **SQLite3 CLI** (required on Windows)

### SQLite (Windows Only)

1. Download `sqlite-tools-win-x64-*.zip` from **sqlite.org**
2. Extract `sqlite3.exe` to a directory (e.g., `C:\sqlite`)
3. Add that directory to your **System PATH**

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/kavindugit/ecommerce-chatbot.git
cd ecommerce-chatbot
```



---

### 2️⃣ Create & Activate a Virtual Environment

```bash
python -m venv .venv
```

**Windows**

```bash
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

---

### 3️⃣ Install Dependencies

> ⚠️ This project relies on **specific library versions** for compatibility.

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=gsk_your_actual_api_key_here
```

> ⚠️ Never commit your `.env` file. It is already included in `.gitignore`.

---

## 🏃 Running the Application

### 1️⃣ Prepare Resources

Ensure the following files exist in the configured paths:

* `faq_data.csv` – FAQ knowledge base
* `db.sqlite` – Product database

(Default location: `App/resources/`)

---

### 2️⃣ Launch the App

```bash
streamlit run App/main.py
```

The application will open automatically in your browser.

---

## 📂 Project Structure

```text
E-Commerce-ChatBot/
├── App/
│   ├── main.py          # Streamlit UI & main orchestration
│   ├── router.py        # Semantic routing logic
│   ├── faq.py           # RAG pipeline (ChromaDB + Groq)
│   ├── sql.py           # Text-to-SQL agent
│   └── resources/
│       ├── faq_data.csv # FAQ source data
│       └── db.sqlite    # SQLite product database
├── requirements.txt     # Dependency versions
├── .env                 # API keys (gitignored)
├── assets/
│   └── screenshot.png   # Application UI image
└── README.md
```

---

## 📌 Notes & Best Practices

* Keep your FAQ data concise and well-structured for better retrieval quality.
* Use clear product schemas in SQLite to improve Text-to-SQL accuracy.
* Semantic routing thresholds can be fine-tuned in `router.py`.

---

## 📜 License

This project is released for educational and experimental purposes. Add a license file if you plan to distribute or commercialize it.

---

## 🤝 Contributions

Pull requests and suggestions are welcome. Feel free to fork the repository and improve the system.
