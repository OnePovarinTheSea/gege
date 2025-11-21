from PIL import Image, ImageFilter, ImageEnhance

class Population:
    def __init__(self,name):
        self.name = name
        self.image = None
        self.edit_group = []

    def opener(self):
        try:
            self.image = Image.open(self.name)
        except:
            print('Упс!')

    def black_not_man(self):
        image_bw = self.image.convert('L')
        self.savior(image_bw)

    def savior(self,img):
        self.edit_group.append(img)
        img.show()
        name, ext = self.name.split('.')

        img.save(name+str(self.edit_group.index(img)) + '.' + ext)

    def i_m_blue_dabudi(self):
        image_blue = self.image.filter(ImageFilter.BoxBlur(5))
        self.savior(image_blue)
    def counter_terrorist_can_not_win(self):
        image_csgo = ImageEnhance.Contrast(self.image)
        image_csgo = image_csgo.enhance(5)
        self.savior(image_csgo)

humanoids = Population('mlp.jpg')
humanoids.opener()
humanoids.black_not_man()
humanoids.counter_terrorist_can_not_win()
humanoids.i_m_blue_dabudi()