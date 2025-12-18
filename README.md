# 📚 BookVault

A modern book management application built with Django. Organize your personal library, track authors and publishers, and leave reviews for your favorite reads.

![Python](https://img.shields.io/badge/Python-3.12+-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-6.0-green?style=flat-square&logo=django)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat-square&logo=bootstrap)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

## ✨ Features

- **📖 Book Management** - Add, edit, and delete books with cover images, ISBN, descriptions, and publication details
- **✍️ Author Profiles** - Track author information including bio and profile pictures
- **🏢 Publisher Directory** - Manage publisher details with website links
- **⭐ Reviews & Ratings** - Leave star ratings and reviews for books
- **🔍 Search** - Quickly find books by title
- **📱 Responsive Design** - Beautiful dark theme UI that works on all devices
- **🔌 REST API** - Full API access for all resources

## 🖼️ Screenshots

| Home | Books | Book Details |
|------|-------|--------------|
| Hero section with stats | Grid view with search | Full details with reviews |

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/bookvault.git
   cd bookvault
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Start the server**
   ```bash
   python manage.py runserver
   ```

6. **Visit** `http://127.0.0.1:8000`

## 🔌 API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/books/` | List all books |
| `GET /api/authors/` | List all authors |
| `GET /api/publishers/` | List all publishers |
| `GET /api/reviews/` | List all reviews |

Interactive API documentation available at `/api/`

## 🛠️ Tech Stack

- **Backend:** Django 6.0, Django REST Framework
- **Frontend:** Bootstrap 5.3, Bootstrap Icons
- **Database:** SQLite (dev) / PostgreSQL (production)
- **Deployment:** Render / Vercel ready

## 📁 Project Structure

```
myproject/
├── myapp/
│   ├── templates/myapp/    # HTML templates
│   ├── static/myapp/       # Static files
│   ├── migrations/         # Database migrations
│   ├── models.py           # Book, Author, Publisher, Review
│   ├── views.py            # Class-based views
│   ├── serializers.py      # DRF serializers
│   └── urls.py             # URL routing
├── myproject/
│   ├── settings.py         # Django settings
│   └── urls.py             # Main URL config
├── requirements.txt
└── manage.py
```

## 🌐 Deployment

### Render
1. Connect GitHub repo
2. Set environment variables:
   - `DJANGO_SECRET_KEY`
   - `DJANGO_DEBUG=False`
   - `DATABASE_URL` (optional)
3. Build command: `./build.sh`
4. Start command: `gunicorn myproject.wsgi:application`

### Vercel
1. Import GitHub repo
2. Set environment variables
3. Deploy!

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

<p align="center">Made with ❤️ and Django</p>
