from app import App

# FLOW:
# 1. The user creates a Delivery and adds Packages to it, each with a destination and distance.
# 2. The user picks an available Truck from the fixed 9-bay fleet (Array) and loads the Delivery.
# 3. Loading sorts packages by distance and pushes them onto the Truck cargo Stack (LIFO), nearest on top.
# 4. The loaded Truck is placed in the Dispatch Queue (FIFO); first loaded = first to leave the hub.
# 5. The user dispatches trucks one by one and delivers each stop by popping the Stack in nearest-first order.

if __name__ == "__main__":
    App().run()
