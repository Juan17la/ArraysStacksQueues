from dispatch_queue import DispatchQueue
from truck import Truck
from delivery import Delivery

FLEET_SIZE = 9


class Hub:

    def __init__(self):
        # ARRAY: Fixed-size array of 9 trucks — each index is a physical bay in the depot
        # Mirrors a real parking lot where truck bays are numbered and never grow/shrink
        self.fleet = [Truck(i + 1) for i in range(FLEET_SIZE)]
        # QUEUE: Loaded trucks dispatched in strict arrival order (FIFO)
        self.dispatch_queue = DispatchQueue()
        self.deliveries = []
        self._counter = 0

    def create_delivery(self, label):
        self._counter += 1
        d = Delivery(self._counter, label)
        self.deliveries.append(d)
        return d

    def get_truck(self, index):
        # ARRAY: O(1) direct indexed access to a truck bay
        if 0 <= index < FLEET_SIZE:
            return self.fleet[index]
        return None

    def available_trucks(self):
        # ARRAY: Linear scan of fixed-size array filtering by status
        return [self.fleet[i] for i in range(FLEET_SIZE) if self.fleet[i].status == Truck.AVAILABLE]

    def load_truck(self, truck, delivery):
        if delivery.total_weight() > truck.max_weight:
            return False, "Total weight exceeds truck capacity."
        truck.load_delivery(delivery)
        # QUEUE: Enqueue truck — appends to rear of linked-list queue (FIFO insertion)
        self.dispatch_queue.enqueue(truck)
        return True, f"Loaded {delivery.package_count()} packages."

    def dispatch_next(self):
        # QUEUE: Dequeue front node — first truck loaded is first to leave (FIFO extraction)
        truck = self.dispatch_queue.dequeue()
        if truck:
            truck.status = Truck.EN_ROUTE
        return truck

    def pending_deliveries(self):
        return [d for d in self.deliveries if not d.is_loaded]

    def get_dispatch_queue(self):
        # QUEUE: Traverse front→rear returning ordered snapshot
        return self.dispatch_queue.to_list()

    def active_trucks(self):
        # ARRAY: Filter fixed array for en-route trucks
        return [self.fleet[i] for i in range(FLEET_SIZE) if self.fleet[i].status == Truck.EN_ROUTE]

    def completed_trucks(self):
        # ARRAY: Filter fixed array for completed trucks
        return [self.fleet[i] for i in range(FLEET_SIZE) if self.fleet[i].status == Truck.COMPLETED]

    def return_truck(self, truck):
        truck.reset()
