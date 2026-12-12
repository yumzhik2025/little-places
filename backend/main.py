from frontend.dialogs.create_place import CreatePlaceDialog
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


        # Горизонтальные кнопки
        layout = QHBoxLayout()

        button_create = QPushButton("Создать место")
        button_add = QPushButton("Посмотреть все места")
        button_update = QPushButton("Изменить место")
        button_delete = QPushButton("Удалить место")

        layout.addWidget(button_create)
        layout.addWidget(button_add)
        layout.addWidget(button_update)
        layout.addWidget(button_delete)

        self.setLayout(layout)

        button_create.clicked.connect(self.create_place)
        button_add.clicked.connect(self.read_place)
        button_update.clicked.connect(self.update_place)
        button_delete.clicked.connect(self.delete_place)

    def create_place(self):
        dialog = CreatePlaceDialog()
        dialog.exec()

    def read_place(self):
        print("Просмотреть места")

    def update_place(self):
        print("Изменить место")

    def delete_place(self):
        print("Удалить место")


def main():
    app = QApplication(sys.argv)

    path = Path(__file__).resolve().parent.parent
    style_path = path / "frontend" / "styles" / "styles.qss"

    with open(style_path, "r", encoding="utf-8") as file:
        app.setStyleSheet(file.read())

    window = Window()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()