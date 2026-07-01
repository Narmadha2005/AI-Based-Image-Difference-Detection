import numpy as np


def calculate_statistics(mask, contours, similarity):

    total_pixels = mask.shape[0] * mask.shape[1]

    changed_pixels = np.count_nonzero(mask)

    difference = (changed_pixels / total_pixels) * 100

    stats = {

        "similarity": similarity,

        "difference": difference,

        "changed_pixels": changed_pixels,

        "total_pixels": total_pixels,

        "regions": len(contours),

        "coverage": round(difference, 2)

    }

    return stats