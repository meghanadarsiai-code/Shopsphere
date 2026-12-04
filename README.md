# ShopSphere — Full-Stack Multi-Category E-Commerce & Seller Analytics Platform

🔗 **Live Deployed Application:** [https://shopsphere-x1gi.onrender.com](https://shopsphere-x1gi.onrender.com)  
*(Note: Hosted on Render's free tier—if the server wakes from sleep, allow ~30 seconds for initial load and click **⚡ Load 16 Products** in the top navigation bar to populate all 36 catalog items.)*

---

## Project Overview
**ShopSphere** is an end-to-end, full-stack e-commerce marketplace and executive seller analytics platform built with **Python, Django, Django REST Framework, SimpleJWT, and Tailwind CSS**.

Designed to mirror real-world multi-category platforms like Amazon and Flipkart, ShopSphere combines a responsive customer storefront with a live **Seller Hub** command center. Rather than stopping at basic CRUD operations, the backend is engineered around production-grade reliability—solving concurrent inventory race conditions, stateless token authentication, ORM query optimization, and real-time revenue aggregation.

---

## Real-World Use Cases & Why It Matters
* **For Online Shoppers:** Provides fast product discovery across 6 categories (*Mobiles & Tablets, Electronics & Laptops, Gaming & Audio, Fashion & Footwear, Watches & Bags, Home & Kitchen*) with live keyword search, price/rating sorting, discount/MRP breakdowns, quick-view product modals, persistent carts, and order tracking.
* **For Store Owners & Sellers:** Eliminates manual spreadsheet tracking via an integrated **Seller Hub** that computes live Gross Merchandise Value (GMV), flags low-stock inventory (`≤ 15` units), and enables one-click order fulfillment status updates (`PENDING` → `CONFIRMED` → `SHIPPED` → `DELIVERED`).
* **For High-Concurrency Retail Operations:** Protects inventory accuracy during flash sales by locking database rows during checkout so multiple buyers cannot purchase the same last unit simultaneously.

---

## System Architecture & Engineering Highlights

1. **ACID-Compliant Checkout & Concurrency Control (`orders/views.py`):**
   * Wraps order creation, stock deduction, and cart clearing inside `django.db.transaction.atomic()`.
   * Uses row-level database locking (`Product.objects.select_for_update()`) when validating inventory during checkout—preventing overselling and automatically rolling back the transaction if stock runs out mid-request.
2. **Custom User Schema & Stateless JWT Authentication (`users/`):**
   * Extends Django's `AbstractUser` (`AUTH_USER_MODEL = 'users.User'`) prior to initial database migrations to support phone numbers and shipping addresses natively.
   * Secures cart, checkout, order history, and seller analytics endpoints using `djangorestframework-simplejwt` (`Bearer` access & refresh tokens).
3. **N+1 ORM Query Elimination (`products/` & `orders/`):**
   * Uses `.select_related('category')` on product catalog queries and `.prefetch_related('items')` on customer and dashboard order queries, keeping database round-trips constant regardless of catalog or order volume.
4. **Production Cloud Deployment (`Render` + `Gunicorn` + `WhiteNoise`):**
   * Configured with `Gunicorn` WSGI workers and `WhiteNoise` static asset serving for cloud hosting.

---

## Key Features
* **Multi-Category Storefront:** 36 curated SKUs across 6 departments with instant search, category filtering, price/rating sorting, discount percentages, and quick-view specification modals.
* **Persistent Shopping Cart & Instant Checkout:** Authenticated cart drawer with live `+`/`-` quantity controls, dynamic subtotal calculation, and one-click **Buy Now** checkout.
* **Customer Order Lifecycle Tracking:** Dedicated **Returns & Orders** view displaying itemized receipts, shipping destinations, and live delivery status badges.
* **Executive Seller Hub:** Real-time dashboard tracking Gross Revenue (GMV), total orders, active SKUs, registered users, low-stock alerts, and interactive order status controls.

---

## Tech Stack
* **Backend:** Python 3.12, Django 6, Django REST Framework, SimpleJWT, Django CORS Headers
* **Frontend:** HTML5, Tailwind CSS, Vanilla JavaScript (Asynchronous REST Fetch API)
* **Deployment & Server:** Render Cloud, Gunicorn, WhiteNoise
* **Database:** SQLite (Demo/Development) / PostgreSQL-compatible ORM schema

---

## REST API Endpoints
| Method | Endpoint | Auth | Description |
| :--- | :--- | :---: | :--- |
| `POST` | `/api/auth/register/` | Public | Register a new customer account |
| `POST` | `/api/auth/login/` | Public | Authenticate user and receive JWT `access` & `refresh` tokens |
| `GET` | `/api/products/` | Public | List, search (`?search=`), filter (`?category=`), and sort (`?ordering=`) products |
| `POST` | `/api/products/seed/` | Public | Populate all 36 sample products across 6 categories |
| `GET` / `POST` | `/api/cart/` | JWT | Retrieve current user's cart items or add a product |
| `PATCH` / `DELETE` | `/api/cart/<id>/` | JWT | Update item quantity or remove item from cart |
| `GET` / `POST` | `/api/orders/` | JWT | Retrieve user order history or execute atomic checkout |
| `PATCH` | `/api/orders/<id>/status/` | JWT | Update order fulfillment status (`CONFIRMED`, `SHIPPED`, `DELIVERED`, etc.) |
| `GET` | `/api/dashboard/analytics/` | JWT | Fetch live GMV revenue, order KPIs, and low-stock alerts |

---

## Local Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/meghanadarsiai-code/ShopSphere.git](https://github.com/meghanadarsiai-code/ShopSphere.git)
   cd ShopSphere
