def calculate_score(similarity):

    if similarity >= 99:

        marks = 100

    elif similarity >= 97:

        marks = 95

    elif similarity >= 95:

        marks = 90

    elif similarity >= 90:

        marks = 85

    elif similarity >= 80:

        marks = 75

    elif similarity >= 70:

        marks = 65

    else:

        marks = 50

    return marks