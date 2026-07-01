import cv2
import numpy as np
import os


def create_overlay(original, highlighted):

    """
    Create overlay image.
    """

    if len(original.shape) == 2:
        original = cv2.cvtColor(original, cv2.COLOR_GRAY2BGR)

    overlay = cv2.addWeighted(
        original,
        0.6,
        highlighted,
        0.4,
        0
    )

    return overlay


def create_heatmap(mask):

    """
    Create heatmap from difference mask.
    """

    heatmap = cv2.applyColorMap(
        mask,
        cv2.COLORMAP_JET
    )

    return heatmap


def create_side_by_side(img1, img2):

    """
    Combine two images horizontally.
    """

    if len(img1.shape) == 2:
        img1 = cv2.cvtColor(img1, cv2.COLOR_GRAY2BGR)

    if len(img2.shape) == 2:
        img2 = cv2.cvtColor(img2, cv2.COLOR_GRAY2BGR)

    return np.hstack((img1, img2))


def save_outputs(
    original,
    highlighted,
    mask,
    overlay,
    heatmap
):

    folder = "outputs/images"

    os.makedirs(folder, exist_ok=True)

    cv2.imwrite(
        os.path.join(folder, "highlighted.png"),
        highlighted
    )

    cv2.imwrite(
        os.path.join(folder, "difference_mask.png"),
        mask
    )

    cv2.imwrite(
        os.path.join(folder, "overlay.png"),
        overlay
    )

    cv2.imwrite(
        os.path.join(folder, "heatmap.png"),
        heatmap
    )

    cv2.imwrite(
        os.path.join(folder, "original.png"),
        original
    )