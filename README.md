# ⚡ SmartOps AI Dashboard

> **AI-powered Log Analyser + E-Commerce Reconciliation Dashboard**
> Built with FastAPI · Streamlit · Groq AI · Pandas · Plotly · n8n

---

## 🚀 Live Demo
> Coming soon — deployment in progress

---

## 📌 What is this?

**SmartOps AI Dashboard** is a full-stack intelligent operations tool built for e-commerce teams. It combines two powerful modules into one unified platform:

| Module | What it does |
|---|---|
| 🤖 **AI Log Analyser** | Upload any log file → Groq AI (LLaMA 3) reads it → gives you errors, root causes & fix suggestions |
| 📊 **Reconciliation Dashboard** | Upload Orders + Payments → auto-matches them → flags mismatches with ₹ gap summary |

---

## 🏗️ Tech Stack

```
Backend   →  FastAPI (Python)
Frontend  →  Streamlit
AI        →  Groq API (LLaMA 3)
Data      →  Pandas, Openpyxl
Charts    →  Plotly
Export    →  fpdf2 (PDF reports)
Automation → n8n (webhook + scheduled workflows)
```

---

## 📁 Project Structure

```
smartops_ai/
├── backend/
│   ├── main.py                  ← FastAPI app entry point
│   ├── routers/
│   │   ├── log_analyser.py      ← POST /api/analyse-log
│   │   └── reconciliation.py   ← POST /api/reconcile
│   ├── services/
│   │   ├── log_service.py       ← Groq AI analysis logic
│   │   └── recon_service.py     ← Orders vs Payments matching
│   └── utils/
│       ├── file_parser.py       ← CSV / Excel / TXT handler
│       └── pdf_exporter.py      ← PDF report builder
├── frontend/
│   ├── app.py                   ← Streamlit entry + sidebar nav
│   └── pages/
│       ├── 1_Log_Analyser.py    ← Upload + AI insights + charts
│       └── 2_Reconciliation.py ← Upload + match table + KPIs
├── sample_data/
│   ├── sample_logs.txt
│   ├── sample_orders.csv
│   └── sample_payments.csv
├── .env.example
├── requirements.txt
└── README.md
```

---

## ✨ Features

### 🤖 Module 1 — AI Log Analyser
- Upload **any** log file (`.log`, `.txt`, `.csv`)
- Groq LLaMA 3 analyses the content
- Returns: **summary**, **error count**, **severity level**, **root cause**, **fix suggestions**
- Interactive Plotly chart (severity breakdown)
- One-click **PDF export** of the full analysis report

### 📊 Module 2 — E-Commerce Reconciliation
- Upload `orders.csv` + `payments.csv`
- Auto-matches on `order_id`
- Flags 3 states: ✅ Matched · ⚠️ Amount Mismatch · ❌ Unmatched
- KPI cards: total orders, match rate %, total ₹ gap
- Filterable mismatch table
- Export as **PDF** or **Excel**

### ⚡ n8n Automation (Bonus)
- **Flow 1:** Webhook → log uploaded → AI analysis → Gmail alert if errors found
- **Flow 2:** Nightly 11 PM schedule → fetch orders + payments → reconcile → email finance team → log to Google Sheets

---

## 🛠️ Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/smartops-ai-dashboard.git
cd smartops-ai-dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up environment variables
```bash
cp .env.example .env
# Add your GROQ_API_KEY in .env
```

### 4. Run the backend
```bash
uvicorn backend.main:app --reload
```

### 5. Run the frontend
```bash
streamlit run frontend/app.py
```

---

## 🔑 Environment Variables

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your free Groq API key at → https://console.groq.com

---

## 📸 Screenshots

> *(Add screenshots after UI is built)*

---

## 🎯 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/api/analyse-log` | Upload log → get AI analysis |
| POST | `/api/reconcile` | Upload orders + payments → get reconciliation |
| GET | `/api/export-pdf` | Download PDF report |

---

## 📄 Sample Data Format

**orders.csv**
```
order_id, amount, status, date
ORD_001, 500, paid, 2026-06-01
ORD_002, 300, paid, 2026-06-01
```

**payments.csv**
```
payment_id, order_id, amount, status, date
PAY_991, ORD_001, 500, success, 2026-06-01
PAY_992, ORD_002, 250, success, 2026-06-01
```

---

## 🔮 Roadmap

- [ ] Add Slack notification support in n8n
- [ ] Support Razorpay / PayU API direct integration
- [ ] Add login/auth with JWT
- [ ] Deploy on Render / Railway
- [ ] Add historical trend charts

---

## 👩‍💻 Author

**Gayatri Kottakota**
📧 gayatri.kottakota@ril.com
🔗 [LinkedIn](https://linkedin.com/in/YOUR_PROFILE)
🐙 [GitHub](https://github.com/YOUR_USERNAME)

---

## 📝 License

MIT License — free to use and modify.
