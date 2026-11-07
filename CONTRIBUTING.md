# 🤝 Contributing to Billing Engine

Thank you for your interest in contributing.

Billing Engine is a backend-only usage-based billing microservice built with FastAPI, SQLAlchemy, Redis, and RQ. Contributions that improve reliability, testing, documentation, performance, and developer experience are always welcome.

---

## ⚒️ Getting Started

### Clone the Repository

```bash
git clone https://github.com/reory/billing_engine.git
cd billing_engine
```

### Create a Virtual Environment

```bash
uv venv
```

#### Activate the Environment

##### Linux/macOS

```bash
source .venv/bin/activate
```

##### Windows

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
uv sync
```

#### Install Development Dependencies

```bash
uv sync --all-groups
```

---

## 🚀 Running the Application

### Start FastAPI

```bash
uv run uvicorn main:app --reload
```

### Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

---

## ⚙️ Background Processing

Some functionality relies on Redis and RQ.

### Start Redis

Ensure Redis is running.

### Start the Worker

```bash
uv run rq worker
```

### Start the Scheduler (Optional)

```bash
uv run python scheduler.py
```

The scheduler triggers aggregation jobs automatically.

---

## 🧩 Contribution Guidelines

Please keep contributions:

- Small and focused
- Well documented
- Consistent with the existing architecture
- Backed by tests where practical
- Aligned with the project's goals

### ✅ Good Contributions

- Bug fixes
- New tests
- Documentation improvements
- Performance enhancements
- API improvements
- Service-layer improvements
- Roadmap features

### ❌ Please Avoid

- Large unrelated changes in a single pull request
- Unnecessary dependencies
- Breaking existing functionality
- Major architectural refactors without discussion

---

## 👨🏽‍💻 Development Guidelines

### Architecture

The project follows a layered architecture:

```text
Router
  ↓
Service
  ↓
Database Model
```

Please keep:

- Routers thin
- Business logic inside services
- Database concerns isolated to models and persistence layers

### Pricing Logic

When modifying billing calculations:

- Ensure pricing remains deterministic
- Add tests for edge cases
- Update documentation where behaviour changes

### Background Jobs

Changes affecting:

- RQ workers
- Aggregation jobs
- Scheduling logic

should be verified with Redis running locally.

---

## 🧪 Testing

Before submitting a pull request, please ensure:

```bash
pytest
```

runs successfully.

### Coverage

```bash
pytest --cov=app --cov-report=term-missing
```

Contributors are encouraged to add tests for:

- API endpoints
- Billing calculations
- Aggregation services
- Invoice generation
- Background jobs
- Roadmap features

---

## 📸 API or UI Changes

If your contribution changes API behaviour, please include:

- Example requests
- Example responses
- Updated screenshots when relevant

---

## 🛣️ Roadmap Areas

Contributions are especially welcome in:

- Automated Billing Cycles
- PDF and CSV Invoice Export
- Customer-Specific Pricing Rules
- Free Usage Allowances
- Tiered Pricing Models
- Docker Deployment
- PostgreSQL Support
- Authentication and API Keys
- Metrics and Observability

---

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.