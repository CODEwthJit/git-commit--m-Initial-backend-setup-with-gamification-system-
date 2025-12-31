def calculate_level(points):
    if points >= 1000:
        return 5
    elif points >= 500:
        return 4
    elif points >= 250:
        return 3
    elif points >= 100:
        return 2
    return 1
    