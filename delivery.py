class Delivery:

    def __init__(self, delivery_id, label):
        self.delivery_id = delivery_id
        self.label = label
        self.packages = []
        self.is_loaded = False
        self.is_completed = False

    def add_package(self, package):
        self.packages.append(package)

    def total_weight(self):
        return sum(p.weight for p in self.packages)

    def package_count(self):
        return len(self.packages)

    def __str__(self):
        return f"#{self.delivery_id} - {self.label}"
