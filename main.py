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

        self.load_user()
        self.load_tasks()
        self.load_connections()
        
    def load_user(self):
        db_path = os.path.join("db", "user.db")
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("""
                    CREATE TABLE IF NOT EXISTS user
                    (id INTEGER, points REAL)
                    """)
        
        # Check if there's an user
        cur.execute("SELECT * FROM user")
        user = cur.fetchall()
        
        # If there's no user, create one
        if user == []:
            print("no user")
            cur.execute("""
                        INSERT INTO user
                        VALUES (1, 0)
                        """)
            conn.commit()
        # If there's an user, update the window data
        else:
            self.points_changing_text.setText(str(user[0][1]))

        conn.close()

    def load_tasks(self):
        print("cargando")
        my_widget = QWidget()
        v_layout = QVBoxLayout(my_widget)
        
        db_path = os.path.join("db", f"{self.current_state}.db")
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute(f"SELECT * FROM {self.current_state}")

        items = cur.fetchall()
        conn.close()
        
        for x in items:
            n = self.choose_task(self.current_state)
            n.description.setText(x[0])
            n.points.setText(str(x[1]))
            n.update_points_signal.connect(self.change_points)
            v_layout.addWidget(n)

        v_layout.addStretch()
        self.items_area.setWidget(my_widget)
        self.items_area.setWidgetResizable(True)
        
    def change_points(self, points):
        self.points_changing_text.setText(str(points))
        
    def choose_task(self, selection):
        if selection == "tasks":
            return Task()
        else:
            return
        
    def load_connections(self):
        self.add_button.clicked.connect(self.open_form)
        self.form.save_signal.connect(self.load_tasks)
        
    def open_form(self):
        print(self.current_state)
        self.form.show()

app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()