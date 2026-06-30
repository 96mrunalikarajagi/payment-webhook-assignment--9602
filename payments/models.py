from django.db import models

# Create your models here.
from django.db import models


class PaymentEvent(models.Model):
    event_id = models.CharField(max_length=100, unique=True)
    payment_id = models.CharField(max_length=100)
    event_type = models.CharField(max_length=100)
    payload = models.JSONField()
    received_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["received_at"]

    def __str__(self):
        return f"{self.payment_id} - {self.event_type}"
