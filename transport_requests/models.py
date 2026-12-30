from django.db import models

class QuoteRequest(models.Model):

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('REVIEWED', 'Reviewed'),
        ('QUOTED', 'Quoted'),
        ('CANCELLED', 'Cancelled'),
    ]

    customer_name = models.CharField(max_length=150)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    pickup_address = models.TextField()

    delivery_address = models.TextField()

    cargo_description = models.TextField()

    weight = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    pickup_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Quote #{self.id} - {self.customer_name}"