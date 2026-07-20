from django.test import TestCase
from django.urls import reverse


class SignUpPageTests(TestCase):
    def test_signup_page_renders(self):
        response = self.client.get(reverse('signup'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'User_app/SignUp.html')
