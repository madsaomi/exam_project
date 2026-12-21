import os
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

User = get_user_model()


class Command(BaseCommand):
    help = "Creates admin user if not exists"

    def handle(self, *args, **options):
        if User.objects.filter(is_superuser=True).exists():
            self.stdout.write("Admin already exists")
            return
        username = os.getenv("ADMIN_USERNAME", "admin")
        email = os.getenv("ADMIN_EMAIL", "admin@example.com")
        password = os.getenv("ADMIN_PASSWORD", "")
        if not password:
            if settings.DEBUG:
                password = "admin123"
            else:
                self.stdout.write(
                    self.style.WARNING(
                        "Skipping admin creation: set ADMIN_PASSWORD when DEBUG=False"
                    )
                )
                return
        User.objects.create_superuser(username, email, password)
        self.stdout.write(self.style.SUCCESS(f"Admin created: {username}"))
