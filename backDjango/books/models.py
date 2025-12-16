from django.db import models
from django.conf import settings
from datetime import datetime

def book_pdf_path(instance, filename):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    ext = filename.split('.')[-1]
    return f'books/{instance.owner.id}/{timestamp}.{ext}'


class Book(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="books"
    )

    # ربط الكتاب بشخص
    person = models.ForeignKey(
        'api.Person',
        on_delete=models.CASCADE,
        related_name='books'
    )

    title = models.CharField(max_length=255)
    pdf = models.FileField(upload_to=book_pdf_path)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
