import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QTextEdit, QFileDialog, QDialog, QSystemTrayIcon, QSizePolicy
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QIcon
from ui.options_dialog import OptionsDialog
from ui.logs import Logs
from utils.storage import resource_path, load_config, save_config, load_styles, patch_svg_urls
from utils.cleaner import clean_folder
from utils.tray import TrayIcon
from utils.signal_instance import SingleInstanceManager
from utils.translations import set_language, t


class UmkaClean(QWidget):
	def __init__(self):
		super().__init__()
		self.setWindowTitle("UmkaClean")
		self.setFixedSize(500, 150)
		self.setWindowIcon(QIcon(resource_path("assets/icons/icon.png")))

		self.config = load_config()
		self.tray = TrayIcon(self)

		self.main()
		clean_folder()
		self.setup_clean_timer()

	def main(self):
		self.open_logs_btn = QPushButton(t("show_log"))
		self.open_logs_btn.setFixedWidth(85)
		self.open_logs_btn.clicked.connect(self.show_logs)

		self.open_options_btn = QPushButton(t("setting"), self)
		self.open_options_btn.clicked.connect(self.open_dialog)

		self.lang_btn = QPushButton("UK/EN")
		self.lang_btn.setFixedWidth(80)
		self.lang_btn.clicked.connect(self.toggle_language)

		self.select_folder_btn = QPushButton(t("select_folder"))
		self.select_folder_btn.setObjectName("optionButton")
		self.select_folder_btn.setFixedWidth(190)
		self.select_folder_btn.clicked.connect(self.select_folder)

		self.folder_pach_labal = QLabel()
		self.folder_pach_labal.setAlignment(Qt.AlignCenter)
		self.folder_pach_labal.setStyleSheet("color: gray; font-size: 12px")

		self.saved_pach()

		layout = QVBoxLayout()

		layout_button = QHBoxLayout()
		layout_button.addWidget(self.open_logs_btn)
		layout_button.addWidget(self.open_options_btn)
		layout_button.addWidget(self.lang_btn)

		layout.addLayout(layout_button)
		layout.addWidget(self.folder_pach_labal)
		layout.addWidget(self.select_folder_btn, alignment = Qt.AlignCenter)

		self.setLayout(layout)

	def open_dialog(self):
		options = OptionsDialog(self.parent())
		options.exec()
		self.refresh_timer()

	def show_logs(self):
		dialog = Logs(self.parent())
		dialog.exec()

	def select_folder(self):
		folder = QFileDialog.getExistingDirectory(self, t("select_folder"))
		if folder:
			self.config['name_floader'] = folder
			save_config(self.config)
			self.folder_pach_labal.setText(f"{t("selected_folder")} {folder}")
			self.folder_pach_labal.setObjectName("dropLabel")

	def saved_pach(self):
		saved_pach = self.config.get('name_floader')
		if saved_pach:
			self.folder_pach_labal.setText(f"{t("selected_folder")} {saved_pach}")
			self.folder_pach_labal.setObjectName("dropLabel")
		else:
			self.folder_pach_labal.setText(t("folder_not_selcted"))
			self.folder_pach_labal.setObjectName("dropLabel")

	def setup_clean_timer(self, interval_minutes = None):
		if interval_minutes is None:
			interval_minutes = self.config.get("check_interval_minutes", 15)
		self.clean_timer = QTimer()
		self.clean_timer.timeout.connect(self.run_cleaner)
		self.clean_timer.start(interval_minutes * 60 * 1000)

	def run_cleaner(self):
		deleted_count = clean_folder()
		if deleted_count > 0 and self.config.get('notifications', False):
			self.messages("UmkaClean", f"{t("mess_it_was_deleted")} {deleted_count} {t("mess_it_was_deleted_end")}")
			print(f"🧹 Було видалено {deleted_count} файл(ів)")

	def refresh_timer(self):
		self.clean_timer.stop()
		self.config = load_config()
		self.setup_clean_timer(self.config.get("check_interval_minutes", 15))

	def messages(self, title, mess):
		self.tray.showMessage(title, mess, QSystemTrayIcon.Information, 3000)

	def toggle_language(self):
		from utils.translations import LANG
		naw_lang = "en" if LANG == "uk" else "uk"
		set_language(naw_lang)
		self.open_options_btn.setText(t("setting"))
		self.select_folder_btn.setText(t("select_folder"))
		self.saved_pach()
		self.tray.show_menu()

	def closeEvent(self, event):
		if self.config.get('autostart', False):
			event.ignore()
			self.hide()
			self.messages(t("umka_works"), t("program_minimized_tray"))
		else:
			event.accept()


def run():
	app = QApplication(sys.argv)
	qss = load_styles("assets/styles/style.qss")
	style = patch_svg_urls(qss)
	app.setStyleSheet(style)

	window = UmkaClean()

	manager = SingleInstanceManager(window)
	if not manager.check_or_start():
		sys.exit(0)
	
	if window.config.get('autostart', False):
		window.messages(t("umka_works"), t("program_minimized_tray"))
	else:
		window.show()

	sys.exit(app.exec())

if __name__ == '__main__':
	run()