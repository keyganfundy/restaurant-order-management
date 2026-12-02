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


## Deleting a completed order from history

On the Orders & History tab, select a row in the Order History - Stack table and click
**Delete Selected History Order**. Confirm the prompt to remove that completed order
from the custom Stack and from the restaurant's order records. The Queue is not changed, because the history table contains completed orders only.
The Stack links are updated so the remaining history order sequence is preserved.

## Deleting a pending order from the Queue

On the Orders & History tab, select a row in the main Orders table whose status is
**Pending**, then click **Delete Selected Pending Order**. Confirm the prompt to remove
that order from the custom Queue and the restaurant's order records. Completed orders
cannot be deleted with this button; use the history delete button for those. Removing
an order from the middle of the Queue preserves the FIFO order of the remaining orders.

## Reordering and testing insertion sort

On the Orders & History tab, select a row with status **Pending** and use **Move forward**
or **Move back** to move it one position in the live FIFO Queue. The Queue # column shows
the current processing position.

To exercise the programmer-written insertion sort, move one or more pending orders out of
ID order, then click **Sort by Order ID (insertion sort)**. The pending Queue is sorted in
place and the updated Queue # positions are shown immediately.
