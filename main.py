import os
import sqlite3
import sys

from PyQt6 import uic
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QPixmap
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget

from form import Form
from utils.delete import Delete
from utils.shop.shop import ShopItem
from utils.tasks import Task


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        main_path = os.path.join("assets", "main", "main.ui")
        
        uic.loadUi(main_path, self)
        self.setWindowTitle("MeePoints")
        
        bg_path = os.path.join("assets", "meep.png")
        self.bg = QPixmap(bg_path)

        # Must be tasks or shop
        self.current_state = "tasks"
        self.delete = False
        
        self.form = Form(self.current_state)

        self.load_user()
        self.load_task_db()
        self.load_shop_db()
        self.load_items()
        self.load_connections()
        
    def paintEvent(self, event):
        painter = QPainter(self)
        
        pixmap = self.bg.scaled(self.size(),
                                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                                Qt.TransformationMode.SmoothTransformation)
        
        x = (self.width() - pixmap.width()) // 2
        y = (self.height() - pixmap.height()) // 2
        
        painter.drawPixmap(x, y, pixmap)
    
    def load_task_db(self):
        db_path = os.path.join(".", "db", "tasks.db")
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("""
                    CREATE TABLE IF NOT EXISTS tasks
                    (id INTEGER PRIMARY KEY, description TEXT, points REAL)
                    """)
        
    def load_shop_db(self):
            db_path = os.path.join(".", "db", "shop.db")
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            cur.execute("""
                        CREATE TABLE IF NOT EXISTS shop
                        (id INTEGER PRIMARY KEY, description TEXT, points REAL)
                        """)
    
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

    def load_items(self):
        my_widget = QWidget()
        v_layout = QVBoxLayout(my_widget)
        
        db_path = os.path.join("db", f"{self.current_state}.db")
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute(f"SELECT * FROM {self.current_state}")

        items = cur.fetchall()
        conn.close()
        
        for x in items:
            # If delete is active, load the delete ui
            if self.delete:
                n = self.choose_task("delete")
                n.update_items_signal.connect(self.load_items)
            else:
                n = self.choose_task(self.current_state)
                n.update_points_signal.connect(self.change_points)

            n.description.setText(x[1])
            n.points.setText(str(x[2]))
            n.id = x[0]

            v_layout.addWidget(n)

        v_layout.addStretch()
        my_widget.setStyleSheet('background-color: transparent')
        self.items_area.setWidget(my_widget)
        self.items_area.setWidgetResizable(True)
    
    def load_tasks(self):
        self.current_state = "tasks"
        self.form.state = "tasks"
        self.delete = False
        self.delete_button.setText("Delete")
        self.load_items()
        
    def load_shop(self):
        self.current_state = "shop"
        self.form.state = "shop"
        self.delete = False
        self.delete_button.setText("Delete")
        self.load_items()
    
    def change_points(self, points):
        self.points_changing_text.setText(str(points))
        
    def choose_task(self, selection):
        if selection == "tasks":
            return Task()
        if selection == "shop":
            return ShopItem()
        if selection == "delete":
            return Delete(self.current_state)
        
    def delete_items(self):
        if not self.delete:
            self.delete = True
            self.delete_button.setText("Cancel")
        else:
            self.delete = False
            self.delete_button.setText("Delete")
        self.load_items()
        
    def load_connections(self):
        self.add_button.clicked.connect(self.open_form)
        self.delete_button.clicked.connect(self.delete_items)
        self.tasks_button.clicked.connect(self.load_tasks)
        self.shop_button.clicked.connect(self.load_shop)
        self.form.save_signal.connect(self.load_items)
        
    def open_form(self):
        print(self.current_state)
        self.form.show()

app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()