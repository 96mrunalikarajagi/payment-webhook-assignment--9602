import hashlib
import hmac

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import PaymentEvent
from .serializers import PaymentEventSerializer


SECRET = "test_secret"


class PaymentWebhookView(APIView):

    def post(self, request):

        
        signature = request.headers.get("X-Razorpay-Signature")

        if not signature:
            return Response(
                {"error": "Signature missing"},
                status=status.HTTP_400_BAD_REQUEST
            )

        
        body = request.body

        
        generated_signature = hmac.new(
            SECRET.encode(),
            body,
            hashlib.sha256
        ).hexdigest()

        
        if not hmac.compare_digest(signature, generated_signature):
            return Response(
                {"error": "Invalid signature"},
                status=status.HTTP_403_FORBIDDEN
            )

        
        event_id = request.data.get("id")

        event_type = request.data.get("event")

        payment_id = (
            request.data
            .get("payload", {})
            .get("payment", {})
            .get("entity", {})
            .get("id")
        )

        
        if not event_id or not payment_id or not event_type:
            return Response(
                {"error": "Invalid payload"},
                status=status.HTTP_400_BAD_REQUEST
            )

        
        if PaymentEvent.objects.filter(event_id=event_id).exists():
            return Response(
                {"message": "Event already processed"},
                status=status.HTTP_200_OK
            )

        serializer = PaymentEventSerializer(
            data={
                "event_id": event_id,
                "payment_id": payment_id,
                "event_type": event_type,
                "payload": request.data,
            }
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    

class PaymentEventsView(APIView):

    def get(self, request, payment_id):

        events = PaymentEvent.objects.filter(
            payment_id=payment_id
        ).order_by("received_at")

        if not events.exists():
            return Response(
                {"message": "No events found"},
                status=status.HTTP_404_NOT_FOUND
            )

        response = []

        for event in events:

            response.append({
                "event_type": event.event_type,
                "received_at": event.received_at
            })

        return Response(response)