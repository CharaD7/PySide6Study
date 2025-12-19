from PySide6.QtWidgets import QApplication, QWidget

# Only needed for access to commandline arguments
import sys

app = QApplication(sys.argv)

widget = QWidget()
widget.show()

app.exec()
