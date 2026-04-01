# 📄 Document Q&A Agent (FAQ Bot)

An AI-powered application that allows users to **upload a document (PDF)** and ask questions based on its content. The system uses **Google Gemini API** to generate accurate, context-aware answers.

---

## 🚀 Features

* 📂 Upload PDF documents
* 🧠 AI-powered question answering
* 📖 Answers strictly based on document content
* ⚡ Fast and simple Streamlit UI
* 🔐 Secure API key handling using `.env`

---

## 🤖 How It Works

1. User uploads a PDF document
2. Text is extracted from the document
3. Document content is stored in memory (JSON)
4. User asks a question
5. AI generates answer using the document context

---

## 🧩 Architecture

```
PDF Upload → Text Extraction → Store in Memory  
                         ↓  
                  User Question  
                         ↓  
              Gemini API (LLM)  
                         ↓  
                    Answer  
```

---

## 📁 Project Structure

```
doc-qa-agent/
│── agent/
│   │── qa_agent.py
│   │── gemini_client.py
│   │── memory.py
│
│── data/
│   │── docs.json
│
│── app.py
│── .env
│── .gitignore
│── requirements.txt
│── README.md
```

---

## ⚙️ Tech Stack

* Python
* Streamlit
* Google Gemini API
* PyPDF2
* JSON (for memory)

---

## 🛠️ Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/your-username/doc-qa-agent.git
cd doc-qa-agent
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Add API Key

Create a `.env` file:

```
GEMINI_API_KEY=your_api_key_here
```

---

### 4. Run Application

```bash
streamlit run app.py
```

---

## 🧪 Example Usage

### 📥 Input:

* Upload a PDF (resume, notes, etc.)
* Ask:

```
What skills are mentioned?
```

---

### 📤 Output:

```
The document mentions skills such as Python, React, and SQL.
```

---

## 💡 Limitations

* Works best with **text-based PDFs**
* Entire document is sent to the model (not optimized for very large files)
* No chunking or vector search (non-RAG version)

---

## 🚀 Future Improvements

* 🔍 Upgrade to RAG (FAISS / Vector DB)
* 💬 Chat-based interface
* 📂 Multi-document support
* 📊 Better UI and visualization

---

## 👨‍💻 Author

Kshitij Chitransh

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
