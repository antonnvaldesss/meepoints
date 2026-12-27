import os
import sqlite3
import sys

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget

from form import Form
from utils.tasks import Task


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        main_path = os.path.join("assets", "main.ui")
        
        uic.loadUi(main_path, self)
        self.setWindowTitle("MeePoints")

        # Must be tasks or shop
        self.current_state = "tasks"
        
        self.form = Form()

        self.load_tasks()
        self.load_connections()
        
    def load_tasks(self):
        my_widget = QWidget()
        v_layout = QVBoxLayout(my_widget)
        
        db_path = os.path.join("db", f"{self.current_state}.db")
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute(f"SELECT * FROM {self.current_state}")

        items = cur.fetchall()
        
        for x in items:
            n = self.choose_task(self.current_state)
            n.description.setText(x[0])
            n.points.setText(str(x[1]))
            v_layout.addWidget(n)

        v_layout.addStretch()
        self.items_area.setWidget(my_widget)
        self.items_area.setWidgetResizable(True)
        
    def choose_task(self, selection):
        if selection == "tasks":
            return Task()
        else:
            return
        
    def load_connections(self):
        self.add_button.clicked.connect(self.open_form)
        
    def open_form(self):
        print(self.current_state)
        self.form.show()

app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()