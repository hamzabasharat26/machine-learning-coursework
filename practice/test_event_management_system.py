import unittest
from event_management_system import EventManager, Event
from unittest.mock import patch
import io

class TestEventManagementSystem(unittest.TestCase):

    def setUp(self):
        """
        This method will run before each test.
        It initializes the EventManager instance.
        """
        self.manager = EventManager()

    def test_create_event(self):
        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.create_event("Tech Conference", "A conference about technology", "2024-05-10", "Hall A")
            output = fake_out.getvalue().strip()
            self.assertIn("Event 'Tech Conference' created successfully!", output)

    def test_register_user(self):
        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.register_user("Alice")
            output = fake_out.getvalue().strip()
            self.assertIn("User 'Alice' registered successfully!", output)

    def test_register_user_already_exists(self):
        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.register_user("Alice")
            self.manager.register_user("Alice")
            output = fake_out.getvalue().strip()
            self.assertIn("User 'Alice' already exists.", output)

    def test_register_for_event(self):
        self.manager.create_event("Python Workshop", "Learn Python", "2024-03-01", "Room 101")
        self.manager.register_user("Alice")
        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.register_for_event("Alice", 1)
            output = fake_out.getvalue().strip()
            self.assertIn("Alice has been successfully registered for Python Workshop.", output)

    def test_check_user_registration(self):
        self.manager.create_event("Python Workshop", "Learn Python", "2024-03-01", "Room 101")
        self.manager.register_user("Alice")
        self.manager.register_for_event("Alice", 1)

        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.check_user_registration("Alice", 1)
            output = fake_out.getvalue().strip()
            self.assertIn("Alice is already registered for Python Workshop.", output)

        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.check_user_registration("Bob", 1)
            output = fake_out.getvalue().strip()
            self.assertIn("Bob is not registered for Python Workshop.", output)

    def test_view_user_events(self):
        self.manager.create_event("Python Workshop", "Learn Python", "2024-03-01", "Room 101")
        self.manager.create_event("Data Science Meetup", "Learn about Data Science", "2024-04-01", "Room 102")
        self.manager.register_user("Alice")
        self.manager.register_for_event("Alice", 1)
        self.manager.register_for_event("Alice", 2)

        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.view_user_events("Alice")
            output = fake_out.getvalue().strip()
            self.assertIn("Python Workshop", output)
            self.assertIn("Data Science Meetup", output)

    def test_view_event_statistics(self):
        self.manager.create_event("Python Workshop", "Learn Python", "2024-03-01", "Room 101")
        self.manager.register_user("Alice")
        self.manager.register_for_event("Alice", 1)

        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.view_event_statistics(1)
            output = fake_out.getvalue().strip()
            self.assertIn("Event 'Python Workshop' has 1 attendees.", output)

    def test_delete_event(self):
        self.manager.create_event("Tech Conference", "A conference about tech", "2024-05-10", "Hall A")
        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.delete_event(1)
            output = fake_out.getvalue().strip()
            self.assertIn("Event 'Tech Conference' has been deleted.", output)

    def test_delete_user(self):
        self.manager.register_user("Alice")
        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.delete_user("Alice")
            output = fake_out.getvalue().strip()
            self.assertIn("User 'Alice' has been deleted from the system.", output)

    def test_remove_user_from_event(self):
        self.manager.create_event("Tech Conference", "A conference about technology", "2024-05-10", "Hall A")
        self.manager.register_user("Alice")
        self.manager.register_for_event("Alice", 1)

        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.remove_user_from_event("Alice", 1)
            output = fake_out.getvalue().strip()
            self.assertIn("Alice has been removed from the event Tech Conference.", output)

    def test_register_for_non_existing_event(self):
        self.manager.register_user("Alice")
        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.register_for_event("Alice", 999)  # Non-existing event ID
            output = fake_out.getvalue().strip()
            self.assertIn("Event with ID 999 not found.", output)

    def test_update_event_details(self):
        self.manager.create_event("Python Workshop", "Learn Python", "2024-03-01", "Room 101")
        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.edit_event(1, name="Advanced Python Workshop", description="Learn advanced Python topics.")
            output = fake_out.getvalue().strip()
            self.assertIn("Event details updated for Advanced Python Workshop.", output)

    def test_multiple_event_creation(self):
        self.manager.create_event("Python Workshop", "Learn Python", "2024-03-01", "Room 101")
        self.manager.create_event("Data Science Meetup", "Learn Data Science", "2024-04-01", "Room 102")

        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.view_events()
            output = fake_out.getvalue().strip()
            self.assertIn("Python Workshop", output)
            self.assertIn("Data Science Meetup", output)

    def test_user_register_for_multiple_events(self):
        self.manager.create_event("Python Workshop", "Learn Python", "2024-03-01", "Room 101")
        self.manager.create_event("Data Science Meetup", "Learn Data Science", "2024-04-01", "Room 102")
        self.manager.register_user("Alice")
        self.manager.register_for_event("Alice", 1)
        self.manager.register_for_event("Alice", 2)

        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            self.manager.view_user_events("Alice")
            output = fake_out.getvalue().strip()
            self.assertIn("Python Workshop", output)
            self.assertIn("Data Science Meetup", output)

if __name__ == '__main__':
    unittest.main()
