import cv2
import os

TRAIN_PATH = "./DATASET/train"

for emotion_folder in os.listdir(TRAIN_PATH):
    for name in os.listdir(os.path.join(TRAIN_PATH, emotion_folder)):
        image_path = os.path.join(TRAIN_PATH, emotion_folder, name).replace("\\", "/")

        new_path = f"{TRAIN_PATH}/gray/{emotion_folder}/{name}"
        img = cv2.imread(image_path)
        img = cv2.resize(img, (48, 48))
        img = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        print(new_path)
        os.makedirs(os.path.dirname(new_path), exist_ok=True)
        cv2.imwrite(new_path, img)