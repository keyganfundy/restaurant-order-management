# Restaurant Order Management System

Python Data Structures Final Project

## Sprint 1
- Customer, MenuItem, Order, Restaurant, and RestaurantOrderManager classes
- Custom linked-node FIFO queue (`OrderQueue`)
- Custom linked-node LIFO stack (`OrderHistoryStack`)
- Programmer-written insertion sort by order ID
- Unit tests for models and data structures

## Sprint 2
- Tkinter GUI with Menu, Customers, Create Order, and Orders tabs
- Input validation for required text and prices
- Order creation, item selection/removal, totals, and order display

## Sprint 3
- Queue is connected to order submission and processing in the GUI
- Stack is connected to completed-order history
- Search by order ID or customer name
- Programmer-written insertion sort is available from the GUI
- Undo last processed order moves it from the Stack back to the Queue
- Queue/Stack contents are displayed without removing their items
- Expanded automated tests for Queue, Stack, searching, sorting, processing, and undo

## Run the application
```bash
python main.py
```

## Run unit tests
```bash
python -m unittest discover -s tests -v
```

The application stores data in memory for the current session. Closing the application clears the session.
