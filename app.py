import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton

class MainWindow(QMainWindow):

	def __init__(self):
		super().__init__()

		self.setWindowTitle("My Basic App")

		self.button = QPushButton("Press Me!")
		self.button.clicked.connect(self.the_button_was_clicked)

		# set the central widget of the window
		self.setCentralWidget(self.button)

	def the_button_was_clicked(self):
		self.button.setText("You pressed the button!")
		self.button.setEnabled(False)

		self.setWindowTitle("Great! We stopped all here.")

app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()
