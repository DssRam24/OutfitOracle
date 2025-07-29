# SmartFit Planner - Charisma & Confidence Fashion System

## Overview

SmartFit Planner is a Flask-based web application designed to help users build confidence and charisma through strategic outfit planning. The application combines color psychology, style assessment, and confidence-building algorithms to generate personalized wardrobe recommendations that maximize the user's presence and charisma.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 with Flask for server-side rendering
- **Styling Framework**: Bootstrap 5 for responsive design and components
- **UI Library**: Font Awesome for icons, Google Fonts (Playfair Display & Inter) for typography
- **JavaScript**: Custom vanilla JavaScript for dynamic interactions and animations
- **Design Philosophy**: Confidence-focused design with charisma color psychology integration

### Backend Architecture
- **Framework**: Flask (Python web framework)
- **Architecture Pattern**: MVC (Model-View-Controller) with Flask blueprints approach
- **Database ORM**: SQLAlchemy with Flask-SQLAlchemy extension
- **File Structure**: Modular separation with dedicated modules for core functionality

### Data Storage Solutions
- **Primary Database**: SQLite (configurable to PostgreSQL via DATABASE_URL environment variable)
- **ORM**: SQLAlchemy with declarative base model
- **Connection Pooling**: Configured with pool_recycle (300s) and pool_pre_ping for reliability
- **File Storage**: Local file system for uploaded clothing item images (static/uploads directory)

## Key Components

### Core Engines
1. **CharismaEngine** (`charisma_engine.py`)
   - Advanced outfit generation with confidence-building algorithms
   - Color psychology integration for maximum impact
   - Confidence boost scoring system based on multiple factors

2. **ColorPsychology** (`color_psychology.py`)
   - Scientific color confidence mappings for wardrobe items
   - Powerful color combination recommendations
   - Avoidance patterns for low-confidence color pairings

3. **WeatherService** (`weather_service.py`)
   - OpenWeatherMap API integration for weather-appropriate recommendations
   - Mock weather data fallback for development environments
   - 7-day forecast support for weekly planning

### Data Models
1. **ClothingItem**: Individual wardrobe pieces with confidence metrics
2. **Outfit**: Complete outfit combinations with charisma scoring
3. **OutfitRating**: User feedback system for outfit performance
4. **WeeklyPlan**: 7-day confidence-building outfit schedules

### Route Handlers (`routes.py`)
- Dashboard with confidence metrics and wardrobe analytics
- Wardrobe management with filtering and search capabilities
- Outfit generation with charisma optimization
- Weekly planning with weather integration
- Item management with confidence assessment

## Data Flow

### Outfit Generation Process
1. User selects occasion, weather conditions, and confidence level target
2. CharismaEngine analyzes available wardrobe items
3. ColorPsychology engine calculates color confidence scores
4. Algorithm combines fit ratings, formality levels, and brand prestige
5. System generates optimized outfit with charisma score
6. WeatherService validates weather appropriateness
7. Final outfit presented with confidence-building tips

### Confidence Scoring Algorithm
- **Color Psychology (30%)**: Scientific color confidence mappings
- **Fit Rating (40%)**: User-assessed garment fit quality
- **Formality Bonus (20%)**: Occasion-appropriate formality level
- **Brand Prestige (10%)**: Premium brand recognition factor

### Wardrobe Analytics
- Real-time confidence score calculations
- Wardrobe gap analysis for charisma optimization
- Usage tracking for high-performing outfit combinations
- Seasonal and formality distribution analysis

## External Dependencies

### API Integrations
- **OpenWeatherMap API**: Weather data for outfit appropriateness
  - Current weather conditions
  - 7-day forecasting
  - Temperature and humidity factors

### Frontend Libraries
- **Bootstrap 5**: Responsive UI framework
- **Font Awesome 6.4.0**: Icon library
- **Google Fonts**: Typography (Playfair Display, Inter)

### Python Dependencies
- **Flask**: Web framework
- **SQLAlchemy**: Database ORM
- **Werkzeug**: WSGI utilities and file handling
- **Requests**: HTTP client for weather API calls

### File Upload System
- **Supported Formats**: PNG, JPG, JPEG, GIF, WebP
- **Size Limit**: 16MB maximum file size
- **Storage**: Local filesystem with secure filename handling
- **Path Structure**: static/uploads directory organization

## Deployment Strategy

### Environment Configuration
- **Development**: SQLite database with debug mode enabled
- **Production**: Configurable via environment variables
  - `DATABASE_URL`: Database connection string
  - `SESSION_SECRET`: Flask session encryption key
  - `OPENWEATHER_API_KEY`: Weather service API key

### Database Setup
- Automatic table creation on application startup
- SQLAlchemy migration support for schema changes
- Connection pooling configured for production reliability

### Static Asset Management
- CSS and JavaScript files served from static directory
- Image uploads managed through Flask's secure file handling
- CDN-ready structure for external asset hosting

### Security Features
- ProxyFix middleware for proper header handling behind proxies
- Secure filename sanitization for uploads
- Session management with configurable secret keys
- File type validation for upload security

### Performance Considerations
- Database connection pooling with health checks
- Optimized query patterns with SQLAlchemy
- Image upload size limits to prevent resource exhaustion
- Caching opportunities for color psychology calculations