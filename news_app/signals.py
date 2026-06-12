"""Signals for article approval notifications."""

import requests

from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Article


@receiver(post_save, sender=Article)
def notify_subscribers_on_approval(sender, instance, **kwargs):
    """
    Send email and external POST request when an article is approved.
    """

    if not instance.approved:
        return

    subscribers = []

    if instance.publisher:
        subscribers.extend(instance.publisher.subscribers.all())

    subscribers.extend(instance.author.followers.all())

    recipient_emails = [
        user.email for user in subscribers if user.email
    ]

    if recipient_emails:
        send_mail(
            subject=f'New Approved Article: {instance.title}',
            message=instance.content,
            from_email='admin@newsapp.com',
            recipient_list=recipient_emails,
            fail_silently=True
        )

    try:
        requests.post(
            'https://httpbin.org/post',
            json={
                'title': instance.title,
                'content': instance.content
            },
            timeout=5
        )
    except requests.RequestException:
        pass
