from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QSpinBox, QComboBox, QLineEdit, QListView, QPushButton, QMessageBox, QCheckBox
from PySide6.QtCore import QStringListModel
from PySide6.QtGui import QIcon
from utils.storage import resource_path, load_config, save_config
from utils.autostart import apply_autostart_setting
from utils.translations import t


class OptionsDialog(QDialog):
	def __init__(self, parent = None):
		super().__init__(parent)
		self.setWindowTitle(t("setting"))
		self.setFixedSize(500, 400)
		self.setWindowIcon(QIcon(resource_path("assets/icons/icon.png")))

		self.config = load_config()
		self.model = QStringListModel()
		self.model.setStringList(self.config.get('files_expansion', []))

		clean_label = QLabel(t("cleaning_period"))
		self.clean_spin = QComboBox()
		self.clean_spin.addItems(['5', '15', '20', '25', '30', '35', '40', '45', '50', '55', '60'])
		self.clean_spin.setCurrentText(str(self.config.get('period_days_clean', 5)))

		interval_label = QLabel(t("check_interval"))
		self.interval_spin = QComboBox()
		self.interval_spin.addItems(['15', '30', '60', '120'])
		self.interval_spin.setCurrentText(str(self.config.get('check_interval_minutes', 15)))

		list_label = QLabel(t("list_file_extensions"))
		self.add_name_expansion = QLineEdit()
		add_list = QPushButton(t("add"))
		del_list = QPushButton(t("remove"))
		del_list.setObjectName("deleteButton")
		add_list.clicked.connect(self.save_option)
		del_list.clicked.connect(self.delete_option)

		system_setting = QLabel(t("system_settings"))
		self.autostart_checkbox = QCheckBox(t("autostart_windows"))
		self.autostart_checkbox.setChecked(self.config.get('autostart', False))

		self.notify_checkbox = QCheckBox(t("enable_notifications"))
		self.notify_checkbox.setChecked(self.config.get('notifications', False))

		self.list_view = QListView()
		self.list_view.setModel(self.model)

		layout = QVBoxLayout()
		clean_layout = QHBoxLayout()
		interval_layout = QHBoxLayout()
		clean_layout.addWidget(clean_label)
		interval_layout.addWidget(interval_label)
		clean_layout.addWidget(self.clean_spin)
		interval_layout.addWidget(self.interval_spin)
		layout.addLayout(clean_layout)
		layout.addLayout(interval_layout)

		layout.addWidget(list_label)
		list_layout = QHBoxLayout()
		list_layout.addWidget(self.add_name_expansion)
		list_layout.addWidget(add_list)
		list_layout.addWidget(del_list)
		layout.addLayout(list_layout)
		layout.addWidget(self.list_view)

		checkebox_layout = QVBoxLayout()
		checkebox_layout.addWidget(system_setting)
		checkebox_layout.addWidget(self.autostart_checkbox)
		checkebox_layout.addWidget(self.notify_checkbox)
		layout.addLayout(checkebox_layout)

		button_layout = QHBoxLayout()
		save_button = QPushButton(t("save"))
		cancel_button = QPushButton(t("cancel"))
		save_button.clicked.connect(self.save_setting)
		cancel_button.clicked.connect(self.cancel)
		button_layout.addWidget(save_button)
		button_layout.addWidget(cancel_button)
		layout.addLayout(button_layout)

		self.setLayout(layout)

	def save_option(self):
		option_name = self.add_name_expansion.text()
		if option_name and option_name not in self.config['files_expansion']:
			self.config['files_expansion'].append(option_name)
			save_config(self.config)
			self.add_name_expansion.clear()
			self.update_options_view()
		elif option_name in self.config['files_expansion']:
			QMessageBox.warning(self, t("error"), t("error_extension_exists"))
			self.add_name_expansion.clear()

	def delete_option(self):
		selected_indexes = self.list_view.selectedIndexes()
		if selected_indexes:
			selected_index = selected_indexes[0].row()
			option_to_delete = self.model.data(selected_indexes[0])

			reply = QMessageBox.question(self, t("confirmation"), f'"{t("you_delete")}" "{option_to_delete}"?', QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
			if reply == QMessageBox.Yes:
				del self.config['files_expansion'][selected_index]
				save_config(self.config)
				self.update_options_view()
				self.list_view.clearSelection()

	def update_options_view(self):
		self.model.setStringList(self.config.get('files_expansion', []))

	def save_setting(self):
		self.config['period_days_clean'] = int(self.clean_spin.currentText())
		self.config['check_interval_minutes'] = int(self.interval_spin.currentText())
		self.config['autostart'] = self.autostart_checkbox.isChecked()
		self.config['notifications'] = self.notify_checkbox.isChecked()
		apply_autostart_setting(self.config['autostart'])
		save_config(self.config)
		self.accept()

	def cancel(self):
		parent = self.parent()
		if parent and hasattr(parent, 'config') and parent.config.get('autostart', False):
			self.hide()
		else:
			self.reject()

	def closeEvent(self, event):
		parent = self.parent()
		if parent and hasattr(parent, 'config') and parent.config.get('autostart', False):
			event.ignore()
			self.hide()
		else:
			event.accept()