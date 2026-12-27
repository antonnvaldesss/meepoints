import os

from PyQt6 import uic
from PyQt6.QtWidgets import QWidget


class Task(QWidget):
    def __init__(self):
        super().__init__()
        
        task_path = os.path.join(".", "assets", "task.ui")
        
        uic.loadUi(task_path, self)
