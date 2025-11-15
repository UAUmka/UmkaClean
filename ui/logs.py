from PySide6.QtWidgets import QDialog, QVBoxLayout, QPushButton, QTextEdit, QSizePolicy, QMenu
from PySide6.QtGui import QIcon, QCursor 
from utils.storage import resource_path, load_config, save_config
from utils.translations import t


class Logs(QDialog):
	def __init__(self, parent = None):
		super().__init__(parent)
		self.setWindowTitle(t("clear_log"))
		self.setFixedSize(400, 500)
		self.setWindowIcon(QIcon(resource_path("assets/icons/icon.png")))

		text_area = CustomTextEdit()
		text_area.setReadOnly(True)
		self.config = load_config()
		logs = self.config.get('remove_log')
		if logs and isinstance(logs[0], dict):
			text_area.setText("\n".join(f"{log['time']} - {log['file']}" for log in logs))
		else:
			text_area.setText(t("log_is_empty"))

		clear_btn = QPushButton(t("clear_log_btn"))
		clear_btn.setObjectName("deleteButton")
		clear_btn.clicked.connect(lambda: self.clear_logs(text_area))

		layout = QVBoxLayout(self)
		layout.addWidget(text_area)
		layout.addWidget(clear_btn)
		self.setLayout(layout)

	def clear_logs(self, text_area):
		self.config['remove_log'] = []
		save_config(self.config)
		text_area.setText(t("log_is_empty"))

class CustomTextEdit(QTextEdit):
	def __init__(self, parent = None):
		super().__init__(parent)
		self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

	def contextMenuEvent(self, event):
		menu = QMenu()
		menu.addAction(t("copy"), self.copy)
		menu.exec(QCursor.pos())