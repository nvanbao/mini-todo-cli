import todo
from helpers import TodoTestCase


class TestPriority(TodoTestCase):
    def test_default_priority_is_normal(self):
        self.run_cli("add", "A")
        self.assertEqual(todo.load_tasks()[0]["priority"], "normal")

    def test_high_flag(self):
        self.run_cli("add", "Nộp", "bài", "--high")
        task = todo.load_tasks()[0]
        self.assertEqual(task["priority"], "high")
        self.assertEqual(task["title"], "Nộp bài")

    def test_low_flag_in_front(self):
        self.run_cli("add", "--low", "Dọn", "bàn")
        task = todo.load_tasks()[0]
        self.assertEqual(task["priority"], "low")
        self.assertEqual(task["title"], "Dọn bàn")

    def test_list_shows_priority_label(self):
        self.run_cli("add", "A", "--high")
        self.run_cli("add", "B", "--low")
        self.run_cli("add", "C")
        _, out = self.run_cli("list")
        self.assertIn("[ ] 1. A (ưu tiên cao)", out)
        self.assertIn("[ ] 2. B (ưu tiên thấp)", out)
        self.assertIn("[ ] 3. C\n", out)

    def test_only_flag_without_title_fails(self):
        code, out = self.run_cli("add", "--high")
        self.assertEqual(code, 1)
        self.assertIn("Thiếu nội dung task.", out)

    def test_old_tasks_without_priority_still_list(self):
        todo.save_tasks([{"id": 1, "title": "Task cũ", "done": False}])
        _, out = self.run_cli("list")
        self.assertIn("[ ] 1. Task cũ", out)

    def test_list_high_filter(self):
        self.run_cli("add", "Quan trọng", "--high")
        self.run_cli("add", "Thường")
        self.run_cli("add", "Đã xong", "--high")
        self.run_cli("done", "3")
        _, out = self.run_cli("list", "--todo", "--high")
        self.assertIn("Quan trọng", out)
        self.assertNotIn("Thường", out)
        self.assertNotIn("Đã xong", out)

    def test_priority_command_updates_existing_task(self):
        self.run_cli("add", "Học bài")
        code, out = self.run_cli("priority", "1", "high")
        self.assertEqual(code, 0)
        self.assertIn("Đã đặt ưu tiên task #1: high", out)
        self.assertEqual(todo.load_tasks()[0]["priority"], "high")

    def test_priority_command_rejects_invalid_level(self):
        self.run_cli("add", "Học bài")
        code, _ = self.run_cli("priority", "1", "urgent")
        self.assertEqual(code, 1)

    def test_list_low_priority_filter(self):
        self.run_cli("add", "A", "--high")
        self.run_cli("add", "B", "--low")
        self.run_cli("add", "C")
        code, out = self.run_cli("list", "--low")
        self.assertEqual(code, 0)
        self.assertIn("B (ưu tiên thấp)", out)
        self.assertNotIn("A", out)
        self.assertNotIn("C", out)
