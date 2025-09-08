import cv2
import os
# import tensorflow as tf

label_to_emotion = {
    "1": "Surprins",
    "2": "Frica",
    "3": "Dezgust",
    "4": "Fericire",
    "5": "Tristete",
    "6": "Furie",
    "7": "Neutru"
}

train_images = []

TRAIN_PATH = "./DATASET/train/gray"

for emotion_folder in os.listdir(TRAIN_PATH):
    for name in os.listdir(os.path.join(TRAIN_PATH, emotion_folder)):
        image_path = os.path.join(TRAIN_PATH, emotion_folder, name).replace("\\", "/")
        train_images.append(
            {
                "path": image_path,
                "label": emotion_folder
            }
        )

print(train_images[10004])