# 💰 Mini Expense Tracker

A modern, feature-rich expense tracking application built with Python, FastAPI, and SQLAlchemy. Track your expenses, analyze spending patterns, and gain insights into your financial habits with beautiful visualizations.

## ✨ Features

### 🏠 Core Functionality
- **Expense Management**: Add, edit, delete, and categorize expenses
- **Category Management**: Custom expense categories with colors and icons
- **Advanced Filtering**: Filter by date range, amount, category, and description
- **Search**: Full-text search through expense descriptions
- **Real-time Validation**: Comprehensive input validation and error handling

### 📊 Analytics & Reporting
- **Monthly/Weekly Summaries**: Detailed spending breakdowns
- **Category Analysis**: See where your money goes
- **Spending Trends**: Track spending patterns over time
- **Visual Charts**: Interactive charts and graphs using Chart.js and Plotly
- **Budget Tracking**: Set and monitor budget limits

### 📁 Data Management
- **CSV Import/Export**: Bulk data operations with validation
- **Excel Support**: Import/export Excel files
- **Data Backup**: Export all your data for backup
- **Progress Tracking**: Monitor import/export progress

### 🎨 User Experience
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Modern UI**: Clean, intuitive interface
- **Dark/Light Theme**: Comfortable viewing in any environment
- **Real-time Updates**: AJAX-powered interactions

## 🛠 Technology Stack

### Backend
- **FastAPI**: High-performance Python web framework
- **SQLAlchemy**: Powerful ORM with database migrations
- **Alembic**: Database schema versioning
- **Pydantic**: Data validation and serialization
- **SQLite**: Lightweight, serverless database

### Data Analysis
- **Pandas**: Data manipulation and analysis
- **Matplotlib**: Static plotting and visualization
- **Plotly**: Interactive charts and graphs
- **OpenPyXL**: Excel file operations

### Frontend
- **Jinja2**: Server-side templating
- **Modern CSS**: Responsive design with CSS Grid/Flexbox
- **Chart.js**: Interactive client-side charts
- **Vanilla JavaScript**: Progressive enhancement

### Development Tools
- **UV**: Ultra-fast Python package manager
- **Pytest**: Comprehensive testing framework
- **Black**: Code formatting
- **Ruff**: Fast Python linter
- **MyPy**: Static type checking
- **Pre-commit**: Git hooks for code quality

## 🚀 Quick Start

### Prerequisites
- Python 3.11+ 
- UV package manager (recommended) or pip

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/username/expense-tracker.git
cd expense-tracker
```

2. **Install dependencies with UV**
```bash
uv sync
```

Or with pip:
```bash
pip install -e .[dev]
```

3. **Set up environment**
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. **Initialize database**
```bash
uv run alembic upgrade head
```

5. **Run the application**
```bash
uv run uvicorn expense_tracker.main:app --reload
```

6. **Open in browser**
```
http://localhost:8000
```

## 📚 API Documentation

Once running, access the automatic API documentation:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🏗 Project Structure

```
expense-tracker/
├── src/expense_tracker/     # Main application package
│   ├── main.py             # FastAPI application entry
│   ├── database.py         # Database configuration
│   ├── config/             # Configuration settings
│   ├── models/             # SQLAlchemy models
│   ├── schemas/            # Pydantic schemas
│   ├── routers/            # FastAPI route handlers
│   ├── repositories/       # Database operations
│   ├── analytics/          # Data analysis modules
│   ├── charts/             # Chart generation
│   └── utils/              # Utility functions
├── templates/              # Jinja2 HTML templates
├── static/                 # CSS, JavaScript, images
├── tests/                  # Test suite
├── alembic/               # Database migrations
└── pyproject.toml         # Project configuration
```

## 🧪 Testing

Run the test suite:
```bash
uv run pytest
```

With coverage report:
```bash
uv run pytest --cov=src/expense_tracker --cov-report=html
```

## 📝 Development

### Code Quality
```bash
# Format code
uv run black .

# Lint code  
uv run ruff check .

# Type checking
uv run mypy src/expense_tracker
```

### Database Migrations
```bash
# Create new migration
uv run alembic revision --autogenerate -m "Description"

# Apply migrations
uv run alembic upgrade head
```

## 🚀 Deployment

### Docker
```bash
docker build -t expense-tracker .
docker run -p 8000:8000 expense-tracker
```

### Production
See `docker-compose.yml` for production deployment with proper database and reverse proxy setup.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`) 
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Data analysis powered by [Pandas](https://pandas.pydata.org/)
- Charts created with [Chart.js](https://www.chartjs.org/) and [Plotly](https://plotly.com/)
- Package management with [UV](https://github.com/astral-sh/uv)

---

**Happy expense tracking! 💸📊**
