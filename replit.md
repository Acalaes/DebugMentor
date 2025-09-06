# DebugMentor

## Overview

DebugMentor is a web-based bug tracking and management application that allows users to create accounts and track their software bugs. The application is built with Flask and provides a simple interface for users to register, log in, and manage their bug reports. Each bug entry includes a title, detailed description, optional URL, and resolution status. The application features a clean, responsive design with Bootstrap styling and is designed to help developers organize and track their debugging efforts.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Web Framework
The application uses Flask as the core web framework, providing a lightweight and flexible foundation for the web application. Flask was chosen for its simplicity and ease of development, making it ideal for a focused bug tracking application.

### Database Layer
**ORM**: Flask-SQLAlchemy is used as the Object-Relational Mapping tool, providing a Pythonic interface to the database and handling SQL operations through declarative models.

**Database**: The application supports both SQLite (for development) and PostgreSQL (via DATABASE_URL environment variable), allowing for easy local development and production deployment. SQLite provides zero-configuration development while PostgreSQL offers production-grade performance and features.

**Schema Design**: The database consists of two main entities:
- User model with authentication fields and relationship to bugs
- Bug model with tracking fields and foreign key relationship to users
- One-to-many relationship between users and bugs with cascade deletion

### Authentication System
**Flask-Login**: Handles user session management, login/logout functionality, and route protection. Provides decorator-based authentication for protecting sensitive routes.

**Password Security**: Uses Werkzeug's security utilities for password hashing and verification, ensuring passwords are never stored in plain text.

**Session Management**: Flask sessions with configurable secret key for secure session handling.

### Form Handling
**WTForms Integration**: Flask-WTF provides form validation, CSRF protection, and clean form rendering. Forms include comprehensive validation for user registration, login, and bug management with client-side styling integration.

### Frontend Architecture
**Template Engine**: Jinja2 templating with a base template system for consistent layout and styling across all pages.

**Styling Framework**: Bootstrap 5 for responsive design and consistent UI components, with custom CSS for branding and specific styling needs.

**Client-side Functionality**: Custom JavaScript for enhanced user interactions including form loading states, auto-hiding alerts, confirmation dialogs, and keyboard shortcuts.

### Application Structure
**Modular Design**: Separated concerns with distinct modules:
- `app.py`: Application factory and configuration
- `models.py`: Database models and relationships  
- `routes.py`: URL routing and view logic
- `forms.py`: Form definitions and validation
- `main.py`: Application entry point

**Static Assets**: Organized static files (CSS, JavaScript) for frontend functionality and styling.

**Template Organization**: Structured template hierarchy with base template and specific page templates.

## External Dependencies

### Core Framework Dependencies
- **Flask**: Web application framework
- **Flask-SQLAlchemy**: Database ORM and integration
- **Flask-Login**: User authentication and session management
- **Flask-WTF**: Form handling and CSRF protection
- **WTForms**: Form validation and rendering

### Frontend Dependencies
- **Bootstrap 5**: CSS framework for responsive design (CDN)
- **Font Awesome**: Icon library for UI elements (CDN)

### Security and Utilities
- **Werkzeug**: Password hashing and security utilities
- **ProxyFix**: WSGI middleware for handling proxy headers

### Database Support
- **SQLite**: Default development database (built-in Python)
- **PostgreSQL**: Production database option (via environment configuration)

### Environment Configuration
- **Environment Variables**: 
  - `DATABASE_URL`: Database connection string
  - `SESSION_SECRET`: Application secret key for sessions