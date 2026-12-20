# 🛒 Cartly

**The all-in-one commerce engine built to launch, scale, and automate online stores.**

Cartly provides merchants and developers with the core infrastructure needed to sell online without technical friction. From modular storefronts and fast checkout flows to real-time inventory tracking and analytics, Cartly is engineered for speed, reliability, and clean scalability.

---

## ✨ Core Features

- **Storefront & Catalog Engine:** Structured product listings, variants, categories, and fast search.
- **Streamlined Cart & Checkout:** Persistent shopping carts, order processing workflows, and payment gateway readiness.
- **Inventory & Order Management:** Real-time stock updates, order lifecycle tracking, and merchant dashboards.
- **Role-Based Access Control:** Secure authentication supporting distinct roles (`Customer`, `Merchant`, `Admin`).
- **Modern API Architecture:** Clean, documented endpoints built for both standard web storefronts and headless commerce integrations.

---

## 🚦 Getting Started

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/levoid17/Cartly.git
   cd Cartly
   ```

2. **Create and activate a virtual environment**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   Copy-Item .env.example .env
   ```

5. **Start the application**
   ```bash
   uvicorn app.main:app --reload
   ```

Open:

- API root: http://127.0.0.1:8000
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

### Run tests

```bash
pytest
```

### Backend structure

```text
app/
├── api/
│   ├── routes/       # HTTP endpoints
│   └── router.py     # Registers route modules
├── core/
│   └── config.py     # Environment configuration
└── main.py           # Creates and configures the application

tests/
└── test_health.py    # Tests for the initial endpoints
```

---

## 🤝 Contributing

1. Fork the repository and create your feature branch (`git checkout -b feature/new-feature`).
2. Commit your changes (`git commit -m "feat: add new feature"`).
3. Push to the branch (`git push origin feature/new-feature`).
4. Open a **Pull Request**.

---

## 🗺️ Roadmap

- [x] Core platform architecture
- [x] User authentication & role management
- [ ] Product catalog & inventory management
- [ ] Cart & checkout pipeline
- [ ] Payment integration
- [ ] Merchant analytics dashboard

---

## 📄 License

This project is licensed under the UNEC License.
