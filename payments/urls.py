from django.urls import path
from .views import PaymentWebhookView, PaymentEventsView

urlpatterns = [

    path(
        "webhook/payments",
        PaymentWebhookView.as_view(),
        name="payment-webhook"
    ),

    path(
        "payments/<str:payment_id>/events",
        PaymentEventsView.as_view(),
        name="payment-events"
    ),
]