import os
import cv2
import imghdr
import matplotlib
import tensorflow as tf
import keras
import matplotlib
from matplotlib import pyplot as plt
import numpy as np

#os.mkdir("training data")
#os.mkdir("training data/nocancer")
#os.mkdir("training data/cancer")
#os.mkdir("training data/nocancer/healthy")
#os.mkdir("training data/cancer/neuroendocrine")
#os.mkdir("training data/cancer/exocrine")

#data pipeline
data_dir ='data'
image_exts = ['jpeg', 'jpg']

data = tf.keras.utils.image_dataset_from_directory('cd')
data_iterator = data.as_numpy_iterator()
batch = data_iterator.next()

print(batch)

print(f'divide')
print(batch[0].shape)
print(batch[1])

#lets see
fig, ax = plt.subplots(ncols=4, figsize=(20,20))
for idx, img in enumerate(batch[0][:4]):
    ax[idx].imshow(img.astype(int))
    ax[idx].title.set_text(batch[1][idx])


batch = data_iterator.next()    