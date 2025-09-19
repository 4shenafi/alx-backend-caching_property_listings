from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
import logging
from .models import Property

logger = logging.getLogger(__name__)


@receiver(post_save, sender=Property)
def invalidate_cache_on_save(sender, instance, **kwargs):
    """
    Signal handler to invalidate the all_properties cache when a Property is saved.
    """
    logger.info(f"Property {instance.id} saved - invalidating all_properties cache")
    cache.delete('all_properties')


@receiver(post_delete, sender=Property)
def invalidate_cache_on_delete(sender, instance, **kwargs):
    """
    Signal handler to invalidate the all_properties cache when a Property is deleted.
    """
    logger.info(f"Property {instance.id} deleted - invalidating all_properties cache")
    cache.delete('all_properties')
