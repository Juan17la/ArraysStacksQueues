class Package:

    TYPES = ["Electronics", "Clothing", "Food", "Furniture", "Books", "Toys"]

    def __init__(self, name, package_type, weight, size, destination, distance_km):
        self.name = name
        self.package_type = package_type
        self.weight = weight
        self.size = size
        self.destination = destination
        self.distance_km = distance_km

    def __str__(self):
        return f"{self.name} -> {self.destination} ({self.distance_km} km)"
