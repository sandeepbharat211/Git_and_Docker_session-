from rest_framework.test import APITestCase

from accounts.models import User
from .models import ChildProfile


class ChildProfileTests(APITestCase):
    def setUp(self):
        self.a = User.objects.create_user(email="a@example.com", password="Password12345", name="A")
        self.b = User.objects.create_user(email="b@example.com", password="Password12345", name="B")
        self.child_b = ChildProfile.objects.create(parent=self.b, display_name="Zoe", age_band="4-6")

    def test_requires_login(self):
        self.assertEqual(self.client.get("/api/children/").status_code, 401)

    def test_parent_creates_child(self):
        self.client.force_authenticate(self.a)
        res = self.client.post("/api/children/", {
            "display_name": "Mia", "buddy": "fox", "age_band": "4-6",
            "interests": ["animals", "numbers"], "daily_goal_minutes": 10,
        }, format="json")
        self.assertEqual(res.status_code, 201)
        self.assertEqual(ChildProfile.objects.get(display_name="Mia").parent, self.a)

    def test_cannot_see_other_parents_child(self):
        self.client.force_authenticate(self.a)
        self.assertEqual(self.client.get(f"/api/children/{self.child_b.id}/").status_code, 404)
        self.assertEqual(len(self.client.get("/api/children/").json()), 0)

    def test_invalid_interest_rejected(self):
        self.client.force_authenticate(self.a)
        res = self.client.post("/api/children/", {
            "display_name": "Mia", "age_band": "4-6", "interests": ["weapons"],
        }, format="json")
        self.assertEqual(res.status_code, 400)