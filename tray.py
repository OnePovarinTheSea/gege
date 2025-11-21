from PIL import Image, ImageFilter, ImageEnhance

FILENAME = 'mlp.jpg'
with Image.open(FILENAME) as rump:
    print('размерная сетка:', rump.size)
    print('форвард в ауте:', rump.format)
    print('тип который не смог:', rump.mode)
    rump.show()
    rump_emo = rump.convert('L')
    rump_emo.show()
    rump_blur = rump.filter(ImageFilter.BoxBlur(9))
    rump_blur.show()
    rump_rot = rump.transpose(Image.ROTATE_90)
    rump_rot.show()
    rump_flip = rump.transpose(Image.FLIP_LEFT_RIGHT)
    rump_flip.show()
    rump_contra = ImageEnhance.Contrast(rump)
    rump_contra = rump_contra.enhance(9)
    rump_contra.show()

