# ALX Backend Caching Property Listings

A Django-based property listing application with Redis caching at multiple levels. This project demonstrates various caching strategies including view-level caching, low-level queryset caching, and proper cache invalidation techniques.

## Features

- **Multi-level Caching**: View-level caching with `@cache_page` decorator and low-level queryset caching
- **Redis Integration**: Uses Redis as the cache backend for high-performance caching
- **Cache Invalidation**: Automatic cache invalidation using Django signals when properties are created, updated, or deleted
- **Cache Metrics**: Redis cache hit/miss ratio monitoring and analysis
- **Docker Support**: Containerized PostgreSQL and Redis services for easy development setup

## Project Structure

```
alx-backend-caching_property_listings/
├── alx_backend_caching_property_listings/
│   ├── __init__.py
│   ├── settings.py          # Django settings with Redis configuration
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── properties/
│   ├── __init__.py
│   ├── apps.py              # App configuration with signal imports
│   ├── models.py            # Property model
│   ├── views.py             # Views with caching decorators
│   ├── urls.py              # Property app URLs
│   ├── utils.py             # Cache utilities and metrics
│   ├── signals.py           # Cache invalidation signals
│   ├── admin.py             # Django admin configuration
│   ├── tests.py             # Test cases
│   └── migrations/
├── docker-compose.yml       # PostgreSQL and Redis services
├── requirements.txt         # Python dependencies
└── manage.py
```

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Start Docker Services**:
   ```bash
   docker-compose up -d
   ```

3. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

4. **Create Superuser** (optional):
   ```bash
   python manage.py createsuperuser
   ```

5. **Run Development Server**:
   ```bash
   python manage.py runserver
   ```

## API Endpoints

- `GET /properties/` - List all properties (cached for 15 minutes)
- `GET /properties/metrics/` - View Redis cache metrics
- `GET /admin/` - Django admin interface

## Caching Implementation

### 1. View-Level Caching
The property list view uses `@cache_page(60 * 15)` to cache the entire HTTP response for 15 minutes.

### 2. Low-Level Caching
The `get_all_properties()` function in `utils.py` implements queryset caching:
- Checks Redis for cached data first
- Fetches from database on cache miss
- Stores results in Redis for 1 hour
- Returns cached data on subsequent requests

### 3. Cache Invalidation
Django signals automatically invalidate the cache when properties are created, updated, or deleted:
- `post_save` signal clears cache on property save
- `post_delete` signal clears cache on property deletion

### 4. Cache Metrics
The `get_redis_cache_metrics()` function provides:
- Keyspace hits and misses
- Total cache requests
- Hit ratio percentage
- Detailed logging of cache performance

## Technologies Used

- **Django 4.2.7**: Web framework
- **PostgreSQL**: Relational database
- **Redis**: In-memory cache store
- **Docker**: Containerization
- **django-redis**: Redis cache backend for Django
- **psycopg2-binary**: PostgreSQL adapter

## Testing

Run the test suite:
```bash
python manage.py test
```

The tests cover:
- Property model functionality
- Cache hit/miss scenarios
- Cache invalidation on model changes
- Utility function behavior

## Performance Benefits

This caching implementation provides:
- **Reduced Database Load**: Frequently accessed data served from Redis
- **Faster Response Times**: Sub-second response times for cached data
- **Scalability**: Handles high traffic with minimal database queries
- **Data Consistency**: Automatic cache invalidation maintains data integrity

## Real-World Applications

This pattern is ideal for:
- High-traffic listing platforms (real estate, e-commerce)
- Applications with expensive database queries
- Systems requiring sub-second response times
- Platforms needing to scale efficiently under load
