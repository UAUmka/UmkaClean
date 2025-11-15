import os, sys, winreg


def enable_autostart(app_name = "UmkaClean", exe_path = None):
	if exe_path is None:
		exe_path = os.path.abspath(sys.argv[0])

	try:
		key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
		winreg.SetValueEx(key, app_name, 0, winreg.REG_SZ, exe_path)
		winreg.CloseKey(key)
		print(f"[Автозапуск] Додано: {exe_path}")
	except Exception as e:
		print(f"[Автозапуск] Помилка: {e}")

def disable_autostart(app_name = "UmkaClean"):
	try:
		key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
		winreg.DeleteValue(key, app_name)
		winreg.CloseKey(key)
		print(f"[Автозапуск] Видалено: {app_name}")
	except FileNotFoundError:
		print(f"[Автозапуск] Ключ не знайдено: {app_name}")
	except Exception as e:
		print(f"[Автозапуск] Помилка при видаленні: {e}")

def is_autostart_enabled(app_name = "UmkaClean"):
	try:
		key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_READ)
		value, _ = winreg.QueryValueEx(key, app_name)
		winreg.CloseKey(key)
		return True
	except FileNotFoundError:
		return False
	except Exception as e:
		print(f"[Автозапуск] Помилка при перевірці: {e}")
		return False

def apply_autostart_setting(enabled: bool, app_name = "UmkaClean"):
	if enabled:
		enable_autostart(app_name)
	else:
		disable_autostart(app_name)