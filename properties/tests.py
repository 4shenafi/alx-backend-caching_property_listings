from django.test import TestCase
from django.core.cache import cache
from django.test import override_settings
from .models import Property
from .utils import get_all_properties, get_redis_cache_metrics


class PropertyModelTest(TestCase):
    def setUp(self):
        self.property = Property.objects.create(
            title="Test Property",
            description="A test property description",
            price=250000.00,
            location="Test City"
        )

    def test_property_creation(self):
        self.assertEqual(self.property.title, "Test Property")
        self.assertEqual(self.property.price, 250000.00)
        self.assertEqual(self.property.location, "Test City")

    def test_property_str_representation(self):
        self.assertEqual(str(self.property), "Test Property")


class CacheUtilsTest(TestCase):
    def setUp(self):
        # Clear cache before each test
        cache.clear()
        
        # Create test properties
        Property.objects.create(
            title="Property 1",
            description="Description 1",
            price=100000.00,
            location="City 1"
        )
        Property.objects.create(
            title="Property 2",
            description="Description 2",
            price=200000.00,
            location="City 2"
        )

    def test_get_all_properties_cache_miss(self):
        """Test that get_all_properties fetches from database on cache miss"""
        properties = get_all_properties()
        self.assertEqual(len(properties), 2)
        self.assertEqual(properties[0].title, "Property 1")

    def test_get_all_properties_cache_hit(self):
        """Test that get_all_properties returns cached data on cache hit"""
        # First call - should cache the data
        properties1 = get_all_properties()
        
        # Second call - should return cached data
        properties2 = get_all_properties()
        
        self.assertEqual(len(properties1), len(properties2))
        self.assertEqual(properties1[0].title, properties2[0].title)

    def test_cache_invalidation_on_save(self):
        """Test that cache is invalidated when a property is saved"""
        # Get properties to populate cache
        get_all_properties()
        
        # Verify cache is populated
        cached_properties = cache.get('all_properties')
        self.assertIsNotNone(cached_properties)
        
        # Create a new property
        Property.objects.create(
            title="New Property",
            description="New Description",
            price=300000.00,
            location="New City"
        )
        
        # Verify cache is cleared
        cached_properties_after = cache.get('all_properties')
        self.assertIsNone(cached_properties_after)

    def test_cache_invalidation_on_delete(self):
        """Test that cache is invalidated when a property is deleted"""
        # Get properties to populate cache
        get_all_properties()
        
        # Verify cache is populated
        cached_properties = cache.get('all_properties')
        self.assertIsNotNone(cached_properties)
        
        # Delete a property
        Property.objects.first().delete()
        
        # Verify cache is cleared
        cached_properties_after = cache.get('all_properties')
        self.assertIsNone(cached_properties_after)
