from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator
from django.views import View
from .utils import get_all_properties, get_redis_cache_metrics


@cache_page(60 * 15)  # Cache for 15 minutes
def property_list(request):
    """
    View to list all properties with view-level caching.
    Uses @cache_page decorator to cache the entire response for 15 minutes.
    """
    properties = get_all_properties()
    
    # Convert queryset to list of dictionaries for JSON response
    properties_data = []
    for property in properties:
        properties_data.append({
            'id': property.id,
            'title': property.title,
            'description': property.description,
            'price': float(property.price),
            'location': property.location,
            'created_at': property.created_at.isoformat()
        })
    
    return JsonResponse({
        'properties': properties_data,
        'count': len(properties_data)
    })


def cache_metrics(request):
    """
    View to display Redis cache metrics.
    """
    metrics = get_redis_cache_metrics()
    return JsonResponse(metrics)
