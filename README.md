# 📅 BookingBot — Smart Appointment System

> **Intelligent appointment scheduling system via Telegram with integrated payment processing**

BookingBot is a comprehensive schedule and booking management system built on modern technology stack. The project combines a user-friendly Telegram bot for clients, a powerful REST API for integrations, and an admin panel for managing all processes.

**Perfect for:**
- 💼 Beauty salons, barbershops, clinics
- 🏋️ Fitness centers and yoga studios
- 👨‍💼 Consultants and trainers
- 🛍️ Any service requiring advance booking

**Key Features:**
- ✅ Full automation of the booking process
- ✅ Stripe integration for secure payment processing
- ✅ Smart distribution of available slots
- ✅ Booking history for each user
- ✅ Admin panel for schedule management
- ✅ Docker for quick deployment

## 🚀 Key Features

### 🤖 Telegram Bot
- 📅 **Interactive Calendar** — convenient date and time selection via inline buttons
- 🧠 **Smart Schedule System** — automatic availability checking in the database
- 💳 **Secure Payments** — Stripe integration for payment processing
- 👤 **User Dashboard** — booking history and payment statuses (Paid/Pending)
- 🔔 **Notifications** — instant feedback for every action

### ⚙️ Backend API
- **FastAPI** — asynchronous API with automatic Swagger documentation
- **PostgreSQL + SQLAlchemy** — reliable data storage with async support
- **Alembic Migrations** — database schema versioning
- **Admin Panel** — web interface for complete system management

### 🐳 DevOps & Deployment
- **Docker + Docker Compose** — single command to run the entire system
- **Containerization** — service isolation for stability
- **Production-ready** — ready for server deployment

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|----------|
| 🐍 **Language** | Python 3.11+ |
| 🌐 **Backend** | FastAPI, Pydantic, SQLAlchemy (Async) |
| 🤖 **Bot Framework** | Aiogram 3.x |
| 🗄️ **Database** | PostgreSQL 15 |
| 💳 **Payments** | Stripe API |
| 🐳 **Containerization** | Docker, Docker Compose |
| 🗃️ **Migrations** | Alembic |

---

## ⚡ Quick Start (Docker)

> This is the recommended way to run the project. Make sure Docker and Docker Compose are installed.

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/booking-bot.git
cd booking-bot
```

### 2️⃣ Set Up Environment Variables

Create a `.env` file in the project root:

```env
# 🗄️ Database
POSTGRES_USER=postgres
POSTGRES_PASSWORD=yourpassword
POSTGRES_DB=booking_db
POSTGRES_HOST=db
POSTGRES_PORT=5432
DATABASE_URL=postgresql+asyncpg://postgres:yourpassword@db:5432/booking_db

# 🔐 Security
SECRET_KEY=super_secret_key_change_this_in_production

# 🤖 Telegram Bot
BOT_TOKEN=12345:YourBotTokenFromBotFather

# 💳 Stripe
STRIPE_API_KEY=sk_test_your_stripe_key_here
```

### 3️⃣ Run the System
```bash
docker-compose up --build
```

The project will be available at:
- 🌐 **Admin Panel:** http://localhost:8000/admin
- 📚 **API Docs (Swagger):** http://localhost:8000/docs  
- 🤖 **Telegram Bot:** Open your bot in Telegram

---

## 💻 Local Development (Without Docker)

For debugging without containers:

```bash
# 1. Create virtual environment
python -m venv .venv
source .venv/bin/activate  # or: .venv\Scripts\activate on Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Update .env (change POSTGRES_HOST to localhost)
# POSTGRES_HOST=localhost

# 4. Run only database in Docker
docker-compose up -d db

# 5. Apply database migrations
alembic upgrade head

# 6. Run services in separate terminals:

# Terminal 1 - Backend API
uvicorn app.main:app --reload

