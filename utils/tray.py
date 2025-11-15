from PySide6.QtWidgets import QApplication, QSystemTrayIcon, QMenu
from PySide6.QtGui import QIcon
from ui.options_dialog import OptionsDialog
from utils.storage import resource_path
from utils.cleaner import clean_folder
from utils.translations import t


class TrayIcon(QSystemTrayIcon):
	def __init__(self, parent = None):
		super().__init__(QIcon(resource_path("assets/icons/icon.png")), parent)
		
		self.show_menu()
		self.activated.connect(self.on_click)
		self.show()

	def show_menu(self):
		self.setToolTip(t("monitor_cleanliness"))

		menu = QMenu()
		menu.addAction(t("show_windows"), self.show_main)
		menu.addAction(t("clear_now"), self.clean_now)
		menu.addAction(t("setting"), self.settings_action)
		menu.addAction(t("out"), QApplication.quit)

		self.setContextMenu(menu)

	def on_click(self, reason):
		if reason == QSystemTrayIcon.Trigger:
			self.show_main()

	def show_main(self):
		if self.parent():
			self.parent().showNormal()
			self.parent().activateWindow()
			self.parent().show()

	def clean_now(self):
		clean_folder()

	def settings_action(self):
		options = OptionsDialog(self.parent())
		options.exec()