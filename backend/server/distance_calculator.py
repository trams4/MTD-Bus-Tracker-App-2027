import math

def dist(lat1, lon1, lat2, lon2):
    p1 = [math.radians(lat1), math.radians(lon1)]
    p2 = [math.radians(lat2), math.radians(lon2)]

    a = math.sin((p1[0] - p2[0]) / 2) ** 2 + math.cos(p1[0]) * math.cos(p2[0]) * (math.sin((p1[1] - p2[1]) / 2) ** 2)

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    d = 6371009 * c

    return d
