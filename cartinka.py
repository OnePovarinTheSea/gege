from PyQt5.QtWidgets import QLabel
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
from PIL import Image, ImageEnhance, ImageFilter
from datetime import datetime
import os

class Io(QLabel):
    def __init__(self,*args):
        super().__init__(*args)
        self.file_name = None
        self.mgimo = None
        self.work_dir = None
        self.path_of_exile = None
        self.files = []
        self.save_work_dir = 'да/'
        self.extentions = ['jpg', 'jpeg', 'png', 'gif', 'bmp', 'svg', 'webp']

    def set_workdir(self,work_dir):
        self.work_dir = work_dir
        self.files = os.listdir(self.work_dir)

    def filtr(self):
        filtr_fil = []
        for file in self.files:
            if file.split('.')[-1] in self.extentions:
                filtr_fil.append(file)
        return filtr_fil

    def snow_flare(self, path_of_exile=None):
        self.hide()
        if path_of_exile is None:
            path_of_exile = self.path_of_exile
        pixelated_map = QPixmap(path_of_exile)
        width, height = self.width(), self.height()
        pixelated_map = pixelated_map.scaled(width, height, Qt.KeepAspectRatio)
        self.setPixmap(pixelated_map)
        self.show()

    def load_mgu(self, file_nme):
        self.file_name = file_nme
        self.path_of_exile = os.path.join(self.work_dir,self.file_name)
        try:
            self.mgimo  =  Image.open(self.path_of_exile)
        except:
            self.setText('картпинка упала, не поднимай.')

    def save_pitcher(self):
        self.path_of_exile = os.path.join(self.work_dir,self.save_work_dir)
        if not (os.path.exists(self.path_of_exile) or os.path.isdir(self.path_of_exile)):
            os.mkdir(self.path_of_exile)
        now = datetime.now()
        formatted_date = now.strftime("%d%m%Y_%H%M")
        file_nam, ext = self.file_name.split('.')
        new_file_nam = file_nam + '_' + formatted_date + '.' + ext
        path_of_exile_kingfaridun = os.path.join(self.path_of_exile, new_file_nam)
        self.mgimo.save(path_of_exile_kingfaridun)

    def black_not_man(self):
        self.mgimo = self.mgimo.convert('L')
        self.snow_flare()

    def i_m_blue_dabudi(self):
        self.mgimo = self.mgimo.filter(ImageFilter.BoxBlur(5))

    def counter_terrorist_can_not_win(self):
        self.mgimo = ImageEnhance.Contrast(self.mgimo)
        self.mgimo = self.mgimo.enhance(5)

    def mkhl_circle(self):
        self.mgimo = self.mgimo.transpose(Image.ROTATE_90)

    def mkhl_tretinka(self):
        self.mgimo = self.mgimo.transpose(Image.ROTATE_270)

    def mkhl_elcric(self):
        self.mgimo = self.mgimo.transpose(Image.FLIP_LEFT_RIGHT)
