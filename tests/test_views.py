from django.contrib.auth.models import User
from rest_framework.test import APIClient
from django.test import TestCase

class MenuViews(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='admin', password='admin')
        self.client.login(username='admin', password='admin')

    def test_menu(self):
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, 200)
