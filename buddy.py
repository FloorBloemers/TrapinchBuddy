import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QColor
from PySide6.QtWidgets import QApplication, QWidget


class TrapinchBuddy(QWidget):
    def __init__(self):
        super().__init__()

        # Window configuration
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        # Transparent background
        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        # Cover the primary monitor
        screen = QApplication.primaryScreen()
        self.setGeometry(screen.geometry())

    def paintEvent(self, event):
        painter = QPainter(self)

        # Draw a placeholder block
        painter.setBrush(QColor(255, 100, 50))
        painter.setPen(Qt.PenStyle.NoPen)

        block_size = 150

        x = (self.width() - block_size) // 2
        y = (self.height() - block_size) // 2

        painter.drawRect(x, y, block_size, block_size)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    buddy = TrapinchBuddy()
    buddy.show()

    sys.exit(app.exec())
