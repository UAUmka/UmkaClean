import os, sys, re
import json


SAVE_PATH = os.path.join(os.path.expanduser("~"), "UmkaClean", "data/clean_config.json")

if not os.path.exists(SAVE_PATH):
	os.makedirs(os.path.dirname(SAVE_PATH), exist_ok = True)

def resource_path(relative_path):
	base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))
	return os.path.join(base_path, relative_path)

def load_config():
	default_data = {
		"language": "uk",
		"name_floader": None,
		"period_days_clean": 5,
		"check_interval_minutes": 15,
		"files_expansion": [],
		"autostart": False,
		"notifications": False,
		"remove_log": []
	}
	if os.path.exists(SAVE_PATH):
		if os.path.getsize(SAVE_PATH) == 0:
			print(
				"ℹ️ Файл конфігурації існує, але порожній. Створюємо нову структуру.\n"
				"ℹ️ The configuration file exists, but is empty. Creating a new structure.\n"
				)
			save_config(default_data)
			return default_data
		with open(SAVE_PATH, "r", encoding = "utf-8") as f:
			try:
				return json.load(f)
			except json.JSONDecodeError:
				print(
					"⚠️ Помилка при читанні JSON. Файл пошкоджений або має неправильний формат. Видаліть файл 'build_config.json' та перезапустіть програму.\n"
					"⚠️ Error reading JSON. The file is corrupt or has an incorrect format. Delete the file 'build_config.json' and restart the application.\n"
					)
				save_config(default_data)
				return default_data
	else:
		print(
			"📄 Файл конфігурації не знайдено. Створюємо новий.\n"
			"📄 Configuration file not found. Creating a new one.\n"
			)
		save_config(default_data)
		return default_data

def save_config(data):
	with open(SAVE_PATH, "w", encoding = "utf-8") as f:
		json.dump(data, f, indent = 4, ensure_ascii = False)

def load_styles(path):
	with open(resource_path(path), "r", encoding = "utf-8") as f:
		return f.read()

def patch_svg_urls(qss_text):
	def replace_url(match):
		relative_path = match.group(1)
		absolute_path = resource_path(relative_path)
		return f"url({absolute_path.replace('\\', '/')})"

	return re.sub(r'url\((assets/icons/[^)]+\.svg)\)', replace_url, qss_text)