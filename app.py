import tkinter as tk
from tkinter import ttk, messagebox
from hub import Hub
from package import Package


class App:

    def __init__(self):
        self.hub = Hub()

        self._del_combo_map = {}
        self._load_del_map = {}
        self._load_truck_map = {}
        self._reset_map = {}
        self._active_map = {}

        self.root = tk.Tk()
        self.root.title("Amazon Hub - Logistics Simulator")
        self.root.geometry("1100x700")
        self.root.minsize(950, 620)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Accent.TButton", font=("Segoe UI", 9, "bold"))
        style.configure("Header.TLabel", font=("Segoe UI", 13, "bold"))

        header = ttk.Label(
            self.root, text="Amazon Hub - Distribution Center",
            style="Header.TLabel", anchor="center"
        )
        header.pack(fill=tk.X, pady=(8, 0))

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

        self._build_delivery_tab()
        self._build_load_tab()
        self._build_dispatch_tab()

        self.notebook.bind("<<NotebookTabChanged>>", self._on_tab_change)
        self._refresh_deliveries()

    def run(self):
        self.root.mainloop()

    def _on_tab_change(self, event=None):
        idx = self.notebook.index(self.notebook.select())
        [self._refresh_deliveries, self._refresh_load, self._refresh_dispatch][idx]()

    def _tree(self, parent, cols, h=10):
        frame = ttk.Frame(parent)
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=h)
        sb = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=sb.set)
        for c in cols:
            tree.heading(c, text=c)
            tree.column(c, width=110, anchor=tk.CENTER)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb.pack(side=tk.RIGHT, fill=tk.Y)
        return frame, tree

    # =================== TAB 1: CREATE DELIVERY ===================

    def _build_delivery_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="  1. Create Delivery  ")

        top = ttk.Frame(tab)
        top.pack(fill=tk.X, padx=10, pady=(10, 5))

        f1 = ttk.LabelFrame(top, text="New Delivery")
        f1.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10), ipadx=4)

        ttk.Label(f1, text="Name:").pack(anchor=tk.W, padx=8, pady=(10, 0))
        self.del_name = ttk.Entry(f1, width=20)
        self.del_name.pack(padx=8, pady=2)

        ttk.Button(
            f1, text="Create Delivery", command=self._create_delivery,
            style="Accent.TButton"
        ).pack(padx=8, pady=12)

        f2 = ttk.LabelFrame(top, text="Add Package to Delivery")
        f2.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        row1 = ttk.Frame(f2)
        row1.pack(fill=tk.X, padx=8, pady=(8, 4))

        ttk.Label(row1, text="Delivery:").pack(side=tk.LEFT)
        self.del_select = ttk.Combobox(row1, state="readonly", width=22)
        self.del_select.pack(side=tk.LEFT, padx=(4, 12))

        ttk.Label(row1, text="Name:").pack(side=tk.LEFT)
        self.pkg_name = ttk.Entry(row1, width=14)
        self.pkg_name.pack(side=tk.LEFT, padx=(4, 12))

        ttk.Label(row1, text="Type:").pack(side=tk.LEFT)
        self.pkg_type = ttk.Combobox(row1, values=Package.TYPES, state="readonly", width=11)
        self.pkg_type.pack(side=tk.LEFT, padx=4)

        row2 = ttk.Frame(f2)
        row2.pack(fill=tk.X, padx=8, pady=(4, 8))

        ttk.Label(row2, text="Weight (kg):").pack(side=tk.LEFT)
        self.pkg_weight = ttk.Entry(row2, width=7)
        self.pkg_weight.pack(side=tk.LEFT, padx=(4, 12))

        ttk.Label(row2, text="Size (cm):").pack(side=tk.LEFT)
        self.pkg_size = ttk.Entry(row2, width=7)
        self.pkg_size.pack(side=tk.LEFT, padx=(4, 12))

        ttk.Label(row2, text="Destination:").pack(side=tk.LEFT)
        self.pkg_dest = ttk.Entry(row2, width=14)
        self.pkg_dest.pack(side=tk.LEFT, padx=(4, 12))

        ttk.Label(row2, text="Distance (km):").pack(side=tk.LEFT)
        self.pkg_dist = ttk.Entry(row2, width=7)
        self.pkg_dist.pack(side=tk.LEFT, padx=(4, 8))

        ttk.Button(
            row2, text="Add Package", command=self._add_package,
            style="Accent.TButton"
        ).pack(side=tk.LEFT, padx=4)

        bottom = ttk.Frame(tab)
        bottom.pack(fill=tk.BOTH, expand=True, padx=10, pady=(5, 10))

        left_b = ttk.LabelFrame(bottom, text="All Deliveries")
        left_b.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        cols1 = ("ID", "Name", "Packages", "Weight", "Status")
        f_t1, self.del_tree = self._tree(left_b, cols1, h=14)
        f_t1.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.del_tree.bind("<<TreeviewSelect>>", self._on_delivery_select)

        right_b = ttk.LabelFrame(bottom, text="Packages in Selected Delivery")
        right_b.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))

        cols2 = ("Name", "Type", "Weight", "Size", "Destination", "Distance")
        f_t2, self.pkg_tree = self._tree(right_b, cols2, h=14)
        f_t2.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def _create_delivery(self):
        name = self.del_name.get().strip()
        if not name:
            messagebox.showerror("Error", "Delivery name is required.")
            return
        d = self.hub.create_delivery(name)
        messagebox.showinfo("Created", f"Delivery #{d.delivery_id} — '{name}' created.")
        self.del_name.delete(0, tk.END)
        self._refresh_deliveries()

    def _add_package(self):
        del_key = self.del_select.get()
        if not del_key:
            messagebox.showerror("Error", "Select a delivery first.")
            return
        delivery = self._del_combo_map.get(del_key)
        if not delivery:
            messagebox.showerror("Error", "Invalid delivery. Create one first.")
            return
        if delivery.is_loaded:
            messagebox.showerror("Error", "Cannot modify a delivery already loaded on a truck.")
            return

        name = self.pkg_name.get().strip()
        if not name:
            messagebox.showerror("Error", "Package name is required.")
            return
        ptype = self.pkg_type.get()
        if not ptype:
            messagebox.showerror("Error", "Select a package type.")
            return
        try:
            weight = float(self.pkg_weight.get().strip())
            if weight <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Weight must be a positive number.")
            return
        try:
            size = float(self.pkg_size.get().strip())
            if size <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Size must be a positive number.")
            return
        dest = self.pkg_dest.get().strip()
        if not dest:
            messagebox.showerror("Error", "Destination is required.")
            return
        try:
            dist = float(self.pkg_dist.get().strip())
            if dist <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Distance must be a positive number.")
            return

        pkg = Package(name, ptype, weight, size, dest, dist)
        delivery.add_package(pkg)

        self.pkg_name.delete(0, tk.END)
        self.pkg_weight.delete(0, tk.END)
        self.pkg_size.delete(0, tk.END)
        self.pkg_dest.delete(0, tk.END)
        self.pkg_dist.delete(0, tk.END)
        self._refresh_deliveries()

    def _on_delivery_select(self, event=None):
        for r in self.pkg_tree.get_children():
            self.pkg_tree.delete(r)
        sel = self.del_tree.selection()
        if not sel:
            return
        values = self.del_tree.item(sel[0], "values")
        did = int(values[0])
        delivery = next((d for d in self.hub.deliveries if d.delivery_id == did), None)
        if delivery:
            for p in delivery.packages:
                self.pkg_tree.insert("", tk.END, values=(
                    p.name, p.package_type, f"{p.weight} kg",
                    f"{p.size} cm", p.destination, f"{p.distance_km} km"
                ))

    def _refresh_deliveries(self):
        self._del_combo_map = {}
        pending = self.hub.pending_deliveries()
        vals = []
        for d in pending:
            key = f"#{d.delivery_id} - {d.label}"
            self._del_combo_map[key] = d
            vals.append(key)
        self.del_select.config(values=vals)
        if self.del_select.get() not in self._del_combo_map:
            self.del_select.set("")

        for r in self.del_tree.get_children():
            self.del_tree.delete(r)
        for d in self.hub.deliveries:
            if d.is_completed:
                status = "Completed"
            elif d.is_loaded:
                status = "On Truck"
            else:
                status = "Pending"
            self.del_tree.insert("", tk.END, values=(
                d.delivery_id, d.label, d.package_count(),
                f"{d.total_weight():.1f} kg", status
            ))

    # =================== TAB 2: LOAD TRUCK ===================

    def _build_load_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="  2. Load Truck  ")

        top = ttk.Frame(tab)
        top.pack(fill=tk.X, padx=10, pady=(10, 5))

        f1 = ttk.LabelFrame(top, text="Assign Delivery to Truck")
        f1.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10), ipadx=4)

        ttk.Label(f1, text="Delivery:").pack(anchor=tk.W, padx=8, pady=(10, 0))
        self.load_del_sel = ttk.Combobox(f1, state="readonly", width=30)
        self.load_del_sel.pack(padx=8, pady=2)

        ttk.Label(f1, text="Truck:").pack(anchor=tk.W, padx=8, pady=(8, 0))
        self.load_truck_sel = ttk.Combobox(f1, state="readonly", width=30)
        self.load_truck_sel.pack(padx=8, pady=2)

        ttk.Button(
            f1, text="Load & Queue", command=self._load_truck,
            style="Accent.TButton"
        ).pack(padx=8, pady=12)

        f2 = ttk.LabelFrame(top, text="Return Completed Truck")
        f2.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10), ipadx=4)

        ttk.Label(f2, text="Truck:").pack(anchor=tk.W, padx=8, pady=(10, 0))
        self.reset_truck_sel = ttk.Combobox(f2, state="readonly", width=22)
        self.reset_truck_sel.pack(padx=8, pady=2)

        ttk.Button(
            f2, text="Return to Hub", command=self._reset_truck,
            style="Accent.TButton"
        ).pack(padx=8, pady=12)

        bottom = ttk.Frame(tab)
        bottom.pack(fill=tk.BOTH, expand=True, padx=10, pady=(5, 10))

        # ARRAY: Visual representation of fixed-size truck fleet array
        left_b = ttk.LabelFrame(bottom, text="Truck Fleet — Fixed Array (9 Bays)")
        left_b.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        cols = ("Bay", "Truck", "Status", "Capacity", "Load", "Delivery")
        f_t, self.fleet_tree = self._tree(left_b, cols, h=10)
        f_t.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.fleet_tree.bind("<<TreeviewSelect>>", self._on_fleet_select)

        right_b = ttk.LabelFrame(bottom, text="Cargo Stack — Top to Bottom (LIFO)")
        right_b.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))

        cols2 = ("Position", "Package", "Destination", "Distance", "Weight")
        f_t2, self.cargo_tree = self._tree(right_b, cols2, h=10)
        f_t2.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def _load_truck(self):
        del_key = self.load_del_sel.get()
        truck_key = self.load_truck_sel.get()
        if not del_key:
            messagebox.showerror("Error", "Select a delivery to load.")
            return
        if not truck_key:
            messagebox.showerror("Error", "Select a truck.")
            return
        delivery = self._load_del_map.get(del_key)
        truck = self._load_truck_map.get(truck_key)
        if not delivery or not truck:
            messagebox.showerror("Error", "Invalid selection. Refresh and try again.")
            return
        if delivery.package_count() == 0:
            messagebox.showerror("Error", "This delivery has no packages. Add packages first.")
            return

        ok, msg = self.hub.load_truck(truck, delivery)
        if ok:
            route = truck.cargo.to_list()
            info = f"Truck #{truck.truck_id} loaded.\n\n"
            info += "Optimized route (nearest first):\n"
            for i, p in enumerate(route, 1):
                info += f"  {i}. {p.destination} ({p.distance_km} km) — {p.name}\n"
            messagebox.showinfo("Loaded & Queued", info)
        else:
            messagebox.showerror("Error", msg)
        self._refresh_load()

    def _reset_truck(self):
        key = self.reset_truck_sel.get()
        if not key:
            messagebox.showerror("Error", "Select a completed truck to return.")
            return
        truck = self._reset_map.get(key)
        if not truck:
            messagebox.showerror("Error", "Invalid selection.")
            return
        self.hub.return_truck(truck)
        messagebox.showinfo("Done", f"Truck #{truck.truck_id} returned to hub and is available.")
        self._refresh_load()

    def _on_fleet_select(self, event=None):
        for r in self.cargo_tree.get_children():
            self.cargo_tree.delete(r)
        sel = self.fleet_tree.selection()
        if not sel:
            return
        values = self.fleet_tree.item(sel[0], "values")
        # ARRAY: O(1) access by bay index
        bay = int(values[0]) - 1
        truck = self.hub.get_truck(bay)
        if truck:
            # STACK: Traverse linked list top→bottom showing delivery order
            stack_items = truck.cargo.to_list()
            for i, p in enumerate(stack_items):
                label = "TOP" if i == 0 else str(i + 1)
                self.cargo_tree.insert("", tk.END, values=(
                    label, p.name, p.destination,
                    f"{p.distance_km} km", f"{p.weight} kg"
                ))

    def _refresh_load(self):
        self._load_del_map = {}
        ready = [d for d in self.hub.deliveries if not d.is_loaded and d.package_count() > 0]
        vals = []
        for d in ready:
            key = f"#{d.delivery_id} - {d.label} ({d.package_count()} pkgs, {d.total_weight():.1f} kg)"
            self._load_del_map[key] = d
            vals.append(key)
        self.load_del_sel.config(values=vals)
        if self.load_del_sel.get() not in self._load_del_map:
            self.load_del_sel.set("")

        self._load_truck_map = {}
        available = self.hub.available_trucks()
        tvals = []
        for t in available:
            key = f"Truck #{t.truck_id} (capacity: {t.max_weight} kg)"
            self._load_truck_map[key] = t
            tvals.append(key)
        self.load_truck_sel.config(values=tvals)
        if self.load_truck_sel.get() not in self._load_truck_map:
            self.load_truck_sel.set("")

        self._reset_map = {}
        completed = self.hub.completed_trucks()
        rvals = []
        for t in completed:
            key = f"Truck #{t.truck_id}"
            self._reset_map[key] = t
            rvals.append(key)
        self.reset_truck_sel.config(values=rvals)
        if self.reset_truck_sel.get() not in self._reset_map:
            self.reset_truck_sel.set("")

        for r in self.fleet_tree.get_children():
            self.fleet_tree.delete(r)
        # ARRAY: Iterate fixed-size truck array by index — each row = a physical bay
        for i in range(len(self.hub.fleet)):
            t = self.hub.fleet[i]
            del_label = t.delivery.label if t.delivery else "—"
            self.fleet_tree.insert("", tk.END, values=(
                i + 1, f"Truck #{t.truck_id}", t.status,
                f"{t.max_weight} kg", f"{t.current_weight:.1f} kg", del_label
            ))
        self._on_fleet_select()

    # =================== TAB 3: DISPATCH & DELIVER ===================

    def _build_dispatch_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="  3. Dispatch & Deliver  ")

        left = ttk.Frame(tab)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 5), pady=10)

        q_frame = ttk.LabelFrame(left, text="Dispatch Queue (FIFO — First Loaded, First Out)")
        q_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 5))

        cols = ("Position", "Truck", "Delivery", "Packages", "Weight")
        f_q, self.dq_tree = self._tree(q_frame, cols, h=6)
        f_q.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        ttk.Button(
            q_frame, text="Dispatch Next Truck",
            command=self._dispatch_truck, style="Accent.TButton"
        ).pack(pady=8)

        log_frame = ttk.LabelFrame(left, text="Delivery Log")
        log_frame.pack(fill=tk.BOTH, expand=True, pady=(5, 0))

        cols_log = ("Truck", "Package", "Destination", "Distance")
        f_log, self.log_tree = self._tree(log_frame, cols_log, h=8)
        f_log.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        right = ttk.Frame(tab)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 10), pady=10)

        active_frame = ttk.LabelFrame(right, text="Active Truck — Deliver Stops")
        active_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(active_frame, text="Select Truck:").pack(anchor=tk.W, padx=8, pady=(8, 0))
        self.dp_truck_sel = ttk.Combobox(active_frame, state="readonly", width=30)
        self.dp_truck_sel.pack(padx=8, pady=2)
        self.dp_truck_sel.bind("<<ComboboxSelected>>", self._on_active_select)

        cols_a = ("Position", "Package", "Destination", "Distance", "Weight")
        f_a, self.active_tree = self._tree(active_frame, cols_a, h=10)
        f_a.pack(fill=tk.BOTH, expand=True, padx=8, pady=5)

        ttk.Button(
            active_frame, text="Deliver Next Stop",
            command=self._deliver_next, style="Accent.TButton"
        ).pack(pady=8)

    def _dispatch_truck(self):
        if self.hub.dispatch_queue.is_empty():
            messagebox.showerror("Error", "No trucks in dispatch queue. Load a truck first.")
            return
        truck = self.hub.dispatch_next()
        if truck:
            stops = truck.cargo.size()
            messagebox.showinfo(
                "Dispatched",
                f"Truck #{truck.truck_id} has left the hub with {stops} stop(s)."
            )
        self._refresh_dispatch()

    def _on_active_select(self, event=None):
        for r in self.active_tree.get_children():
            self.active_tree.delete(r)
        key = self.dp_truck_sel.get()
        if not key:
            return
        truck = self._active_map.get(key)
        if not truck:
            return
        # STACK: Display cargo from top (next delivery) to bottom (farthest)
        for i, p in enumerate(truck.cargo.to_list()):
            label = "NEXT" if i == 0 else str(i + 1)
            self.active_tree.insert("", tk.END, values=(
                label, p.name, p.destination,
                f"{p.distance_km} km", f"{p.weight} kg"
            ))

    def _deliver_next(self):
        key = self.dp_truck_sel.get()
        if not key:
            messagebox.showerror("Error", "Select an active truck first.")
            return
        truck = self._active_map.get(key)
        if not truck:
            messagebox.showerror("Error", "Invalid selection.")
            return
        if not truck.has_cargo():
            messagebox.showinfo("Info", "This truck has no remaining stops.")
            return

        # STACK: Pop — delivers nearest destination (top of stack)
        pkg = truck.deliver_next()
        if pkg:
            msg = f"Delivered '{pkg.name}' to {pkg.destination} ({pkg.distance_km} km)\n\n"
            if truck.has_cargo():
                nxt = truck.cargo.peek()
                msg += f"Next stop: {nxt.destination} ({nxt.distance_km} km)"
            else:
                msg += "All stops complete! Return truck from the Load tab."
            messagebox.showinfo("Delivered", msg)
        self._refresh_dispatch()

    def _refresh_dispatch(self):
        # QUEUE: Show dispatch queue contents in FIFO order
        for r in self.dq_tree.get_children():
            self.dq_tree.delete(r)
        for i, t in enumerate(self.hub.get_dispatch_queue(), 1):
            del_label = t.delivery.label if t.delivery else "—"
            self.dq_tree.insert("", tk.END, values=(
                i, f"Truck #{t.truck_id}", del_label,
                t.cargo.size(), f"{t.current_weight:.1f} kg"
            ))

        self._active_map = {}
        active = self.hub.active_trucks()
        vals = []
        for t in active:
            key = f"Truck #{t.truck_id} ({t.cargo.size()} stops left)"
            self._active_map[key] = t
            vals.append(key)
        self.dp_truck_sel.config(values=vals)
        if self.dp_truck_sel.get() not in self._active_map:
            self.dp_truck_sel.set("")
            for r in self.active_tree.get_children():
                self.active_tree.delete(r)
        else:
            self._on_active_select()

        for r in self.log_tree.get_children():
            self.log_tree.delete(r)
        # ARRAY: Scan fixed truck fleet array to collect all delivery history
        for i in range(len(self.hub.fleet)):
            t = self.hub.fleet[i]
            for p in t.delivered:
                self.log_tree.insert("", tk.END, values=(
                    f"Truck #{t.truck_id}", p.name,
                    p.destination, f"{p.distance_km} km"
                ))
