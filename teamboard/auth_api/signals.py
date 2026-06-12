import uuid
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Company


@receiver(post_save, sender=Company)
def generate_api_key(sender, instance, created, **kwargs):
    """
    Auto-generate a unique api_key when a Company profile is created for the first time.
    Uses uuid4 + company_id to ensure uniqueness. Saves without triggering the signal again.
    """
    if created and not instance.api_key:
        instance.api_key = f"tb_{uuid.uuid4().hex}_{instance.id}"
        Company.objects.filter(pk=instance.pk).update(api_key=instance.api_key)
