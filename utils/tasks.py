import os
import sqlite3

from PyQt6 import uic
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QWidget


class Task(QWidget):
    
    update_points_signal = pyqtSignal(float)
    
    def __init__(self):
        super().__init__()
        
        task_path = os.path.join(".", "assets", "tasks", "task.ui")
        
        self.id = 0
        
        uic.loadUi(task_path, self)
        
        self.load_connections()

    def load_connections(self):
        self.plus_button.clicked.connect(lambda: self.change_points("add"))
        self.sub_button.clicked.connect(lambda: self.change_points("sub"))
        
    def change_points(self, operation):
        db_path = os.path.join(".", "db", "user.db")
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        cur.execute("SELECT * FROM user")
        user = cur.fetchall()
        
        if operation == "add":
            change_points = user[0][1] + float(self.points.text())
        else:
            change_points = user[0][1] - float(self.points.text())

        change_points = max(change_points, 0)

        cur.execute(f"""
                    UPDATE user
                    SET points = {change_points}
                    """)
        conn.commit()
        conn.close()
        
        self.update_points_signal.emit(change_points)
        