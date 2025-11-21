from PyQt5.QtCore import Qt, QFile, QIODevice, QTextStream
from PyQt5 import QtGui
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel,
    QVBoxLayout, QListWidget, QHBoxLayout,QMessageBox,
    QFileDialog
)
from cartinka import Io
import os
class MainWindow(QWidget):
    def __init__(self, title='Похороны', w=500, h=250):
        super().__init__()
        self.setWindowTitle(title)
        self.resize(w,h)
        self.set_styles()
        self.set_ui()
        self.show()

    def set_styles(self, ui_filename='style_dark.qss', icon='i.webp'):
        stream = QFile(ui_filename)
        stream.open(QIODevice.ReadOnly)
        self.setStyleSheet(QTextStream(stream).readAll())
        self.setWindowIcon(QtGui.QIcon(icon))
    def set_ui(self):
        self.papka = QPushButton('зфзлф')
        self.papka.clicked.connect(self.show_files)

        self.spisok = QListWidget()
        self.spisok.itemClicked.connect(self.show_image)
        self.kartinka = Io('картпнка')
        self.levaya = QPushButton('левые')
        self.levaya.clicked.connect(self.kartinka.mkhl_circle)
        self.pravaya = QPushButton('правые')
        self.pravaya.clicked.connect(self.kartinka.mkhl_tretinka)
        self.zerkalo = QPushButton('зеркалы')
        self.zerkalo.clicked.connect(self.kartinka.mkhl_elcric)
        self.rezko = QPushButton('резкость')
        self.rezko.clicked.connect(self.kartinka.counter_terrorist_can_not_win)
        self.osujdau = QPushButton('черно-белое')
        self.osujdau.clicked.connect(self.kartinka.black_not_man)
        self.mrgl_mrgl = QPushButton('МРГЛЛЛЛ ГЛРРМ ГЛ!')
        self.mrgl_mrgl.clicked.connect(self.kartinka.i_m_blue_dabudi)
        self.knopka_greshnika = QPushButton('Our Father. Amen.')
        self.knopka_greshnika.clicked.connect(self.kartinka.save_pitcher)
        self.knopochki = [
            self.levaya,
            self.pravaya,
            self.zerkalo,
            self.rezko,
            self.osujdau,
            self.mrgl_mrgl,
            self.knopka_greshnika
        ]

        lambda_out = QVBoxLayout()
        lambda_out.addWidget(self.papka)
        lambda_out.addWidget(self.spisok)

        omega_not_out = QHBoxLayout()
        for zhuchka in self.knopochki :
            omega_not_out.addWidget(zhuchka)
            zhuchka.setEnabled(False)



        delta_blade_runer = QVBoxLayout()
        delta_blade_runer.addWidget(self.kartinka,95)
        delta_blade_runer.addLayout(omega_not_out)

        overstuff = QHBoxLayout()
        overstuff.addLayout(lambda_out,20)
        overstuff.addLayout(delta_blade_runer,80)

        self.setLayout(overstuff)

    def message(self,title,txt):
        fortification = QMessageBox()
        fortification.setText(txt)
        fortification.setWindowTitle(title)
        fortification.exec_()

    def show_files(self):
        work_dir = QFileDialog.getExistingDirectory()
        self.kartinka.set_workdir(work_dir)
        sps_fil = self.kartinka.filtr()
        self.spisok.clear()
        self.spisok.addItems(sps_fil)

    def show_image(self):
        if self.spisok.selectedItems():
            filenme = self.spisok.selectedItems()[0].text()
            path_of_exile = os.path.join(self.kartinka.work_dir, filenme)
            self.kartinka.load_mgu(filenme)
            for zhuchka in self.knopochki :
                zhuchka.setEnabled(True)
            self.kartinka.snow_flare(path_of_exile)


if __name__ == '__main__':
    app = QApplication([])
    main_window = MainWindow()
    app.exec_()