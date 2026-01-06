from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import AccessLog
import os


class AccessLogModelTest(TestCase):
    """Test the AccessLog model"""

    def setUp(self):
        self.access_log = AccessLog.objects.create(
            card_id="C1001",
            door_name="Main Entrance",
            access_granted=True
        )

    def test_access_log_creation(self):
        """Test that an AccessLog can be created"""
        self.assertEqual(self.access_log.card_id, "C1001")
        self.assertEqual(self.access_log.door_name, "Main Entrance")
        self.assertTrue(self.access_log.access_granted)
        self.assertIsNotNone(self.access_log.timestamp)

    def test_access_log_str(self):
        """Test the string representation of AccessLog"""
        expected_str = "C1001 - Main Entrance - GRANTED"
        self.assertEqual(str(self.access_log), expected_str)


class AccessLogAPITest(APITestCase):
    """Test the AccessLog API endpoints"""

    def setUp(self):
        self.list_url = reverse('accesslog-list')
        self.access_log_data = {
            "card_id": "C1002",
            "door_name": "Back Door",
            "access_granted": False
        }
        self.access_log = AccessLog.objects.create(
            card_id="C1001",
            door_name="Main Entrance",
            access_granted=True
        )

    def test_create_access_log(self):
        """Test POST /api/logs/ - Create new access log"""
        response = self.client.post(self.list_url, self.access_log_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(AccessLog.objects.count(), 2)
        self.assertEqual(response.data['card_id'], 'C1002')

    def test_list_access_logs(self):
        """Test GET /api/logs/ - List all access logs"""
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_retrieve_access_log(self):
        """Test GET /api/logs/<id>/ - Retrieve single access log"""
        detail_url = reverse('accesslog-detail', kwargs={'pk': self.access_log.pk})
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['card_id'], 'C1001')

    def test_update_access_log(self):
        """Test PUT /api/logs/<id>/ - Update access log"""
        detail_url = reverse('accesslog-detail', kwargs={'pk': self.access_log.pk})
        updated_data = {
            "card_id": "C1003",
            "door_name": "Side Entrance",
            "access_granted": False
        }
        response = self.client.put(detail_url, updated_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.access_log.refresh_from_db()
        self.assertEqual(self.access_log.card_id, "C1003")
        self.assertEqual(self.access_log.door_name, "Side Entrance")

    def test_delete_access_log(self):
        """Test DELETE /api/logs/<id>/ - Delete access log"""
        detail_url = reverse('accesslog-detail', kwargs={'pk': self.access_log.pk})
        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(AccessLog.objects.count(), 0)

    def test_filter_by_card_id(self):
        """Test GET /api/logs/?card_id=C1001 - Filter by card_id"""
        # Create another access log with different card_id
        AccessLog.objects.create(
            card_id="C2000",
            door_name="Garage",
            access_granted=True
        )
        response = self.client.get(f"{self.list_url}?card_id=C1001")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['card_id'], 'C1001')

    def test_timestamp_readonly(self):
        """Test that timestamp field is read-only"""
        detail_url = reverse('accesslog-detail', kwargs={'pk': self.access_log.pk})
        original_timestamp = self.access_log.timestamp
        updated_data = {
            "card_id": "C1001",
            "door_name": "Main Entrance",
            "access_granted": True,
            "timestamp": "2020-01-01T00:00:00Z"
        }
        self.client.put(detail_url, updated_data, format='json')
        self.access_log.refresh_from_db()
        # Timestamp should not have changed
        self.assertEqual(self.access_log.timestamp, original_timestamp)


class SignalTest(TestCase):
    """Test Django signals for logging"""

    def setUp(self):
        # Get the base directory
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.log_file = os.path.join(self.base_dir, 'system_events.log')
        # Clean up log file before tests
        if os.path.exists(self.log_file):
            os.remove(self.log_file)

    def test_create_signal_logs(self):
        """Test that creating an AccessLog triggers logging via signal"""
        access_log = AccessLog.objects.create(
            card_id="C5000",
            door_name="Test Door",
            access_granted=True
        )
        # Check that log file was created
        self.assertTrue(os.path.exists(self.log_file))

    def test_delete_signal_logs(self):
        """Test that deleting an AccessLog triggers logging via signal"""
        access_log = AccessLog.objects.create(
            card_id="C6000",
            door_name="Test Door 2",
            access_granted=False
        )
        log_id = access_log.id
        access_log.delete()
        # Check that log file exists
        self.assertTrue(os.path.exists(self.log_file))

    def tearDown(self):
        # Clean up log file after tests
        if os.path.exists(self.log_file):
            pass  # Keep the log file for inspection
