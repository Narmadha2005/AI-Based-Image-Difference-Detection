import cv2
import numpy as np


def detect_changes(img1, img2, diff):

    thresh = cv2.threshold(
        diff,
        0,
        255,
        cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU
    )[1]

    kernel = np.ones((5,5), np.uint8)

    thresh = cv2.dilate(
        thresh,
        kernel,
        iterations=2
    )

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    highlighted = cv2.cvtColor(
        img2,
        cv2.COLOR_GRAY2BGR
    )

    valid = []

    for contour in contours:

        if cv2.contourArea(contour) < 100:
            continue

        x,y,w,h = cv2.boundingRect(contour)

        cv2.rectangle(
            highlighted,
            (x,y),
            (x+w,y+h),
            (0,255,0),
            3
        )

        cv2.putText(

            highlighted,

            "Change",

            (x,y-10),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.6,

            (0,255,0),

            2

        )

        valid.append((x,y,w,h))

    return highlighted, thresh, valid