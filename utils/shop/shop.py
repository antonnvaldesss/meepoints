import os
import sqlite3

from PyQt6 import uic
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QWidget

from .shop_popup import ShopPopUp


class ShopItem(QWidget):
    
    update_points_signal = pyqtSignal(float)
    
    def __init__(self):
        super().__init__()
        
        shop_path = os.path.join(".", ".", "assets", "shop", "shop_item.ui")
        
        self.popup = ShopPopUp()
        
        self.id = 0
        
        uic.loadUi(shop_path, self)
        
        self.load_connections()

    def load_connections(self):
        self.buy_button.clicked.connect(self.buy)
        
    def buy(self):
        user_db = os.path.join(".", "db", "user.db")
        conn = sqlite3.connect(user_db)
        cur = conn.cursor()
        cur.execute("SELECT * FROM user")
        user = cur.fetchall()

        points = user[0][1] - float(self.points.text())
        
        if points < 0:
            self.popup.show()
        else:
            cur.execute(f"""
                        UPDATE user
                        SET points = {points}
                        """)
            conn.commit()
            self.update_points_signal.emit(points)

        conn.close()
    
        