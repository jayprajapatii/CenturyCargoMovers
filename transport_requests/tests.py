from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import QuoteRequest


class QuoteRequestTests(TestCase):

    def test_quote_page_loads(self):

        response = self.client.get(
            reverse('transport_requests:request_quote')
        )

        self.assertEqual(response.status_code, 200)

    def test_empty_submission_is_rejected(self):

        response = self.client.post(
            reverse('transport_requests:request_quote'),
            {}
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            QuoteRequest.objects.count(),
            0
        )

    def test_valid_submission(self):

        response = self.client.post(
            reverse('transport_requests:request_quote'),
            {
                'customer_name': 'Demo Customer',
                'email': 'demo@example.com',
                'phone': '9876543210',
                'pickup_address': 'Vadodara',
                'delivery_address': 'Ahmedabad',
                'cargo_description': 'General goods',
                'weight': '100.00',
                'pickup_date': (
                    timezone.localdate() + timedelta(days=1)
                ).isoformat(),
            }
        )

        self.assertEqual(
            QuoteRequest.objects.count(),
            1
        )