from django.db.models.signals import post_save

from django.dispatch import receiver

from .models import Entry


@receiver(post_save, sender=Entry)
def log_entry(sender, instance, created, **kwargs):

    if created:

        print(
            f"""
            Nouvelle activité enregistrée
            Auteur : {instance.auteur}
            Date : {instance.date_creation}
            """
        )