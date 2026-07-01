import cv2
import os


def save_image(image, filename):

    folder = "outputs/images"

    os.makedirs(folder, exist_ok=True)

    path = os.path.join(folder, filename)

    cv2.imwrite(path, image)

    return path


def percentage(value):

    return round(value, 2)


def create_output_folders():

    folders = [

        "outputs/images",

        "outputs/reports",

        "data/uploads/reference",

        "data/uploads/comparison"

    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)