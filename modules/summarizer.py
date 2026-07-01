def generate_summary(stats, score):

    similarity = stats["similarity"]

    difference = stats["difference"]

    regions = stats["regions"]

    if difference < 2:

        level = "Very Minor"

    elif difference < 5:

        level = "Minor"

    elif difference < 10:

        level = "Moderate"

    elif difference < 20:

        level = "High"

    else:

        level = "Very High"

    confidence = similarity

    summary = f"""

AI IMAGE DIFFERENCE SUMMARY

Overall Result
----------------------------

The comparison detected {regions} changed regions.

Approximately {difference:.2f}% of the image has changed.

Overall similarity between the images is {similarity:.2f}%.

Severity Level : {level}

Confidence : {confidence:.2f}%

Evaluation Score : {score}/100

The detected modifications indicate {level.lower()} changes
between the reference and comparison images.

"""

    return summary