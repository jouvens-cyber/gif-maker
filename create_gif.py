import imageio.v3 as iio

filenames = ["im1.png", "im3.png"]
images =[]

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite("Jay.GIF", images, duration = 500, loop = 0)
