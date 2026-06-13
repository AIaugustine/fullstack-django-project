# DesAlright

A polished, responsive real estate web application built with Django and Bootstrap 5.  
DesAlright presents property listings, agent profiles, client testimonials, property reviews, and a clean user experience designed to feel modern, trustworthy, and easy to navigate.

> This project was built with an employer-facing standard in mind: strong UI presentation, reusable templates, responsive layouts, and practical Django features such as authentication, CRUD operations, and role-based access.

---

## Live Features

- **Homepage hero carousel** with featured luxury property highlights
- **Services section** showcasing the real estate support offered
- **Agent profiles** with contact details and social links
- **Testimonials section** for trust-building and social proof
- **Property listings page** with searchable listings
- **Property detail page** with:
  - full property image display
  - pricing
  - listed-by information
  - star ratings
  - review submission form
  - public reviews feed
- **Property management actions**
  - add property
  - edit property
  - delete property
- **Authentication-aware navigation**
  - sign up
  - log in
  - log out
  - agent application access
- **Role-based permissions**
  - property owners can edit/delete their own listings
  - superusers can manage listings and review agent applications
- **Responsive design** for mobile, tablet, and desktop devices
- **Reusable base template** for consistent structure across pages
- **Custom styling and animations** layered on top of Bootstrap 5

---

## Tech Stack

- **Backend:** Django
- **Frontend:** HTML, CSS, Bootstrap 5, Bootstrap Icons
- **Templates:** Django Template Language
- **Assets:** Static files, custom images, Google Fonts
- **Key UX patterns:** responsive layout, carousel, cards, badges, breadcrumbs, forms, alerts, and clean content hierarchy

---

## What Makes This Project Stand Out

DesAlright is more than a simple listings site. It demonstrates the ability to build a complete, professional-looking web platform with:

- **modular Django templates**
- **clean separation of layout and page content**
- **reusable UI components**
- **search functionality**
- **authentication-aware page behavior**
- **review/rating interaction**
- **permission-sensitive actions**
- **careful attention to presentation and branding**

For an employer, this project shows that the developer can combine backend logic with polished frontend execution to create something that feels ready for real users.

---

## Core Pages

### Home
The homepage introduces the brand with a full-width carousel, service highlights, agent profiles, and testimonials.

### Properties
Users can browse featured listings, search properties by keyword, and open each listing for more detail.

### Property Detail
Each listing has a dedicated details page with pricing, owner information, review submission, and public feedback.

### Edit Property
Authenticated users can update existing listings using a clean, styled form interface.

### Shared Layout
A global navigation bar, reusable footer, and consistent design language are applied across the project through a base template.

---

## Key Functionality in the Code

### Search
The properties page supports searching by title, description, type, or price.

### Reviews and Ratings
Users can leave ratings and comments on property detail pages, giving the platform a more interactive and trustworthy feel.

### Permission Logic
The UI respects ownership and admin privileges, only showing edit/delete actions to the right users.

### Reusable UI Structure
The base template centralizes navigation, footer, scripts, and styles so the whole site stays consistent.

---

## Project Structure


---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/your-username/desalright.git
cd desalright
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # macOS/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a superuser
```bash
python manage.py createsuperuser
```

### 6. Start the development server
```bash
python manage.py runserver
```

Then open the app in your browser.

---

## Environment Notes

If your project uses external services such as email, media uploads, or database settings, configure them in your `.env` file or Django settings before running the project locally.

---

## Future Improvements

- saved favorites / wishlist
- advanced image gallery for listings
- payment or booking flow for premium listings

---

## Why This Project Matters

DesAlright shows the ability to build a complete, professional Django application with a strong user interface, practical business logic, and a clear real-world use case. It is the kind of project that helps demonstrate readiness for junior developer roles because it combines:

- real application structure
- reusable templates
- database-driven content
- authenticated user actions
- attractive presentation
- thoughtful user experience

---

## Contact

Built by **Andrew Idoko Augustine**  
Project: **DesAlright Real Estate Platform**

---

## License

This project is available for educational use unless otherwise authorized by the repository owner.
