# Overview

This is a Flask-based e-commerce web application that provides a complete online shopping experience. The system features user authentication, product catalog management, shopping cart functionality, order processing, administrative tools, and an intelligent FAQ chatbot for customer support. Users can browse products by category, add items to their cart, complete mock checkout processes, and get instant help through the chatbot, while administrators can manage the product inventory and view order details.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Web Framework
- **Flask**: Core web framework providing request handling, routing, and template rendering
- **Flask-SQLAlchemy**: Database ORM for model definitions and queries
- **Flask-Login**: Session management and user authentication
- **Flask-WTF**: Form handling with CSRF protection and validation

## Frontend Architecture
- **Jinja2 Templates**: Server-side HTML templating with template inheritance
- **Bootstrap 5**: CSS framework for responsive UI components and dark theme
- **Font Awesome**: Icon library for visual elements
- **Custom CSS/JS**: Additional styling and interactive features in static files

## Authentication & Authorization
- **Password Hashing**: Werkzeug's security utilities for secure password storage
- **Session-Based Auth**: Flask-Login manages user sessions with remember-me functionality
- **Role-Based Access**: Admin flag in User model enables administrative features
- **Form Validation**: WTForms provides server-side input validation and CSRF protection

## Database Design
- **SQLAlchemy Models**: Object-relational mapping with clear table relationships
- **User Management**: User accounts with profile information and admin privileges
- **Product Catalog**: Products organized by categories with inventory tracking
- **Shopping Cart**: Session-based cart items linked to user accounts
- **Order System**: Order processing with line items and status tracking

## File Management
- **Image Uploads**: Secure file handling with PIL image processing and resizing
- **Static Assets**: Organized CSS, JavaScript, and uploaded images in static directory
- **File Validation**: Restricted file types and size limits for security

## Application Structure
- **Modular Design**: Separated concerns with dedicated files for models, forms, routes, and utilities
- **Template Inheritance**: Base template with consistent navigation and layout
- **Admin Interface**: Dedicated admin templates and routes for product/order management
- **Chatbot Integration**: FAQ chatbot with floating widget and dedicated chat page for customer support

# External Dependencies

## Core Framework Dependencies
- **Flask**: Web application framework
- **Flask-SQLAlchemy**: Database ORM and migration support
- **Flask-Login**: User session management
- **Flask-WTF**: Form handling and validation
- **WTForms**: Form field definitions and validators

## Database
- **SQLAlchemy**: Database abstraction layer (configured for any SQL database via DATABASE_URL)
- **Connection Pooling**: Configured with pool recycling and pre-ping for reliability

## Image Processing
- **Pillow (PIL)**: Image resizing and format handling for product uploads

## Frontend Assets
- **Bootstrap 5**: CSS framework loaded via CDN
- **Font Awesome 6**: Icon library loaded via CDN

## Security & Utilities
- **Werkzeug**: Password hashing and secure filename handling
- **Secrets**: Cryptographically secure random token generation

## Environment Configuration
- **SESSION_SECRET**: Environment variable for Flask session security
- **DATABASE_URL**: Database connection string from environment
- **File Upload Settings**: Configurable upload directory and size limits

## Recent Changes (August 2025)
- **Added FAQ Chatbot**: Implemented intelligent chatbot for customer support with predefined responses for common questions about shipping, returns, payments, and account management
- **Floating Chat Widget**: Added floating chatbot widget on all pages for easy access to customer support
- **API Endpoints**: Created REST API endpoints for chat functionality (`/api/chat`)
- **Enhanced Navigation**: Added "Help & FAQ" link in the main navigation menu