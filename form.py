import os
import sqlite3

from PyQt6 import uic
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QMainWindow


class Form(QMainWindow):
    
    save_signal = pyqtSignal()
    
    def __init__(self, state):
        super().__init__()
        
        form_path = os.path.join("assets", "main", "form.ui")
        
        uic.loadUi(form_path, self)
        self.setWindowTitle("Enter data")
        
        self.state = state
        
        self.set_limits()
        self.load_connections()
    
    def set_limits(self):
        self.description_edit.setMaxLength(50)
        self.points_edit.setMaxLength(50)

    def load_connections(self):
        self.save_button.clicked.connect(self.save_data)
        self.cancel_button.clicked.connect(self.close_form)
        
    def save_data(self):
        description = self.check_description(self.description_edit.text())
        number = self.check_number(self.points_edit.text())
        
        if not number:
            return

        if description and number or (description and (number / 1.0 == 0.0)):
            self.save_task_to_db(description, number)
            self.save_signal.emit()
            self.close_form()
        
    def save_task_to_db(self, desc, points):
        db_path = os.path.join("db", f"{self.state}.db")
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()

        cur.execute(f"""
                    INSERT INTO {self.state}
                    VALUES (NULL, ?, ?)
                    """, (desc, points))

        conn.commit()
        conn.close()
    
    def check_description(self, text):
        if text.strip() == "":
            self.warning_text.setText("Description can't be empty")
            return False
        else:
            self.warning_text.setText("")
            return text.strip()
            
    def check_number(self, number):
        if number == "":
            self.warning_text.setText("Points can't be empty")
            return False

        try:
            num_to_float = float(number)
            return num_to_float
        except ValueError:
            self.warning_text.setText("Point isn't a number or format is incorrect (correct example: 1.5)")
            return False
    
    def close_form(self):
        self.description_edit.clear()
        self.points_edit.clear()
        self.close()