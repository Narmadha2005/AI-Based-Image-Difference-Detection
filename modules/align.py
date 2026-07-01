import cv2
import numpy as np


def align_images(img1, img2):
    """
    Align img2 with img1 using ORB feature matching.
    Returns aligned versions of both images.
    """

    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    orb = cv2.ORB_create(5000)

    kp1, des1 = orb.detectAndCompute(gray1, None)
    kp2, des2 = orb.detectAndCompute(gray2, None)

    if des1 is None or des2 is None:
        return img1, img2

    matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

    matches = matcher.match(des1, des2)

    if len(matches) < 10:
        return img1, img2

    matches = sorted(matches, key=lambda x: x.distance)

    src_pts = np.float32(
        [kp1[m.queryIdx].pt for m in matches]
    ).reshape(-1, 1, 2)

    dst_pts = np.float32(
        [kp2[m.trainIdx].pt for m in matches]
    ).reshape(-1, 1, 2)

    H, _ = cv2.findHomography(
        dst_pts,
        src_pts,
        cv2.RANSAC,
        5.0
    )

    if H is None:
        return img1, img2

    h, w = img1.shape[:2]

    aligned = cv2.warpPerspective(img2, H, (w, h))

    return img1, aligned