# Devnexes APIWatch

A professional Python-based API Reliability Monitoring and Evidence Reporting tool developed as part of the **Python Development Internship** at **Devnexes Digital Solutions Pvt. Ltd.**

---

## 📖 Project Overview

Devnexes APIWatch is designed to monitor REST APIs by checking their availability, response time, HTTP status, and response validity. The application helps detect service outages, slow responses, and unexpected behavior while generating useful monitoring reports.

This project follows professional software engineering practices including modular architecture, documentation, testing, type hints, version control, and clean coding standards.

---

## 🎯 Objectives

- Monitor multiple API endpoints.
- Measure API response time.
- Validate expected HTTP status codes.
- Detect slow or failed API responses.
- Generate monitoring reports.
- Maintain monitoring history.
- Provide a command-line interface (CLI) for monitoring operations.

---

## ✨ Planned Features

### Week 1 – Monitoring Specification
- [x] Project setup
- [x] Repository structure
- [x] CLI application
- [x] YAML configuration loader
- [x] Configuration schema
- [x] Validation rules
- [x] Report metrics
- [x] Mock API scenarios
- [x] Security policy
- [x] Testing strategy
- [x] Typing strategy

### Week 2 – API Monitoring Engine
- [ ] Async API monitoring
- [ ] Timeout handling
- [ ] Retry mechanism
- [ ] Response time measurement

### Week 3 – Validation Engine
- [ ] JSON validation
- [ ] Failure detection
- [ ] Consecutive failure tracking

### Week 4 – Data Storage
- [ ] SQLite integration
- [ ] Monitoring history
- [ ] Uptime calculation

### Week 5 – Reporting
- [ ] HTML reports
- [ ] CLI summaries
- [ ] Scheduler

### Week 6 – Finalization
- [ ] Unit testing
- [ ] Documentation updates
- [ ] Docker support (Optional)
- [ ] Final release

---

## 📂 Project Structure

```text
Devnexes-APIWatch/
│
├── src/
│   └── apiwatch/
│
├── configs/
├── docs/
├── tests/
├── reports/
├── logs/
├── screenshots/
│
├── README.md
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── .env.example
```

---

## 🛠️ Technology Stack

- Python 3.14
- HTTPX
- PyYAML
- Typer
- Rich
- SQLite
- Pytest
- Black
- Ruff
- MyPy

---

## ⚙️ Installation

Clone the repository:

```bash
git clone <https://github.com/muzammilsarfraz/devnexes_python_apiwatch.git>
```

Navigate into the project:

```bash
cd Devnexes-APIWatch
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Run the CLI:

```bash
python -m src.apiwatch.main
```

---

## ⚙️ Configuration

API endpoints are configured in:

```text
configs/apis.yaml
```

Each endpoint contains:

- API Name
- URL
- HTTP Method
- Expected Status
- Timeout
- Latency Threshold
- Retry Count
- JSON Validation Rules

---

## 📄 Documentation

Detailed project documentation is available inside the **docs/** directory.

Included documents:

- Configuration Schema
- Validation Rules
- Report Metrics
- Mock API Scenarios
- Security Policy
- Testing Strategy
- Typing Strategy
- Project Roadmap

---

## 🧪 Testing

Testing will include:

- Unit Tests
- Integration Tests
- Manual Testing
- Mock API Scenarios

Tests are located in the **tests/** directory.

---

## 🔒 Security

- Secrets are never stored in source code.
- Environment variables are managed using `.env`.
- Sensitive files are excluded using `.gitignore`.

---

## 📅 Weekly Progress

| Week | Status |
|------|--------|
| Week 1 | ✅ Completed |
| Week 2 | ⏳ In Progress |
| Week 3 | ⏳ Pending |
| Week 4 | ⏳ Pending |
| Week 5 | ⏳ Pending |
| Week 6 | ⏳ Pending |

---

## 👨‍💻 Developer

**Muhammad Muzammil Sarfraz**

Python Development Intern

Devnexes Digital Solutions Pvt. Ltd.

---

## 📜 License

This project is developed for educational and internship purposes.