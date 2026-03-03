from stack import Stack


class Truck:

    AVAILABLE = "Available"
    LOADED = "Loaded"
    EN_ROUTE = "En Route"
    COMPLETED = "Completed"

    def __init__(self, truck_id, max_weight=500.0):
        self.truck_id = truck_id
        self.max_weight = max_weight
        # STACK: Cargo stored as LIFO linked-list — top pointer tracks next delivery stop
        self.cargo = Stack()
        self.delivery = None
        self.status = self.AVAILABLE
        self.current_weight = 0.0
        self.delivered = []

    def load_delivery(self, delivery):
        # STACK: Optimized loading —
        # 1. Sort packages by distance DESCENDING so farthest is pushed first (stack bottom)
        # 2. Each push() inserts at linked-list head — O(1)
        # 3. Nearest destination ends up on TOP of the stack
        # 4. Delivering via pop() serves nearest→farthest without ever reshuffling cargo
        self.cargo.clear()
        self.delivered = []
        self.current_weight = 0.0
        sorted_pkgs = sorted(delivery.packages, key=lambda p: p.distance_km, reverse=True)
        for pkg in sorted_pkgs:
            # STACK: Push — new node becomes head of linked list (LIFO insertion)
            self.cargo.push(pkg)
            self.current_weight += pkg.weight
        self.delivery = delivery
        delivery.is_loaded = True
        self.status = self.LOADED

    def deliver_next(self):
        # STACK: Pop head node — removes nearest remaining destination (LIFO extraction)
        pkg = self.cargo.pop()
        if pkg:
            self.current_weight -= pkg.weight
            self.delivered.append(pkg)
            if self.cargo.is_empty():
                self.status = self.COMPLETED
                if self.delivery:
                    self.delivery.is_completed = True
        return pkg

    def has_cargo(self):
        # STACK: Check if linked-list head is not None
        return not self.cargo.is_empty()

    def reset(self):
        # STACK: Discard all nodes by resetting head pointer
        self.cargo.clear()
        self.delivery = None
        self.current_weight = 0.0
        self.delivered = []
        self.status = self.AVAILABLE

    def __str__(self):
        return f"Truck #{self.truck_id} [{self.status}]"
