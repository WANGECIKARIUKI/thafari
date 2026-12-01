
# Thafari 🦁🌍

### Discover Africa. Experience the Journey.

A full-stack safari and travel booking platform connecting travellers, tour operators, and administrators through a complete travel booking and management experience.

🌐 **Live Website:** https://thafari.vercel.app/

---

## Overview

Thafari is a full-stack travel and safari booking platform designed to simplify the journey of discovering tours, planning trips, making reservations, managing payments, and communicating with tour operators.

The platform brings travellers, tour operators, and administrators into one system, with separate experiences and tools designed around their needs.

Travellers can explore safari experiences, view tour details, book departures, make payments, receive updates, and communicate with tour operators.

Tour operators can manage tours, departures, itineraries, accommodation information, FAQs, and customer bookings.

Administrators have tools for managing users, platform activity, payments, cancellations, refunds, services, and business performance.

## Live Demo

**[Visit Thafari](https://thafari.vercel.app/)**

---

## Features

### 🌍 Tour Discovery

- Browse available safari and tour experiences
- View tour details and destinations
- Explore tour images and descriptions
- View tour pricing and duration
- Explore itineraries
- View accommodation information
- Read tour FAQs
- Discover available departures

### 📅 Booking Management

- Create bookings for available departures
- Select the number of travellers
- Calculate booking totals
- Track booking status
- View booking details
- Receive booking notifications
- Automatic expiry of pending bookings
- Automatic completion of confirmed bookings after the departure has ended
- Cancellation request workflows

### 💳 Payment Management

Thafari includes payment workflows connected to the booking lifecycle.

Features include:

- Online payment processing through Pesapal
- Direct payment submission
- Configurable M-Pesa payment details
- M-Pesa Paybill or Till configuration
- Airtel Money payment configuration
- Bank transfer payment option
- Direct payment transaction reference submission
- Manual verification of direct payments
- Payment status tracking
- Payment history
- Payment confirmation notifications
- Refund management workflows

Payment methods and business payment instructions can be configured through the administration interface.

### 👥 User Authentication & Roles

Thafari supports different user roles:

- **Customer**
- **Tour Operator**
- **Administrator**

Authentication features include:

- User registration
- Login and logout
- Password reset workflow
- JWT-based authentication
- HttpOnly authentication cookies
- Refresh-token handling
- CSRF protection
- Role-based access control
- Restricted routes and access checks

### 🧭 Tour Operator Dashboard

Tour operators can manage their own travel offerings and related operations.

Features include:

- Create and manage tours
- Update tour details
- Manage tour images
- Manage departures
- Manage tour itineraries
- Add accommodation information
- Manage tour FAQs
- View and manage customer bookings
- Review relevant payment activity
- Communicate with customers

### 🛠️ Administration Dashboard

Administrators have access to platform management functionality.

Features include:

- User management
- User role management
- Tour management
- Booking management
- Payment management
- Direct payment verification
- Cancellation request management
- Refund monitoring
- Service management
- Contact information management
- Review management
- Guest inquiry management
- Payment settings
- Notifications
- Messaging
- Business Intelligence

### 📊 Business Intelligence

The platform includes a Business Intelligence dashboard designed to provide operational and business insights.

Areas include:

- Revenue monitoring
- Booking performance
- Customer information
- Tour performance
- Business targets
- Operational metrics

### 🔔 Notifications

An in-app notification system keeps users informed about important platform activity.

Notifications can relate to:

- Booking updates
- Payment updates
- Refund activity
- Messages
- Departures
- Other relevant platform events

Notifications can include links to related areas of the application.

### 💬 Real-Time Messaging

Thafari includes an in-app messaging system for communication between customers and tour operators.

Features include:

- Conversations between customers and tour operators
- Message history
- Conversation management
- Real-time communication using Socket.IO
- Conversation relationships based on customers and tour operators

### 🤖 Ask Thafari

Thafari includes a public AI-powered chatbot designed to help visitors explore travel information.

The chatbot can assist with questions related to public platform information, including:

- Tours
- Destinations
- Departures
- Services
- Contact information
- Payment information
- Tour FAQs

The chatbot is designed to use public platform information rather than private customer records.

### 📩 Guest Inquiries & Contact

Visitors can submit inquiries without necessarily completing the booking process.

The platform also includes contact information management and inquiry handling tools.

### ⭐ Reviews

Thafari includes a review system for collecting and managing customer feedback.

Administrators can review and manage submitted reviews through the platform.

### 📱 Responsive Design

The interface is designed to work across different screen sizes, including:

- Desktop
- Tablet
- Mobile

The application uses responsive layouts and consistent styling to support a user-friendly experience across devices.

---

## User Roles

| Role | Description |
|---|---|
| Customer | Discovers tours, makes bookings and payments, receives notifications, and communicates with tour operators. |
| Tour Operator | Manages tours, departures, itineraries, accommodation, FAQs, bookings, and customer communication. |
| Administrator | Manages users, tours, bookings, payments, refunds, cancellations, services, reviews, inquiries, and platform operations. |

---

## Booking Lifecycle

A typical booking journey follows this flow:

1. A traveller discovers a tour.
2. The traveller explores tour details and available departures.
3. The traveller selects a departure and number of travellers.
4. A booking is created.
5. The traveller proceeds with payment.
6. Payment is processed or submitted for verification.
7. The booking is confirmed once the applicable confirmation process is completed.
8. The traveller receives updates.
9. The traveller can communicate with the tour operator.
10. The booking can be cancelled through the applicable cancellation workflow.
11. Completed bookings are updated after the departure has ended.

### Booking statuses

- `pending`
- `confirmed`
- `cancelled`
- `expired`
- `completed`

---

## Technology Stack

### Frontend

- React
- JavaScript
- Vite
- React Router
- Axios
- Socket.IO Client
- CSS

### Backend

- Python
- Flask
- Flask-SQLAlchemy
- SQLAlchemy
- Flask-Migrate
- Flask-JWT-Extended
- Flask-Bcrypt
- Flask-Mail
- Flask-SocketIO
- Flask-CORS
- Flask-Limiter

### Database

- MySQL

### Real-Time Communication

- Socket.IO
- Flask-SocketIO

### Authentication & Security

- JWT authentication
- HttpOnly cookies
- CSRF protection
- Role-based access control
- Password hashing
- Rate limiting

### Integrations

- Pesapal payment processing
- WhatsApp Cloud API
- OpenAI API for the AI chatbot
- Email services

### Development Tools

- Git
- GitHub
- VS Code
- Postman

### Deployment

- Frontend: Vercel
- Backend: Render
- Database: MySQL

---

## Project Structure

```text
thafari/
│
├── backend/
│   ├── app.py
│   ├── run.py
│   ├── config/
│   ├── decorators/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── sockets/
│   ├── migrations/
│   ├── utils/
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── layouts/
│   │   ├── pages/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── styles/
│   │   └── utils/
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## Running Locally

### Prerequisites

Before running Thafari locally, make sure you have:

- Python
- Node.js
- npm
- MySQL
- Git

---

## 1. Clone the Repository

```bash
git clone https://github.com/WANGECIKARIUKI/thafari.git
```

Navigate into the project:

```bash
cd thafari
```

---

## 2. Backend Setup

Navigate to the backend:

```bash
cd backend
```

### Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file inside the `backend` directory.

Configure the required environment variables for:

- Flask security keys
- JWT configuration
- Database connection
- Email configuration
- Payment provider configuration
- OpenAI configuration
- WhatsApp configuration
- Frontend URL
- Rate-limit storage

**Never commit your `.env` file or expose secret credentials publicly.**

### Database Setup

Create a MySQL database for your local development environment.

Configure the database connection variables in your backend environment.

Run database migrations:

```bash
flask --app app db upgrade
```

### Start the Backend

From the backend directory:

```bash
python run.py
```

The backend will start using the Flask-SocketIO server configuration.

---

## 3. Frontend Setup

Open another terminal and navigate to the frontend:

```bash
cd frontend
```

### Install Dependencies

```bash
npm install
```

### Configure the Frontend Environment

Create a `.env` file inside the frontend directory.

Configure the frontend API URL:

```env
VITE_API_URL=http://localhost:5000/api
```

Use the correct backend URL for your local environment.

### Start the Development Server

```bash
npm run dev
```

Open the development URL provided by Vite in your browser.

---

## Frontend Commands

Start the development server:

```bash
npm run dev
```

Build the production application:

```bash
npm run build
```

Preview the production build:

```bash
npm run preview
```

Run ESLint:

```bash
npm run lint
```

---

## Database Migrations

Thafari uses Flask-Migrate and Alembic to manage database schema changes.

Apply existing migrations:

```bash
flask --app app db upgrade
```

Create a migration after model changes:

```bash
flask --app app db migrate -m "Describe the database change"
```

Apply the new migration:

```bash
flask --app app db upgrade
```

---

## Screenshots

Screenshots of the main application experiences will be added here.

<!-- Add screenshots of the homepage, tours, booking flow, dashboards, and messaging here -->

---

## Security Considerations

Thafari includes security-oriented implementation features such as:

- Password hashing
- JWT authentication
- HttpOnly cookies
- CSRF protection
- Role-based access control
- Rate limiting
- Restricted administrative routes
- Protected backend endpoints
- Environment-based configuration

Production deployment requires appropriate environment configuration, secure HTTPS settings, credential management, database security, and provider configuration.

---

## Project Status

**Full-Stack Application — Core Features Implemented**

Thafari has implemented the core travel booking and management workflows, including:

- Authentication and authorization
- User roles
- Tour discovery
- Tour management
- Departures
- Booking management
- Payment workflows
- Direct payment verification
- Booking expiry
- Cancellation requests
- Refund workflows
- Notifications
- Real-time messaging
- Business Intelligence
- User management
- Guest inquiries
- Reviews
- Services management
- Contact management
- Tour itineraries
- Accommodation information
- Tour FAQs
- Public AI chatbot
- Responsive user interfaces

Further development and production-readiness improvements remain part of the project's ongoing evolution.

---

## Future Development

Potential future improvements include:

- Additional automated testing
- Further production hardening
- Improved monitoring and logging
- Expanded analytics
- Further performance optimization
- Additional integrations
- Continued UX improvements

---

## Vision

Thafari is being developed as more than a simple booking website.

The long-term vision is to make discovering, planning, and experiencing travel easier while giving tour operators the tools they need to manage their businesses and connect with travellers.

---

<p align="center">
  <strong>Thafari — Discover Africa. Experience the Journey. 🦁🌍</strong>
</p>
