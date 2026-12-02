import tkinter as tk
from tkinter import ttk, messagebox

from models import Customer, MenuItem, Order, Restaurant
from restaurant import RestaurantOrderManager
from validation import required_text, nonnegative_price


class RestaurantApp:
    def __init__(self, root):
        self.root = root
        self.restaurant = Restaurant("Restaurant Order Manager")
        self.manager = RestaurantOrderManager(self.restaurant)
        self.next_customer_id = 1
        self.next_menu_id = 1
        self.next_order_id = 1001
        self.order_item_ids = []

        self.root.title("Restaurant Order Management System")
        self.root.geometry("1100x760")
        self.root.minsize(900, 620)

        self._configure_styles()
        self._build_interface()
        self._load_sample_menu()
        self._refresh_all()

    def _configure_styles(self):
        self.colors = {
            "navy": "#17324d",
            "blue": "#246bce",
            "blue_dark": "#1b55a4",
            "surface": "#f5f7fb",
            "card": "#ffffff",
            "border": "#d9e2ec",
            "text": "#1f2937",
            "muted": "#64748b",
            "success": "#16805c",
            "warning": "#a15c00",
            "danger": "#b42318",
        }
        self.root.configure(bg=self.colors["surface"])
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("App.TFrame", background=self.colors["surface"])
        style.configure("Header.TFrame", background=self.colors["navy"])
        style.configure("Title.TLabel", background=self.colors["navy"],
                        foreground="#ffffff", font=("Segoe UI", 21, "bold"))
        style.configure("Subtitle.TLabel", background=self.colors["navy"],
                        foreground="#cbd8e6", font=("Segoe UI", 10))
        style.configure("Card.TLabelframe", background=self.colors["card"],
                        bordercolor=self.colors["border"], relief="solid")
        style.configure("Card.TLabelframe.Label", background=self.colors["card"],
                        foreground=self.colors["navy"], font=("Segoe UI", 11, "bold"))
        style.configure("SectionTitle.TLabel", background=self.colors["surface"],
                        foreground=self.colors["navy"], font=("Segoe UI", 15, "bold"))
        style.configure("Helper.TLabel", background=self.colors["surface"],
                        foreground=self.colors["muted"], font=("Segoe UI", 9))
        style.configure("Status.TLabel", background="#e8f1fc",
                        foreground=self.colors["navy"], font=("Segoe UI", 10, "bold"),
                        padding=(10, 7))
        style.configure("Feedback.TLabel", background=self.colors["surface"],
                        foreground=self.colors["success"], font=("Segoe UI", 9, "bold"))
        style.configure("Badge.TLabel", background="#2d8a70", foreground="#ffffff",
                        font=("Segoe UI", 9, "bold"), padding=(10, 6))
        style.configure("Toolbar.TLabel", background=self.colors["surface"],
                        foreground=self.colors["navy"], font=("Segoe UI", 9, "bold"))
        style.configure("Total.TLabel", background=self.colors["card"],
                        foreground=self.colors["navy"], font=("Segoe UI", 13, "bold"))
        style.configure("TNotebook", background=self.colors["surface"], borderwidth=0)
        style.configure("TNotebook.Tab", padding=(16, 9), font=("Segoe UI", 10, "bold"))
        style.map("TNotebook.Tab", foreground=[("selected", self.colors["blue"])])
        style.configure("TButton", padding=(11, 7), font=("Segoe UI", 9, "bold"))
        style.configure("Primary.TButton", background=self.colors["blue"],
                        foreground="#ffffff", padding=(13, 8))
        style.map("Primary.TButton", background=[("active", self.colors["blue_dark"])])
        style.configure("Danger.TButton", foreground=self.colors["danger"])
        style.configure("Treeview", background=self.colors["card"],
                        fieldbackground=self.colors["card"], foreground=self.colors["text"],
                        rowheight=30, font=("Segoe UI", 9))
        style.configure("Treeview.Heading", background="#e8eef5",
                        foreground=self.colors["navy"], font=("Segoe UI", 9, "bold"),
                        padding=(8, 7))
        style.map("Treeview", background=[("selected", "#cfe1fb")],
                  foreground=[("selected", self.colors["navy"])])

    def _build_interface(self):
        header = ttk.Frame(self.root, padding=(24, 20), style="Header.TFrame")
        header.pack(fill="x")
        header_content = ttk.Frame(header, style="Header.TFrame")
        header_content.pack(fill="x")
        title_block = ttk.Frame(header_content, style="Header.TFrame")
        title_block.pack(side="left")
        ttk.Label(title_block, text="Restaurant Order Manager",
                  style="Title.TLabel").pack(anchor="w")
        ttk.Label(title_block,
                  text="Build orders, manage the live queue, and keep a clear history",
                  style="Subtitle.TLabel").pack(anchor="w", pady=(4, 0))
        ttk.Label(header_content, text="LIVE SESSION",
                  style="Badge.TLabel").pack(side="right", anchor="n")

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=18, pady=(0, 18))

        self.menu_tab = ttk.Frame(self.tabs, padding=18, style="App.TFrame")
        self.customer_tab = ttk.Frame(self.tabs, padding=18, style="App.TFrame")
        self.order_tab = ttk.Frame(self.tabs, padding=18, style="App.TFrame")
        self.display_tab = ttk.Frame(self.tabs, padding=18, style="App.TFrame")

        self.tabs.add(self.menu_tab, text="Menu")
        self.tabs.add(self.customer_tab, text="Customers")
        self.tabs.add(self.order_tab, text="Create Order")
        self.tabs.add(self.display_tab, text="Orders & History")

        self._build_menu_tab()
        self._build_customer_tab()
        self._build_order_tab()
        self._build_display_tab()

    def _build_menu_tab(self):
        ttk.Label(self.menu_tab, text="Menu catalog", style="SectionTitle.TLabel").pack(anchor="w")
        ttk.Label(self.menu_tab, text="Keep the items and prices available when building a new order.",
                  style="Helper.TLabel").pack(anchor="w", pady=(2, 14))
        form = ttk.LabelFrame(self.menu_tab, text="Add menu item", padding=14,
                              style="Card.TLabelframe")
        form.pack(fill="x")
        self.menu_name = tk.StringVar()
        self.menu_price = tk.StringVar()
        ttk.Label(form, text="Item name").grid(row=0, column=0, sticky="w")
        ttk.Entry(form, textvariable=self.menu_name, width=28).grid(
            row=1, column=0, padx=(0, 12), pady=(4, 0), sticky="ew")
        ttk.Label(form, text="Price ($)").grid(row=0, column=1, sticky="w")
        ttk.Entry(form, textvariable=self.menu_price, width=14).grid(
            row=1, column=1, padx=(0, 12), pady=(4, 0), sticky="ew")
        ttk.Button(form, text="Add item", style="Primary.TButton",
                   command=self.add_menu_item).grid(row=1, column=2, pady=(4, 0))
        form.columnconfigure(0, weight=1)
        self.menu_tree = self._make_tree(self.menu_tab, ("id", "name", "price"),
                                         ("ID", "Item", "Price"), (70, 350, 120))

    def _build_customer_tab(self):
        ttk.Label(self.customer_tab, text="Customer directory", style="SectionTitle.TLabel").pack(anchor="w")
        ttk.Label(self.customer_tab, text="Add customers once, then select them when you create an order.",
                  style="Helper.TLabel").pack(anchor="w", pady=(2, 14))
        form = ttk.LabelFrame(self.customer_tab, text="Add customer", padding=14,
                              style="Card.TLabelframe")
        form.pack(fill="x")
        self.customer_name = tk.StringVar()
        self.customer_phone = tk.StringVar()
        ttk.Label(form, text="Customer name").grid(row=0, column=0, sticky="w")
        ttk.Entry(form, textvariable=self.customer_name, width=30).grid(
            row=1, column=0, padx=(0, 12), pady=(4, 0), sticky="ew")
        ttk.Label(form, text="Phone (optional)").grid(row=0, column=1, sticky="w")
        ttk.Entry(form, textvariable=self.customer_phone, width=22).grid(
            row=1, column=1, padx=(0, 12), pady=(4, 0))
        ttk.Button(form, text="Add customer", style="Primary.TButton",
                   command=self.add_customer).grid(row=1, column=2, pady=(4, 0))
        form.columnconfigure(0, weight=1)
        self.customer_tree = self._make_tree(self.customer_tab, ("id", "name", "phone"),
                                              ("Customer ID", "Name", "Phone"), (110, 350, 180))

    def _build_order_tab(self):
        ttk.Label(self.order_tab, text="Build a new order", style="SectionTitle.TLabel").pack(anchor="w")
        ttk.Label(self.order_tab,
                  text="Choose a customer, add one or more menu items, then submit the order to the queue.",
                  style="Helper.TLabel").pack(anchor="w", pady=(2, 14))
        customer_frame = ttk.LabelFrame(self.order_tab, text="1. Choose customer", padding=14,
                                        style="Card.TLabelframe")
        customer_frame.pack(fill="x")
        self.order_customer = tk.StringVar()
        self.customer_combo = ttk.Combobox(customer_frame, textvariable=self.order_customer,
                                            state="readonly", width=55)
        self.customer_combo.pack(fill="x", expand=True)

        item_frame = ttk.LabelFrame(self.order_tab, text="2. Add menu items", padding=14,
                                    style="Card.TLabelframe")
        item_frame.pack(fill="x", pady=10)
        self.order_menu_item = tk.StringVar()
        self.menu_combo = ttk.Combobox(item_frame, textvariable=self.order_menu_item,
                                       state="readonly", width=55)
        self.menu_combo.pack(side="left", fill="x", expand=True)
        ttk.Button(item_frame, text="Add item", command=self.add_item_to_order).pack(
            side="left", padx=(10, 0))

        selected_frame = ttk.LabelFrame(self.order_tab, text="3. Review and submit", padding=14,
                                        style="Card.TLabelframe")
        selected_frame.pack(fill="both", expand=True)
        self.selected_list = tk.Listbox(
            selected_frame, height=8, activestyle="none",
            bg=self.colors["card"], fg=self.colors["text"],
            selectbackground="#cfe1fb", selectforeground=self.colors["navy"],
            highlightthickness=1, highlightcolor=self.colors["blue"],
            relief="flat", font=("Segoe UI", 10))
        self.selected_list.pack(fill="both", expand=True)
        self.order_total_label = ttk.Label(selected_frame, text="Total: $0.00",
                                           style="Total.TLabel")
        self.order_total_label.pack(anchor="e", pady=8)
        buttons = ttk.Frame(selected_frame)
        buttons.pack(fill="x")
        ttk.Button(buttons, text="Remove Selected Item", command=self.remove_selected_item).pack(side="left")
        ttk.Button(buttons, text="Submit order", style="Primary.TButton",
                   command=self.submit_order).pack(side="right")

    def _build_display_tab(self):
        ttk.Label(self.display_tab, text="Live order queue", style="SectionTitle.TLabel").pack(anchor="w")
        ttk.Label(
            self.display_tab,
            text="Select a pending order to change its place in line, process the next order, or inspect history.",
            style="Helper.TLabel"
        ).pack(anchor="w", pady=(2, 12))

        toolbar = ttk.Frame(self.display_tab, style="App.TFrame")
        toolbar.pack(fill="x", pady=(0, 5))
        ttk.Label(toolbar, text="Queue actions", style="Toolbar.TLabel").pack(
            side="left", padx=(0, 8))
        ttk.Button(toolbar, text="Process next", style="Primary.TButton",
                   command=self.process_next_order).pack(side="left")
        ttk.Button(toolbar, text="↑ Move forward", command=lambda: self.move_selected_order(-1)).pack(
            side="left", padx=(8, 0))
        ttk.Button(toolbar, text="↓ Move back", command=lambda: self.move_selected_order(1)).pack(
            side="left", padx=(6, 0))
        ttk.Button(toolbar, text="Sort by Order ID (insertion sort)",
                   command=self.sort_display).pack(side="left", padx=(6, 0))
        ttk.Button(toolbar, text="Refresh", command=self._refresh_all).pack(side="right")

        management = ttk.Frame(self.display_tab, style="App.TFrame")
        management.pack(fill="x", pady=(0, 8))
        ttk.Label(management, text="History & records", style="Toolbar.TLabel").pack(
            side="left", padx=(0, 8))
        ttk.Button(management, text="Undo last processed",
                   command=self.undo_last_processed).pack(side="left")
        ttk.Button(management, text="Delete pending",
                   style="Danger.TButton",
                   command=self.delete_selected_pending_order).pack(side="left", padx=(6, 0))
        ttk.Button(management, text="Delete history",
                   style="Danger.TButton",
                   command=self.delete_selected_history_order).pack(side="left", padx=(6, 0))
        self.queue_feedback = ttk.Label(
            management,
            text="Tip: move an order, then sort by ID to see insertion sort reorder the queue.",
            style="Feedback.TLabel"
        )
        self.queue_feedback.pack(side="right")

        self.search_var = tk.StringVar()
        search_box = ttk.Frame(self.display_tab, style="App.TFrame")
        search_box.pack(fill="x", pady=(0, 8))
        ttk.Label(search_box, text="Find an order", style="Toolbar.TLabel").pack(side="left")
        ttk.Entry(search_box, textvariable=self.search_var, width=28).pack(side="left", padx=8)
        ttk.Button(search_box, text="Search", command=self.search_display).pack(side="left")
        ttk.Button(search_box, text="Clear", command=self.clear_search).pack(side="left", padx=6)

        self.queue_status = ttk.Label(search_box, text="Pending: 0 | Completed: 0",
                                      style="Status.TLabel")
        self.queue_status.pack(side="right")

        self.orders_tree = self._make_tree(
            self.display_tab, ("id", "customer", "items", "total", "status", "queue"),
            ("Order ID", "Customer", "Items", "Total", "Status", "Queue #"),
            (90, 180, 300, 100, 120, 85), height=12)

        history_frame = ttk.LabelFrame(
            self.display_tab, text="Order history · stack (latest first)",
            padding=10, style="Card.TLabelframe")
        history_frame.pack(fill="x", pady=(10, 0))
        self.history_tree = self._make_tree(history_frame, ("id", "customer", "total", "status"),
                                             ("Order ID", "Customer", "Total", "Status"),
                                             (90, 180, 100, 120), height=5)

    def _make_tree(self, parent, columns, headings, widths, height=10):
        frame = ttk.Frame(parent, style="App.TFrame")
        frame.pack(fill="both", expand=True, pady=(8, 0))
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=height,
                            selectmode="browse")
        for column, heading, width in zip(columns, headings, widths):
            tree.heading(column, text=heading)
            tree.column(column, width=width, anchor="w")
        tree.tag_configure("evenrow", background="#ffffff")
        tree.tag_configure("oddrow", background="#f7fafd")
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        return tree

    def _load_sample_menu(self):
        samples = [("Burger", 8.99), ("Fries", 3.49), ("Soft Drink", 2.49),
                   ("Salad", 6.99), ("Chicken Sandwich", 9.49)]
        for name, price in samples:
            self.restaurant.add_menu_item(MenuItem(self.next_menu_id, name, price))
            self.next_menu_id += 1

    def add_menu_item(self):
        try:
            name = required_text(self.menu_name.get(), "Item name")
            price = nonnegative_price(self.menu_price.get())
            self.restaurant.add_menu_item(MenuItem(self.next_menu_id, name, price))
            self.next_menu_id += 1
            self.menu_name.set("")
            self.menu_price.set("")
            self._refresh_all()
        except ValueError as error:
            messagebox.showerror("Invalid Menu Item", str(error), parent=self.root)

    def add_customer(self):
        try:
            name = required_text(self.customer_name.get(), "Customer name")
            phone = self.customer_phone.get().strip()
            self.restaurant.add_customer(Customer(self.next_customer_id, name, phone))
            self.next_customer_id += 1
            self.customer_name.set("")
            self.customer_phone.set("")
            self._refresh_all()
        except ValueError as error:
            messagebox.showerror("Invalid Customer", str(error), parent=self.root)

    def add_item_to_order(self):
        selected = self.menu_combo.current()
        if selected < 0:
            messagebox.showwarning("Select an Item", "Choose a menu item first.", parent=self.root)
            return
        item = self.restaurant.menu[selected]
        self.order_item_ids.append(item.item_id)
        self.selected_list.insert("end", f"{item.name} - ${item.price:.2f}")
        self._update_order_total()

    def remove_selected_item(self):
        selection = self.selected_list.curselection()
        if not selection:
            messagebox.showwarning("Select an Item", "Choose an order item to remove.", parent=self.root)
            return
        index = selection[0]
        self.selected_list.delete(index)
        del self.order_item_ids[index]
        self._update_order_total()

    def _update_order_total(self):
        lookup = {item.item_id: item for item in self.restaurant.menu}
        total = sum(lookup[item_id].price for item_id in self.order_item_ids)
        self.order_total_label.config(text=f"Total: ${total:.2f}")

    def submit_order(self):
        customer_index = self.customer_combo.current()
        if customer_index < 0:
            messagebox.showwarning("Select Customer", "Add and select a customer before submitting an order.", parent=self.root)
            return
        if not self.order_item_ids:
            messagebox.showwarning("Empty Order", "Add at least one menu item before submitting.", parent=self.root)
            return
        customer = self.restaurant.customers[customer_index]
        lookup = {item.item_id: item for item in self.restaurant.menu}
        order = Order(self.next_order_id, customer, [lookup[item_id] for item_id in self.order_item_ids])
        try:
            self.manager.submit_order(order)
        except ValueError as error:
            messagebox.showerror("Could Not Submit Order", str(error), parent=self.root)
            return
        self.next_order_id += 1
        self.order_item_ids.clear()
        self.selected_list.delete(0, "end")
        self._update_order_total()
        self._refresh_all()
        messagebox.showinfo("Order Submitted", f"Order #{order.order_id} was added to the Queue.", parent=self.root)
        self.tabs.select(self.display_tab)

    def process_next_order(self):
        try:
            order = self.manager.process_next_order()
            self._refresh_all()
            messagebox.showinfo("Order Processed", f"Order #{order.order_id} was completed and pushed onto the Stack.", parent=self.root)
        except IndexError as error:
            messagebox.showwarning("No Pending Orders", str(error), parent=self.root)

    def move_selected_order(self, direction):
        selection = self.orders_tree.selection()
        if not selection:
            messagebox.showwarning(
                "Select a Pending Order",
                "Select a pending order in the queue before moving it.",
                parent=self.root
            )
            return

        values = self.orders_tree.item(selection[0], "values")
        order_id = int(values[0])
        if str(values[4]) != "Pending":
            messagebox.showwarning(
                "Order Is Not Pending",
                "Only orders still in the queue can be moved.",
                parent=self.root
            )
            return

        try:
            moved = self.manager.move_pending_order(order_id, direction)
        except ValueError as error:
            messagebox.showerror("Could Not Move Order", str(error), parent=self.root)
            return

        self._refresh_all(selected_order_id=order_id)
        if moved:
            destination = "earlier" if direction == -1 else "later"
            self.queue_feedback.config(
                text=f"Order #{order_id} moved {destination} in the pending queue."
            )
        else:
            boundary = "front" if direction == -1 else "back"
            self.queue_feedback.config(text=f"Order #{order_id} is already at the {boundary} of the queue.")

    def undo_last_processed(self):
        try:
            order = self.manager.undo_last_processed_order()
            self._refresh_all()
            messagebox.showinfo("Order Restored", f"Order #{order.order_id} was returned to the Queue.", parent=self.root)
        except IndexError as error:
            messagebox.showwarning("No Order History", str(error), parent=self.root)

    def delete_selected_pending_order(self):
        selection = self.orders_tree.selection()
        if not selection:
            messagebox.showwarning(
                "Select an Order",
                "Highlight a Pending order in the Orders table first.",
                parent=self.root
            )
            return

        values = self.orders_tree.item(selection[0], "values")
        order_id = int(values[0])
        status = str(values[4])
        if status != "Pending":
            messagebox.showwarning(
                "Order Is Not Pending",
                f"Order #{order_id} has status '{status}'. Only orders still in the Queue can be deleted here.",
                parent=self.root
            )
            return

        confirmed = messagebox.askyesno(
            "Delete Pending Order",
            f"Are you sure you want to permanently delete Order #{order_id} "
            "from the pending Queue and order records?",
            parent=self.root
        )
        if not confirmed:
            return

        try:
            deleted_order = self.manager.delete_pending_order(order_id)
        except ValueError as error:
            messagebox.showerror("Could Not Delete Order", str(error), parent=self.root)
            return

        self._refresh_all()
        messagebox.showinfo(
            "Order Deleted",
            f"Order #{deleted_order.order_id} was deleted from the pending Queue.",
            parent=self.root
        )

    def delete_selected_history_order(self):
        selection = self.history_tree.selection()
        if not selection:
            messagebox.showwarning(
                "Select an Order",
                "Highlight a completed order in the Order History stack first.",
                parent=self.root
            )
            return

        values = self.history_tree.item(selection[0], "values")
        order_id = int(values[0])

        confirmed = messagebox.askyesno(
            "Delete Completed Order",
            f"Are you sure you want to permanently delete Order #{order_id} "
            "from the history stack and order records?",
            parent=self.root
        )
        if not confirmed:
            return

        try:
            deleted_order = self.manager.delete_completed_order(order_id)
        except ValueError as error:
            messagebox.showerror("Could Not Delete Order", str(error), parent=self.root)
            return

        self._refresh_all()
        messagebox.showinfo(
            "Order Deleted",
            f"Order #{deleted_order.order_id} was deleted from order history.",
            parent=self.root
        )

    def search_display(self):
        term = self.search_var.get().strip()
        if not term:
            messagebox.showwarning("Search", "Enter an order ID or customer name.", parent=self.root)
            return
        matching_ids = {
            order.order_id for order in self.manager.search_orders(term)
        }
        results = [
            order for order in self._display_order_sequence()
            if order.order_id in matching_ids
        ]
        self._populate_orders(results)
        if not results:
            messagebox.showinfo("Search", "No matching orders were found.", parent=self.root)

    def clear_search(self):
        self.search_var.set("")
        self._populate_orders(self._display_order_sequence())

    def sort_display(self):
        self.search_var.set("")
        self.manager.sort_pending_orders_by_id()
        self._refresh_all()
        self.queue_feedback.config(
            text="Pending queue sorted by Order ID with insertion sort."
        )

    def _display_order_sequence(self):
        """Return pending orders in FIFO order, followed by non-pending records."""
        pending_orders = self.manager.pending_orders()
        pending_ids = {order.order_id for order in pending_orders}
        other_orders = [
            order for order in self.restaurant.orders
            if order.order_id not in pending_ids
        ]
        return pending_orders + other_orders

    def _populate_orders(self, orders, selected_order_id=None):
        queue_positions = {
            order.order_id: position
            for position, order in enumerate(self.manager.pending_orders(), start=1)
        }
        self._replace_tree(self.orders_tree, [
            (order.order_id, order.customer.name,
             self._format_order_items(order.items),
             f"${order.total():.2f}", order.status,
             queue_positions.get(order.order_id, "—"))
            for order in orders])
        if selected_order_id is not None and self.orders_tree.exists(str(selected_order_id)):
            self.orders_tree.selection_set(str(selected_order_id))
            self.orders_tree.focus(str(selected_order_id))
            self.orders_tree.see(str(selected_order_id))

    @staticmethod
    def _format_order_items(items):
        """Display repeated menu items as a compact quantity summary."""
        item_counts = {}
        for item in items:
            item_counts[item.name] = item_counts.get(item.name, 0) + 1
        return ", ".join(
            f"{name} x{count}" if count > 1 else name
            for name, count in item_counts.items()
        )

    def _populate_history(self):
        self._replace_tree(self.history_tree, [
            (order.order_id, order.customer.name, f"${order.total():.2f}", order.status)
            for order in self.manager.completed_orders()])

    def _refresh_all(self, selected_order_id=None):
        self._replace_tree(self.menu_tree, [
            (item.item_id, item.name, f"${item.price:.2f}") for item in self.restaurant.menu])
        self._replace_tree(self.customer_tree, [
            (customer.customer_id, customer.name, customer.phone) for customer in self.restaurant.customers])
        self.customer_combo["values"] = [
            f"{customer.customer_id} - {customer.name}" for customer in self.restaurant.customers]
        self.menu_combo["values"] = [
            f"{item.name} - ${item.price:.2f}" for item in self.restaurant.menu]
        if self.search_var.get().strip():
            matching_ids = {
                order.order_id for order in self.manager.search_orders(self.search_var.get())
            }
            visible_orders = [
                order for order in self._display_order_sequence()
                if order.order_id in matching_ids
            ]
        else:
            visible_orders = self._display_order_sequence()
        self._populate_orders(visible_orders, selected_order_id=selected_order_id)
        self._populate_history()
        self.queue_status.config(
            text=f"Pending: {self.manager.order_queue.size()} | Completed: {self.manager.order_history.size()}")

    @staticmethod
    def _replace_tree(tree, rows):
        for row in tree.get_children():
            tree.delete(row)
        for index, values in enumerate(rows):
            tree.insert(
                "", "end", iid=str(values[0]), values=values,
                tags=("evenrow" if index % 2 == 0 else "oddrow",)
            )


def run_app():
    root = tk.Tk()
    RestaurantApp(root)
    root.mainloop()


if __name__ == "__main__":
    run_app()
