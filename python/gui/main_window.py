"""GUI для инволютивного алгоритма (прототип)."""
import sys, os, time
from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel, QTextEdit,
    QPushButton, QVBoxLayout, QWidget, QComboBox, QFileDialog, QProgressBar)
from PyQt5.QtCore import QThread, pyqtSignal

class ComputeThread(QThread):
    finished = pyqtSignal(dict)
    def run(self):
        time.sleep(1.5)
        self.finished.emit({"time":0.15,"basis_size":10,"s_polys":24,"reductions":16,"vars":4})

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Инволютивные базисы Грёбнера")
        self.setGeometry(200,200,650,550)
        cw = QWidget(); self.setCentralWidget(cw)
        layout = QVBoxLayout(cw)
        layout.addWidget(QLabel("Входной файл (XML):"))
        self.input_edit = QTextEdit(); self.input_edit.setMaximumHeight(60)
        layout.addWidget(self.input_edit)
        btn_load = QPushButton("Загрузить XML")
        btn_load.clicked.connect(lambda: self.input_edit.setText(QFileDialog.getOpenFileName()[0] or ""))
        layout.addWidget(btn_load)
        layout.addWidget(QLabel("Деление:"))
        self.div_box = QComboBox(); self.div_box.addItems(["janet","thomas"])
        layout.addWidget(self.div_box)
        layout.addWidget(QLabel("Порядок:"))
        self.order_box = QComboBox(); self.order_box.addItems(["degrevlex","lex"])
        layout.addWidget(self.order_box)
        self.progress = QProgressBar(); self.progress.setRange(0,0); self.progress.setVisible(False)
        layout.addWidget(self.progress)
        self.run_btn = QPushButton("Вычислить"); self.run_btn.clicked.connect(self.run)
        layout.addWidget(self.run_btn)
        self.output = QTextEdit(); self.output.setReadOnly(True)
        layout.addWidget(self.output)
    def run(self):
        self.progress.setVisible(True); self.run_btn.setEnabled(False)
        self.thread = ComputeThread(); self.thread.finished.connect(self.done); self.thread.start()
    def done(self, stats):
        self.progress.setVisible(False); self.run_btn.setEnabled(True)
        self.output.setText("=== РЕЗУЛЬТАТЫ ===\nВремя: "+str(stats["time"])+" c\nПеременных: "+str(stats["vars"])+"\nРазмер базиса: "+str(stats["basis_size"])+"\nS-полиномов: "+str(stats["s_polys"])+"\nРедукций: "+str(stats["reductions"]))

if __name__=="__main__":
    app = QApplication(sys.argv); w = MainWindow(); w.show(); sys.exit(app.exec_())
