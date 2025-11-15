from utils.storage import load_config, save_config
LANG = load_config().get('language', 'uk')


TEXTS = {
	"uk": {
		"title": "UmkaBuild — душевний білдер Python → EXE",
		"setting": "Налаштування",
		"select_folder": "Оберіть теку для очищення",
		"selected_folder": "Обрана тека:",
		"folder_not_selcted": "Тека для очищення не обрана!",
		"mess_it_was_deleted": "🧹 Було видалено",
		"mess_it_was_deleted_end": "файл(ів)",
		"umka_works": "UmkaClean працює",
		"program_minimized_tray": "Програма згорнута у трей",
		"cleaning_period": "Період очистки (днів)",
		"check_interval": "Інтервал перевірки (хвилин)",
		"list_file_extensions": "Список розширень файлу. Наприклад: .png, .log, .dmp, .zip, і т.д.",
		"add": "Додати",
		"remove": "Видалити",
		"system_settings": "Системні налаштування",
		"autostart_windows": "Автозапуск при старті Windows",
		"enable_notifications": "Увімкнути сповіщення",
		"save": "Зберегти",
		"cancel": "Скасувати",
		"error": "Помилка",
		"error_extension_exists": "Це розширення вже існує.",
		"confirmation": "Підтвердження",
		"you_delete": "Ви впевнені, що хочете видалити",
		"show_log": "Показати лог",
		"clear_log": "Лог видалених файлів",
		"log_is_empty": "Лог порожній",
		"clear_log_btn": "Очистити лог",
		"monitor_cleanliness": "UmkaClean — слідкує за чистотою",
		"show_windows": "Показати вікно",
		"clear_now": "Очистити зараз",
		"out": "Вийти"
	},
	"en": {
		"title": "UmkaBuild — soul builder Python → EXE",
		"setting": "Settings",
		"select_folder": "Select a folder to clean",
		"selected_folder": "Selected folder:",
		"folder_not_selcted": "The folder to clean is not selected!",
		"mess_it_was_deleted": "🧹 It was deleted",
		"mess_it_was_deleted_end": "file(s)",
		"umka_works": "UmkaClean works",
		"program_minimized_tray": "The program is minimized to the tray.",
		"cleaning_period": "Cleaning period (days)",
		"check_interval": "Check interval (minutes)",
		"list_file_extensions": "List of file extensions. For example: .png, .log, .dmp, .zip, etc.",
		"add": "Add",
		"remove": "Remove",
		"system_settings": "System settings",
		"autostart_windows": "Autostart when Windows starts",
		"enable_notifications": "Enable notifications",
		"save": "Save",
		"cancel": "Cancel",
		"error": "Error",
		"error_extension_exists": "This extension already exists.",
		"confirmation": "Confirmation",
		"you_delete": "Are you sure you want to delete",
		"show_log": "Show log",
		"clear_log": "Deleted files log",
		"log_is_empty": "The log is empty",
		"clear_log_btn": "Clear log",
		"monitor_cleanliness": "UmkaClean — monitors cleanliness",
		"show_windows": "Show window",
		"clear_now": "Clear now",
		"out": "Go out"
	}
}

def t(key):
	return TEXTS[LANG].get(key, key)

def set_language(lang_code):
	global LANG
	if lang_code in TEXTS:
		LANG = lang_code
		data = load_config()
		data['language'] = lang_code
		save_config(data)