from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QPushButton
from PySide6.QtGui import QIcon
from pathlib import Path
import os
import sys


class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.resize(250, 150)

        self.setWindowTitle('Little Places')

        path = Path(__file__).resolve().parent
        self.setWindowIcon(QIcon(os.path.join(path, '../images/icon.png')))

        self.setStyleSheet("""
            QWidget {
                background-color: #FBCDDA;
            }

            QPushButton {
                background-color: #D2386C;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px;
            }

            QPushButton:hover {
                background-color: #D2386C;
            }
        """)

        # Горизонтальные кнопки
        layout = QHBoxLayout()

        button_create = QPushButton("Создать место")
        button_add = QPushButton("Добавить место")
        button_update = QPushButton("Изменить место")
        button_delete = QPushButton("Удалить место")

        layout.addWidget(button_create)
        layout.addWidget(button_add)
        layout.addWidget(button_update)
        layout.addWidget(button_delete)

        self.setLayout(layout)



def main():
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()