# ShopSphere — Full-Stack E-Commerce & Seller Analytics Platform

ShopSphere is a full-stack multi-category marketplace and real-time seller command center built with **Python, Django, Django REST Framework, SimpleJWT, and Tailwind CSS**.

## Key Features
- **Marketplace Storefront:** 36+ products across 6 categories with real-time search, category filtering, price/rating sorting, discount/MRP calculation, and product quick-view modals.
- **Stateless JWT Authentication:** Custom `AbstractUser` model supporting user registration, login, and token-based session persistence.
- **Persistent Cart & Instant Checkout:** Slide-over shopping cart with live quantity updates, one-click *Buy Now* flow, and order history tracking.
- **Race-Condition-Safe Inventory:** Uses `transaction.atomic()` and row-level `select_for_update()` database locks during checkout to prevent overselling under concurrent traffic.
- **Seller & Executive Hub:** Live Gross Merchandise Value (GMV) KPIs, order fulfillment status management, and automated low-stock alerts.

## Tech Stack
- **Backend:** Python, Django 6, Django REST Framework, SimpleJWT, Django CORS Headers
- **Frontend:** HTML5, Tailwind CSS, Vanilla JavaScript (Fetch API)
- **Database:** SQLite (Development) / PostgreSQL-ready

## API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/auth/register/` | Register a new user |
| `POST` | `/api/auth/login/` | Obtain JWT access & refresh tokens |
| `GET` | `/api/products/` | List, search, filter, and sort active products |
| `POST` | `/api/products/seed/` | Populate 36 sample products across 6 categories |
| `GET/POST` | `/api/cart/` | View cart items or add a product |
| `GET/POST` | `/api/orders/` | View order history or place an atomic order |
| `GET` | `/api/dashboard/analytics/` | Fetch GMV revenue, order counts, and low-stock alerts |

## Local Setup
1. Clone the repository: `git clone https://github.com/meghanadarsiai-code/ShopSphere.git`
2. Create and activate a virtual environment: `python -m venv venv` then `.\venv\Scripts\activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run migrations and start the server: `python manage.py migrate` then `python manage.py runserver`
5. Open `http://127.0.0.1:8000/` and click **Load 16 Products** in the top navigation bar.
