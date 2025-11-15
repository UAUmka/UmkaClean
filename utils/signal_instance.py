from PySide6.QtNetwork import QLocalSocket, QLocalServer
from PySide6.QtCore import QByteArray


SOCKET_NAME = "UmkaCleanSingleton"

class SingleInstanceManager:
	def __init__(self, main_window):
		self.main_window = main_window
		self.server = None

	def check_or_start(self):
		socket = QLocalSocket()
		socket.connectToServer(SOCKET_NAME)

		if socket.waitForConnected(100):
			print("[Умка] Вже запущено — надсилаємо команду розгорнути")
			socket.write(b"show")
			socket.flush()
			socket.waitForBytesWritten(100)
			socket.disconnectFromServer()
			return False

		print("[Умка] Це перший запуск — створюємо сервер")
		self.server = QLocalServer()
		self.server.removeServer(SOCKET_NAME)

		self.server.listen(SOCKET_NAME)
		self.server.newConnection.connect(self.handle_connection)
		return True

	def handle_connection(self):
		client_connection = self.server.nextPendingConnection()
		if client_connection and client_connection.waitForReadyRead(100):
			data = client_connection.readAll()
			if data == b"show":
				print("[Умка] Отримано команду — показуємо вікно")
				self.show_window()
		client_connection.disconnectFromServer()

	def show_window(self):
		self.main_window.showNormal()
		self.main_window.raise_()
		self.main_window.activateWindow()