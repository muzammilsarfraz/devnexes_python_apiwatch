# 🚀 Devnexes APIWatch

A professional Python-based **API Reliability Monitoring and Evidence Reporting Tool** developed as part of the **Python Development Internship** at **Devnexes Digital Solutions Pvt. Ltd.**

---

## 📌 Overview

Devnexes APIWatch is a modular API monitoring application that checks the health, availability, and performance of REST APIs. It supports asynchronous monitoring, configurable validation rules, timeout handling, and comprehensive reporting.

The project follows modern Python development practices including:

- Clean Architecture
- Modular Code Structure
- Type Hints
- Unit Testing
- YAML Configuration
- Documentation
- Git Version Control

---

# ✨ Features

## ✅ Completed

### Week 1 – Monitoring Specification
- Project initialization
- Professional folder structure
- CLI application using Typer
- YAML configuration loader
- Monitoring specification
- Validation rules
- Report metrics
- Mock API scenarios
- Security policy
- Testing strategy
- Typing strategy
- Project roadmap

### Week 2 – Async Monitoring Engine
- Asynchronous API monitoring
- Concurrent API execution
- HTTP status validation
- Response time measurement
- Timeout handling
- Normalized success/failure responses
- Mocked async unit tests

---

## 🚧 Upcoming Features

### Week 3 – Validation Engine
- JSON response validation
- Required field validation
- Consecutive failure detection
- Retry mechanism

### Week 4 – Data Storage
- SQLite database
- Monitoring history
- Uptime calculation
- Historical analytics

### Week 5 – Reporting
- HTML reports
- CLI summary reports
- Scheduler support
- Export reports

### Week 6 – Finalization
- Complete unit testing
- Documentation improvements
- Docker support (Optional)
- Final release

---

# 📂 Project Structure

```text
Devnexes-APIWatch/
│
├── configs/
│   └── apis.yaml
│
├── docs/
│   ├── config-schema.md
│   ├── validation-rules.md
│   ├── report-metrics.md
│   ├── mock-api-scenarios.md
│   ├── project-roadmap.md
│   ├── security-policy.md
│   ├── testing-strategy.md
│   └── typing-strategy.md
│
├── logs/
│
├── reports/
│
├── screenshots/
│
├── src/
│   └── apiwatch/
│       ├── __init__.py
│       ├── cli.py
│       ├── config.py
│       ├── monitor.py
│       └── main.py
│
├── tests/
│   ├── test_config.py
│   └── test_monitor.py
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

# ⚙️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.14 | Programming Language |
| HTTPX | Async HTTP Client |
| Typer | Command Line Interface |
| PyYAML | Configuration Loader |
| Pytest | Unit Testing |
| Pytest-AsyncIO | Async Testing |
| RESPX | HTTP Request Mocking |
| SQLite | Data Storage (Upcoming) |

---

# ⚡ Installation

## Clone Repository

```bash
git clone https://github.com/muzammilsarfraz/devnexes_python_apiwatch.git
```

## Navigate to Project

```bash
cd devnexes_python_apiwatch
```

## Create Virtual Environment

```bash
python -m venv .venv
```

## Activate Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

Start the monitoring application:

```bash
python -m src.apiwatch.main
```

Example Output:

```text
🚀 Devnexes APIWatch
====================================================

API: GitHub API
Status Code: 200
Response Time: 148 ms
Success: True

API: JSONPlaceholder
Status Code: 200
Response Time: 102 ms
Success: True
```

---

# ⚙️ Configuration

All monitored APIs are defined in:

```text
configs/apis.yaml
```

Example:

```yaml
apis:
  - name: GitHub API
    url: https://api.github.com
    method: GET
    expected_status: 200
    timeout: 5
    latency_threshold: 1000
    retries: 2
```

Configuration supports:

- API Name
- URL
- HTTP Method
- Expected Status
- Timeout
- Retry Count
- Latency Threshold
- JSON Validation
- Required Fields

---

# 🧪 Testing

Run all tests:

```bash
pytest
```

or

```bash
python -m pytest
```

Current tests include:

- Configuration Loader
- Async API Monitoring
- Mock HTTP Responses

---

# 📄 Documentation

Project documentation is located inside the **docs/** directory.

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

# 🔒 Security

This project follows basic security best practices.

- No secrets stored in source code
- Environment variables managed using `.env`
- Sensitive files excluded via `.gitignore`
- Modular architecture for maintainability

---

# 📊 Progress

| Week | Status |
|------|--------|
| Week 1 – Monitoring Specification | ✅ Completed |
| Week 2 – Async Monitoring Engine | ✅ Completed |
| Week 3 – Validation Engine | ⏳ In Progress |
| Week 4 – Data Storage | ⏳ Pending |
| Week 5 – Reporting | ⏳ Pending |
| Week 6 – Finalization | ⏳ Pending |

---

# 📸 Screenshots

Project screenshots are available inside the **screenshots/** directory.

Recommended screenshots include:

- Project Structure
- CLI Output
- GitHub Repository
- README Preview

---

# 📈 Future Improvements

- Email Notifications
- Slack/Discord Alerts
- Docker Deployment
- Prometheus Integration
- Grafana Dashboard
- REST API Interface
- Web Dashboard

---

# 🤝 Contributing

This repository is part of an internship project.

Suggestions and feedback are welcome.

---

# 👨‍💻 Developer

**Muhammad Muzammil Sarfraz**

BS Information Technology Student

Python Development Intern

Devnexes Digital Solutions Pvt. Ltd.

GitHub:
https://github.com/muzammilsarfraz

---

# 📜 License

This project is developed for educational and internship purposes.

© 2026 Muhammad Muzammil Sarfraz