from django.test import TestCase
from django.urls import reverse


class HomePageTest(TestCase):

    def test_homepage_loads(self):
        response = self.client.get(reverse('core:home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Century Cargo Movers')