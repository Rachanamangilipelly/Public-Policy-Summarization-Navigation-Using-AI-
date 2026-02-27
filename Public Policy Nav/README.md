# 🧭 POLICY NAV  
## Public Policy Navigation Using AI

POLICY NAV is an AI-powered application designed to help users navigate, understand, and summarize public policy documents.  
The system uses OCR, NLP, and AI-based summarization to extract key policy insights and present them in a clear, structured, and user-friendly manner.

In addition to policy analysis, the platform also provides a **chat-based AI assistant** that allows users to ask general questions and interact conversationally with the AI.

---

## 🏗️ Architecture Overview



                ┌───────────────────┐
                │   User Uploads    │
                │  Policy Document  │
                └─────────┬─────────┘
                          │
                ┌─────────▼─────────┐
                │  Streamlit UI     │
                │ (Upload & Chat)   │
                └─────────┬─────────┘
                          │
                ┌─────────▼─────────┐
                │ Document Controller│
                │ (Policy Routing)   │
                └─────────┬─────────┘
                          │
                ┌─────────▼─────────┐
                │ OCR Engine         │
                │ (PDF / Image)     │
                └─────────┬─────────┘
                          │
                ┌─────────▼─────────┐
                │ Policy Analyzer    │
                │ (NLP Layer)        │
                └─────────┬─────────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
┌───────▼────────┐ ┌──────▼─────────┐ ┌─────▼─────────┐
│ AI Summarization│ │ Keyword Extract │ │ Table Extract │
│ (Ollama LLM)    │ │ (Navigation)    │ │ (PDF Tables)  │
└───────┬────────┘ └──────┬─────────┘ └─────┬─────────┘
        │                 │                 │
        └─────────────────┼─────────────────┘
                          │
                ┌─────────▼─────────┐
                │ Navigation Output │
                │ Summary • Keywords│
                │ Tables • Export   │
                └───────────────────┘



---

## 🎯 Project Objective

Public policy documents are often:
- Lengthy  
- Written in complex legal language  
- Difficult for citizens to understand  

**POLICY NAV aims to:**
- Simplify public policies using AI  
- Extract key policy insights automatically  
- Help users quickly navigate important policy information  
- Improve accessibility and transparency of public policies  

---

## 🚀 Key Features

- Upload public policy documents (PDF / scanned images)
- OCR-based text extraction
- Policy-specific analysis:
  - Policy objective
  - Key policy points
  - Stakeholders affected
  - Important dates and numbers
- AI-generated simplified policy summary
- Keyword extraction for easy navigation
- 📊 Automatic table extraction from policy PDFs
- 📈 Excel / CSV upload with AI-generated data summaries
- 💬 Chat-based AI assistant (ask general questions)
- Chat history support
- Exportable policy summaries

---

## 🧠 System Components

### 1. Presentation Layer
- Streamlit-based web interface  
- Handles file upload and chat interaction  

### 2. Control Layer
- Routes documents based on selected processing mode  
- Ensures correct processing pipeline (policy, document, or table)  

### 3. OCR Layer
- Converts scanned PDFs and images into readable text  
- Uses Tesseract and Poppler  

### 4. Policy Intelligence Layer
- Extracts structured policy information using NLP  
- Identifies objectives, key points, stakeholders, and dates  

### 5. AI Summarization & Chat Layer
- Uses Ollama (local LLM)  
- Generates policy summaries, document summaries, and chat responses  

### 6. Output & Navigation Layer
- Displays structured insights  
- Extracts tables from PDFs  
- Summarizes Excel / CSV data  
- Exports summaries for offline use  

---

## 📡 Data Flow



Policy / Document / Table
↓
OCR or Structured Parsing
↓
NLP / Data Interpretation
↓
AI Summarization
↓
Structured Navigation Output

---


---

## 🛠️ Technologies Used

- Python 3.9+
- Streamlit
- Ollama (Local LLM)
- Pandas (Excel / CSV processing)
- OCR (Tesseract, Poppler)
- Natural Language Processing (NLP)
- PDF and Image Processing

---





## 📁 Project Folder Structure

```text
policy-nav/
│
├── app.py                     # Main Streamlit application
├── README.md                  # Project documentation
├── LICENSE                    # MIT License
├── requirements.txt           # Project dependencies
│
├── ocr/                       # OCR processing modules
│   └── ocr_engine.py          # PDF/Image to text extraction
│
├── nlp/                       # NLP and policy intelligence modules
│   ├── policy_analyzer.py     # Policy-specific analysis logic
│   └── keyword_extractor.py   # Keyword extraction for navigation
│
├── tables/                    # Table extraction modules
│   └── table_extractor.py     # Extracts tables from policy PDFs
│
├── utils/                     # Utility and helper functions
│   └── pdf_export.py          # Export summarized policy to PDF
│
└── assets/ (optional)
    └── screenshots/           # UI screenshots for documentation


---

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or above  
- Ollama installed  
- Tesseract OCR installed  
- Poppler installed (for PDFs)  

---

### Step 1: Clone Project
```bash
git clone <repository-url>
cd policy-nav
Step 2: Install Dependencies
pip install -r requirements.txt
Step 3: Run Application
python -m streamlit run app.py
Step 4: Open in Browser
http://localhost:8501
🧪 Usage Example
Policy Navigation
Select Policies Only

Upload a public policy PDF

System extracts text using OCR

AI analyzes and summarizes the policy

User receives structured policy insights

Excel / CSV Analysis
Upload an Excel or CSV file

System parses structured data using pandas

AI generates a descriptive summary of the data

AI Chat
Ask any general question in the chat input

AI responds conversationally

Chat history is preserved

🔐 Scope & Limitations
Designed for policy navigation and informational AI assistance

Not intended for legal decision-making

Accuracy depends on OCR quality and document clarity

🔮 Future Enhancements
Policy comparison (old vs new policies)

Risk and compliance detection

Multi-language policy support

RAG-based policy Q&A

Data visualization from Excel / CSV

Agent-based orchestration for large-scale deployment

🧪 Testing
Manual testing using multiple policy documents

Validation of OCR accuracy, summaries, and table extraction

📝 Author
Rachana
POLICY NAV – Public Policy Navigation Using AI

🏁 Summary
POLICY NAV demonstrates how AI, OCR, NLP, structured data processing, and conversational AI can be combined to improve public access to policy information by transforming complex documents into clear, navigable insights.

📜 License
This project is licensed under the MIT License.