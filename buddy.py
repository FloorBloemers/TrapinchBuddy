
import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QPixmap
from PySide6.QtWidgets import QApplication, QWidget


class TrapinchBuddy(QWidget):
    def __init__(self):
        super().__init__()

        # Buddy visibility
        self.block_visible = False
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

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

        # Load Trapinch sprite
        sprite_path = Path(__file__).parent / "trapinch.png"
        self.trapinch = QPixmap(str(sprite_path))

        if self.trapinch.isNull():
            print(f"Could not load Trapinch sprite: {sprite_path}")

    def paintEvent(self, event):
        if not self.block_visible or self.trapinch.isNull():
            return

        painter = QPainter(self)

        # Scale Trapinch while maintaining aspect ratio
        sprite = self.trapinch.scaled(
            180,
            180,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.FastTransformation
        )

        # Center Trapinch on screen
        x = (self.width() - sprite.width()) // 2
        y = (self.height() - sprite.height()) // 2

        painter.drawPixmap(x, y, sprite)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_1:
            self.block_visible = not self.block_visible
            self.update()

        elif event.key() == Qt.Key.Key_Escape:
            QApplication.quit()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    buddy = TrapinchBuddy()
    buddy.show()
    buddy.activateWindow()
    buddy.setFocus()
    
    # quit
    app.setQuitOnLastWindowClosed(True)

    sys.exit(app.exec())
