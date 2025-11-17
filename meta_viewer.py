# meta_viewer.py
import sys
import json
import subprocess
from pathlib import Path

from PySide6.QtCore import Qt, QThread, Signal, QObject
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
from PySide6.QtGui import QFont, QIcon

STYLESHEET = """
QWidget#MainWindow { background-color: #2E3440; }
QLabel#DropLabel {
    color: #ECEFF4;
    background-color: #3B4252;
    border: 2px dashed #4C566A;
    border-radius: 15px;
    font-size: 20px;
}
QLabel#DropLabel[hover="true"] {
    background-color: #434C5E;
    border: 2px solid #88C0D0;
}
QLabel#DropLabel[status="success"] {
    background-color: #A3BE8C;
    color: #2E3440;
    border: 2px solid #A3BE8C;
}
QLabel#DropLabel[status="error"] {
    background-color: #BF616A;
    color: #ECEFF4;
    border: 2px solid #BF616A;
}
"""

class FfprobeWorker(QObject):
    finished = Signal(str)
    error = Signal(str)

    def __init__(self, filepath: Path):
        super().__init__()
        self.filepath = filepath

    def run(self):
        try:
            output_path = self.filepath.with_suffix('.txt')
            command = [
                'ffprobe', '-v', 'quiet', '-print_format', 'json',
                '-show_format', '-show_streams', str(self.filepath)
            ]
            result = subprocess.run(
                command, capture_output=True, text=True, check=True,
                encoding='utf-8', creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
            )
            metadata = json.loads(result.stdout)
            formatted_json = json.dumps(metadata, indent=4, ensure_ascii=False)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(formatted_json)
            self.finished.emit(f"✅ Success!\nMetadata saved to {output_path.name}")
        except FileNotFoundError:
            self.error.emit("❌ Error: `ffprobe` not found.\nPlease ensure ffmpeg is installed and in your system's PATH.")
        except subprocess.CalledProcessError as e:
            self.error.emit(f"❌ Error analyzing file.\nFile might be corrupted.\n\n{e.stderr}")
        except Exception as e:
            self.error.emit(f"❌ An unexpected error occurred:\n{str(e)}")

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("MainWindow")
        self.setWindowTitle("Video Meta Viewer")
        self.setFixedSize(450, 250)
        self.setAcceptDrops(True)
        self.setWindowFlags(self.windowFlags() | Qt.WindowStaysOnTopHint)
        self.setWindowIcon(QIcon("assets/icon.ico"))
        
        self.drop_label = QLabel("Drag & Drop a video file here")
        self.drop_label.setObjectName("DropLabel")
        self.drop_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.drop_label.setFont(QFont("Segoe UI", 14))
        
        main_layout = QVBoxLayout()
        main_layout.addWidget(self.drop_label)
        self.setLayout(main_layout)
        
        self.thread = None

    def set_status(self, text, status=None):
        self.drop_label.setText(text)
        self.drop_label.setProperty("status", status)
        self.drop_label.style().unpolish(self.drop_label)
        self.drop_label.style().polish(self.drop_label)
        QApplication.processEvents()

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self.drop_label.setProperty("hover", "true")
            self.set_status("Release to analyze")
    
    def dragLeaveEvent(self, event):
        self.drop_label.setProperty("hover", "false")
        self.set_status("Drag & Drop a video file here")
        
    def dropEvent(self, event):
        self.drop_label.setProperty("hover", "false")
        urls = event.mimeData().urls()
        if not urls:
            return

        filepath = Path(urls[0].toLocalFile())
        if filepath.is_file():
            self.set_status("⌛ Analyzing...", "processing")
            self.thread = QThread()
            self.worker = FfprobeWorker(filepath)
            self.worker.moveToThread(self.thread)
            
            self.thread.started.connect(self.worker.run)
            self.worker.finished.connect(self.on_finished)
            self.worker.error.connect(self.on_finished)
            
            self.thread.finished.connect(self.thread.deleteLater)
            self.worker.finished.connect(self.worker.deleteLater)
            self.worker.error.connect(self.worker.deleteLater)
            
            self.thread.start()

    def on_finished(self, message):
        status = "success" if "Success" in message else "error"
        self.set_status(message, status)
        self.thread.quit()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLESHEET)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())