# Terminal 2 - Telegram Bot
python -m bot.main
```

After startup:
- 📚 API will be available at: http://localhost:8000
- 🤖 Bot will listen for messages in Telegram

---

## 📁 Project Structure

```
booking_bot/
├── app/                          # 🌐 Backend Application
│   ├── api/
│   │   ├── admin.py             # Admin panel endpoints
│   │   └── endpoints.py         # REST API endpoints
│   ├── core/
│   │   └── config.py            # Configuration and environment variables
│   ├── db/
│   │   └── session.py           # Database session manager
│   ├── models/
│   │   ├── base.py              # Base model class
│   │   ├── user.py              # User model
│   │   └── booking.py           # Booking model
│   ├── schemas/
│   │   └── booking.py           # Pydantic schemas for validation
│   ├── services/
│   │   ├── booking_service.py   # Booking business logic
│   │   ├── payment_service.py   # Stripe integration
│   │   └── schedule_service.py  # Schedule management
│   ├── templates/
│   │   └── admin.html           # Admin panel HTML
│   └── main.py                  # FastAPI entry point
│
├── bot/                          # 🤖 Telegram Bot
│   ├── handlers/
│   │   ├── common.py            # Common handlers
│   │   └── booking.py           # Booking handlers
│   ├── keyboards/
│   │   └── booking_kb.py        # Inline and reply keyboards
│   ├── states.py                # FSM states
│   └── main.py                  # Bot entry point
│
├── alembic/                      # 🗃️ Database Migrations
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
│
├── docker-compose.yml            # Container configuration
├── Dockerfile                    # Docker image
├── requirements.txt              # Python dependencies
├── alembic.ini                   # Alembic config
└── README.md                     # This file
```

---

## 🔧 API Endpoints

### Users
```http
GET    /api/users                # Get all users
GET    /api/users/{user_id}      # Get a user
POST   /api/users                # Create a user
```

### Bookings
```http
GET    /api/bookings             # Get all bookings
GET    /api/bookings/{id}        # Get a specific booking
POST   /api/bookings             # Create a booking
PUT    /api/bookings/{id}        # Update a booking
DELETE /api/bookings/{id}        # Cancel a booking
```

### Schedule
```http
GET    /api/schedule/slots       # Get available slots
GET    /api/schedule/availability # Check availability
```

---

## 🤖 Telegram Bot Commands

- `/start` — Start the bot and receive a greeting
- `/bookings` — My bookings and history
- `/book` — Create a new booking
- `/cancel` — Cancel the last booking

---

## 💳 Stripe Integration

### Test Cards for Development
```
Successful payment: 4242 4242 4242 4242
Declined payment: 4000 0000 0000 0002
Any future date: 12/25
CVC: any 3 digits
```

> ⚠️ Use only `sk_test_*` keys in development mode!

---

## 🧪 Testing

```bash
# Run tests
pytest

# With coverage
pytest --cov=app --cov=bot
```

---

## 📚 Documentation

- 📖 [FastAPI Docs](https://fastapi.tiangolo.com/) — Complete framework documentation
- 🤖 [Aiogram Docs](https://docs.aiogram.dev/) — Bot framework documentation
- 🐘 [SQLAlchemy Async](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html) — Async database operations
- 💳 [Stripe API](https://stripe.com/docs/api) — Payment API
- 🐳 [Docker Compose](https://docs.docker.com/compose/) — Container orchestration

---

## 🐛 Troubleshooting

### Database Connection Error
```
error: could not translate host name "db" to address
```
**Solution:** Make sure the database container is running: `docker-compose up -d db`

### Bot Not Receiving Messages
```
Check your BOT_TOKEN in .env - must be a valid token from BotFather
```

### CORS Errors When Requesting from Frontend
Check `app/core/config.py` and make sure `CORS_ORIGINS` includes your address

---

## 📝 License

This project is distributed under the **MIT** License. See the `LICENSE` file for details.

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📧 Contact

- 👨‍💻 **Developer:** Matvii Bilokin
- 📬 **Email:** blknmmt@gmail.com
- 🐦 **Twitter:** [@BlowestThe](https://x.com/blowestthe)

---

## 🙏 Acknowledgments

Thank you for using BookingBot! If the project was helpful, please star it on GitHub.

**Made with ❤️ by Matvii Bilokin**