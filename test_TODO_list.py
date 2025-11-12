import unittest
import os
from TODO_list import Task, todo_list


class TestTask(unittest.TestCase):
    def test_task_creation(self):
        task = Task("Buy groceries", "Milk, Eggs, Bread", "High")
        self.assertEqual(task.name, "Buy groceries")
        self.assertEqual(task.description, "Milk, Eggs, Bread")
        self.assertEqual(task.priority, "High")


class TestTodoList(unittest.TestCase):
    def setUp(self):
        self.todo_list = todo_list()
        self.task1 = Task("Buy groceries", "Milk, Eggs, Bread", "High")
        self.task2 = Task("Study Python", "Complete chapters 1-5", "Medium")
    
    def tearDown(self):
        if os.path.exists('tasks.csv'):
            os.remove('tasks.csv')
        if os.path.exists('task.csv'):
            os.remove('task.csv')
    
    def test_add_task(self):
        self.todo_list.add_task(self.task1)
        self.assertEqual(len(self.todo_list.get_tasks()), 1)
        self.assertIn(self.task1, self.todo_list.get_tasks())
    
    def test_add_multiple_tasks(self):
        self.todo_list.add_task(self.task1)
        self.todo_list.add_task(self.task2)
        self.assertEqual(len(self.todo_list.get_tasks()), 2)
    
    def test_remove_task(self):
        self.todo_list.add_task(self.task1)
        self.todo_list.add_task(self.task2)
        self.todo_list.remove_task(self.task1)
        self.assertEqual(len(self.todo_list.get_tasks()), 1)
        self.assertNotIn(self.task1, self.todo_list.get_tasks())
    
    def test_get_tasks(self):
        self.todo_list.add_task(self.task1)
        self.todo_list.add_task(self.task2)
        tasks = self.todo_list.get_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0], self.task1)
        self.assertEqual(tasks[1], self.task2)


if __name__ == '__main__':
    unittest.main()