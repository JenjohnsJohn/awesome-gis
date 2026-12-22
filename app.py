from math import asin, cos, radians, sin, sqrt

def distance_km(a, b):
    for lat, lon in (a, b):
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError("coordinate out of bounds")
    lat1, lon1, lat2, lon2 = map(radians, [a[0],a[1],b[0],b[1]])
    h = sin((lat2-lat1)/2)**2 + cos(lat1)*cos(lat2)*sin((lon2-lon1)/2)**2
    return 6371.0088 * 2 * asin(sqrt(h))
