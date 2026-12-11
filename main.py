"""
    AI (Claude) was used to generate the stylesheet for this project
"""

from app_logic import Logic
from PyQt6.QtWidgets import *
import accounts


def main():
    accounts.read_accounts()
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()
    accounts.write_accounts()

if __name__ == "__main__":
    main()