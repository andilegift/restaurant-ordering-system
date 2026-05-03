# 🍔 Restaurant Ordering System

A Python-based restaurant ordering system with menu selection, beverage options, and file-based order storage.

## ✨ Features

- **Interactive Menu System**: Browse burgers, pizzas, and beverages
- **Dynamic Pricing**: Calculate total based on quantity and selections
- **Order Management**: Save orders to text file with timestamps
- **Input Validation**: Handle invalid user inputs gracefully
- **Receipt Generation**: Create detailed order receipts
- **File Storage**: Persistent order history in `orders.txt`

## 📁 Project Structure

```
restaurant-ordering-system/
├── ordering_system.py     # Main application logic
├── orders.txt            # Order history (auto-generated)
├── README.md             # Documentation
└── requirements.txt      # Dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.6 or higher

### Installation
1. Clone the repository:
```bash
git clone https://github.com/YourUsername/restaurant-ordering-system.git
cd restaurant-ordering-system
```

2. Run the application:
```bash
python ordering_system.py
```

## 📋 Menu Options

### Burgers
- **Chicken Burger**: R35
- **Beef Burger**: R40  
- **Vegan Burger**: R45

### Pizzas
- **Small Pizza**: R25
- **Medium Pizza**: R50
- **Large Pizza**: R75

### Beverages
- **Cola**: R10
- **Juice**: R13
- **Coffee**: R16

## 🎮 How to Use

1. **Start the program**:
   ```
   $ python ordering_system.py
   ```

2. **Main Menu**:
   ```
   What would you like to order?
   MENU
   1) Burger
   2) Pizza
   3) Quit
   ```

3. **Select an item**:
   - Choose 1 for burgers (then select flavor)
   - Choose 2 for pizzas (then select size)
   - Choose 3 to exit

4. **Add beverage**:
   - Yes/No option for drinks
   - Choose from available beverages

5. **Specify quantity**:
   - Enter number of items needed

6. **View receipt**:
   - Order summary displays on screen
   - Detailed receipt saved to `orders.txt`

## 📊 Example Output

### Screen Output:
```
You have ordered the following items:

- 2 x Chicken Burger R35
- 2 x Cola R10 Total Amount = R90

Your order will be delivered soon, Have a great day and enjoy your meal!
```

### File Output (orders.txt):
```
2024-01-15 14:30:22
You have ordered the following items:
- 2 x Chicken Burger R35
- 2 x Cola R10  Total Amount = R90

Your order will be delivered soon, Have a great day and enjoy your meal!
```

## 🔧 Code Structure

### Main Functions

```python
def Ordering_system():
    # Main ordering logic
    # 1. Display menu
    # 2. Get user selection
    # 3. Calculate pricing
    # 4. Save to file
    # 5. Display receipt
```

### File Operations
- **Append Mode**: New orders added without overwriting
- **Structured Format**: Readable order format
- **Persistent Storage**: Order history maintained

## 🛠️ Development

### Running Tests
```bash
# Test basic functionality
python -c "import ordering_system; ordering_system.Ordering_system()"
```

### File Path Configuration
The current file path is hardcoded:
```python
file = open('C:/Users/user/Desktop/orders.txt', 'a')
```

**To modify the save location**, change this line to your preferred path.

### Enhancements Made
- **Error Handling**: Invalid input validation
- **User Experience**: Clear menu prompts
- **Data Persistence**: File-based storage
- **Modular Design**: Separate logic blocks

## 📈 Future Enhancements

Potential improvements:
1. **GUI Interface**: Tkinter or PyQt interface
2. **Database Integration**: SQLite for order management
3. **Admin Panel**: View order history and statistics
4. **Payment Integration**: Simulate payment processing
5. **Email Receipts**: Send receipts via email
6. **Inventory Management**: Track stock levels
7. **Multiple Orders**: Support for order queues
8. **Discount System**: Promotional codes and discounts

## 🧪 Testing Scenarios

Test the system with:
1. **Valid orders**: All menu combinations
2. **Invalid inputs**: Wrong menu numbers
3. **Edge cases**: Zero quantity, maximum quantity
4. **File operations**: Check `orders.txt` creation

## Developer

[**Andile Gift Shabalala**](https://www.linkedin.com/in/andile-gift-shabalala-2345bb313/)
