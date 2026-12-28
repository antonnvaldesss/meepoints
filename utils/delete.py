import os
import sqlite3

from PyQt6 import uic
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QWidget


class Delete(QWidget):
    
    update_items_signal = pyqtSignal()
    
    def __init__(self, state) -> None:
        super().__init__()
        delete_path = os.path.join(".", "assets", "delete.ui")
        uic.loadUi(delete_path, self)
        
        self.state = state
        
        self.id = 0
        
        self.load_connections()
        
    def load_connections(self):
        self.delete_button.clicked.connect(self.delete_item)
        
    def delete_item(self):
        print(self.state)
        db_path = os.path.join(".", "db", f"{self.state}.db")
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        cur.execute(f"""
                    DELETE FROM {self.state}
                    WHERE id = {self.id}
                    """)
        
        conn.commit()
        conn.close()
        
        self.update_items_signal.emit()
        