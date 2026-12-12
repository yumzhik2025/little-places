from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QFormLayout,
    QLineEdit,
    QTextEdit,
    QDoubleSpinBox,
    QComboBox,
    QPushButton,
    QHBoxLayout,
    QLabel,
    QGroupBox
)

from backend.models.place import Place
from backend.models.category import Category
from backend.database.connection import SessionLocal

from PySide6.QtGui import QIcon
from pathlib import Path


class CreatePlaceDialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Создать место")
        self.resize(400, 500)

        path = Path(__file__).resolve().parents[2]
        icon_path = path / "images" / "icon.png"
        self.setWindowIcon(QIcon(str(icon_path)))

        self.form_group_box = QGroupBox("Создать место")
        layout = QFormLayout()

        self.place_name = QLineEdit()
        self.place_name.setPlaceholderText("Введите название места")
        layout.addRow(QLabel("Название:"), self.place_name)

        self.description = QTextEdit()
        self.description.setPlaceholderText("Расскажите об этом месте...")
        layout.addRow(QLabel("Описание:"), self.description)

        self.address = QLineEdit()
        self.address.setPlaceholderText("Введите адрес")
        layout.addRow(QLabel("Адрес:"), self.address)

        self.latitude = QDoubleSpinBox()
        self.latitude.setRange(-90, 90)
        self.latitude.setDecimals(6)
        layout.addRow(QLabel("Широта:"), self.latitude)

        self.longitude = QDoubleSpinBox()
        self.longitude.setRange(-180, 180)
        self.longitude.setDecimals(6)
        layout.addRow(QLabel("Долгота:"), self.longitude)

        self.category = QComboBox()
        self.category.addItem("Выберите категорию")
        # выбирается категория из базы данных какие есть категории
        layout.addRow(QLabel("Категория:"), self.category)

        button_save_place = QPushButton("Сохранить место")
        button_save_place.clicked.connect(self.save_place)

        self.form_group_box.setLayout(layout)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.form_group_box)
        main_layout.addWidget(button_save_place)

        self.setLayout(main_layout)
        self.load_categories()


    def save_place(self):
        place_name = self.place_name.text()
        description = self.description.toPlainText()
        address = self.address.text()
        latitude = self.latitude.value()
        longitude = self.longitude.value()
        category_id = self.category.currentData()

        new_place = Place(
            place_name=place_name,
            description=description,
            address=address,
            latitude=latitude,
            longtitude=longitude,
            category_id=category_id
        )

        session = SessionLocal()

        try:
            session.add(new_place)

            session.commit()

            print("Место успешно сохранено!")

        except Exception as error:
            session.rollback()
            print(f"Ошибка сохранения: {error}")

        finally:
            session.close()

    def load_categories(self):
        session = SessionLocal()

        try:
            categories = session.query(Category).all()

            self.category.clear()
            self.category.addItem("Выберите категорию", None)

            for category in categories:
                self.category.addItem(
                    category.category_name,
                    category.category_id
                )

        except Exception as error:
            print(f"Ошибка загрузки категорий: {error}")

        finally:
            session.close()