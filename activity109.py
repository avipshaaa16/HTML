#import tkinter for GUI and ttk for improved widgets
import tkinter as tk
from tkinter import ttk, messagebox

#define the RestaurantOrderManagementApp class
class RestaurantOrderManagementApp:
    #initialize the application
    def __init__(self, root):
        self.root = root #the main window of the app
        self.root.title("Restaurant Order Management System")#set the title of window

        #A dictionary to store the menu items and their prices
        self.menu_items = {
            "Burger": 5,
            "Pizza": 8,
            "Pasta": 7,
            "Salad": 4,
            "Soda": 2,
        }

        self.exchange_rate = 82 #exchange rate for currency conversion

        self.setup_background(root)
        #set up the background image

        #create a frame to hold the widgets
        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER) 

        #heading label
        ttk.Label(
            frame,
            text="Restaurant Order Management",
            font=("Arial", 20, "bold")
         ).grid(row=0, columnspan=3, padx=10, pady=10)

        self.menu_labels = {}  #to store the references to menu item labels
        self.menu_quantities = {} #to store the references to quantity entry widgets

        #create labels and entry widgets for each menu item
        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(
                frame,
                text=f"{item} (${price}):",
                font=("Arial", 12)
            )
            label.grid(row=i, column=0, padx=10, pady=5)
            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry

        #currency selection
        self.currency_var = tk.StringVar()
        ttk.Label(
            frame,
            text="Currency:",
            font=("Arial", 12)
        ).grid(
            row=len(self.menu_items) + 1, column=0, padx=10, pady=5
        )

        #dropdown for currency selection
        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            state="readonly",
            width=18,
            values=["USD", "NPR"]
        )
        currency_dropdown.grid(
            row=len(self.menu_items) + 1, column=1, padx=10, pady=5
        )
        currency_dropdown.current(0)  #set default currency
        self.currency_var.trace("w", self.update_menu_prices)

        #button to place the order
        order_button = ttk.Button(
            frame,
            text="Place Order",
            command=self.place_order
        )
        order_button.grid(
            row=len(self.menu_items) + 2, columnspan=3,
            padx=10,
            pady=10
        )

    #method to set up the background image
    def setup_background(self, root):
        bg_width, bg_height = 800, 600
        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack()

