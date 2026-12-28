import os

from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow


class ShopPopUp(QMainWindow):
    
    def __init__(self):
        super().__init__()
        
        popup_path = os.path.join(".", ".", "assets", "shop", "shop_popup.ui")
        
        uic.loadUi(popup_path, self)
        self.setWindowTitle("Not enough points")
        
        self.load_connections()
        
    def load_connections(self):
        self.ok_button.clicked.connect(self.hide_popup)
        
    def hide_popup(self):
        self.hide()