import os
from datetime import datetime, timedelta
from utils.storage import load_config, save_config


def clean_folder():
	config = load_config()
	folder_path = config['name_floader']
	clean_days = config['period_days_clean']
	del_files = config['files_expansion']
	remove_log = config['remove_log']
	now = datetime.now()
	now_str = now.strftime("%Y-%m-%d %H:%M:%S")
	deleted = 0

	if not folder_path or not os.path.exists(folder_path):
		return 0

	for file in os.listdir(folder_path):
		full_path = os.path.join(folder_path, file)
		if os.path.isfile(full_path):
			ext = os.path.splitext(file)[1].lower()
			if ext in del_files:
				modified = datetime.fromtimestamp(os.path.getmtime(full_path))
				age = now - modified
				print(f"📄 {file} — {age.days} днів")
				if age.days >= clean_days:
					try:
						os.remove(full_path)
						deleted += 1
						remove_log.append({"time": now_str, "file": file})
						print(f"🗑 Видалено: {now} {file}")
					except PermissionError:
						print(f"⛔ Немає прав на видалення: {file}")
					except Exception as e:
						print(f"⚠️ Не вдалося видалити {file}: {e}")

	config['remove_log'] = remove_log
	save_config(config)
	return deleted