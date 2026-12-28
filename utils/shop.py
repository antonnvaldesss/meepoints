import os
import sqlite3

from PyQt6 import uic
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QWidget


class ShopItem(QWidget):
    
    update_points_signal = pyqtSignal(float)
    
    def __init__(self):
        super().__init__()
        
        shop_path = os.path.join(".", "assets", "shop_item.ui")
        
        self.id = 0
        
        uic.loadUi(shop_path, self)
        
        self.load_connections()

    def load_connections(self):
        self.buy_button.clicked.connect(self.buy)
        
    def buy(self):
        pass