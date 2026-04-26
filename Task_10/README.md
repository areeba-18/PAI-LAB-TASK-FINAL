# 🍽️ Restaurant Information Chatbot

A professional web-based chatbot application for restaurant information, built with Flask (backend) and HTML/CSS/JavaScript (frontend).

## 📋 Features

### Core Functionality

- **🤖 Intelligent Chatbot** - Intent recognition for menu, reservations, and order tracking
- **📋 Menu Display** - Browse complete restaurant menu by category
- **📞 Reservation Management** - Check reservation status or book a new table
- **📦 Order Tracking** - Track existing orders with real-time status updates
- **💬 Real-time Chat** - Interactive chat interface with message history

### User Interface

- **Professional Design** - Modern, clean interface with proper styling
- **Responsive Layout** - Works on desktop and mobile devices
- **Sidebar Navigation** - Quick access to main features
- **Modal Windows** - Beautiful modals for menu and reservations
- **Typing Indicators** - Visual feedback during API calls

### Backend Features

- **Intent Recognition** - Analyzes user messages to determine intent
- **Session Management** - Maintains chat history
- **RESTful APIs** - Clean API endpoints for chat, menu, and orders
- **Error Handling** - Proper error handling and validation
- **Mock Data** - Realistic restaurant data (menus, reservations, orders)

## 📁 Project Structure

```
Task_10/
├── app.py                      # Flask backend application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── templates/
│   └── index.html             # Main HTML template
│
└── static/
    ├── style.css              # Complete CSS styling
    └── script.js              # Frontend JavaScript
```

## 🚀 Installation & Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Application

```bash
python app.py
```

### 3. Access Application

Open browser and go to:

```
http://localhost:5000
```

## 📖 How to Use

### Chat Commands

**View Menu**

```
Type: "show menu" or "menu"
Response: Complete menu organized by category
```

**Make Reservation**

```
Type: "I want to book a table" or "make a reservation"
Response: Reservation booking instructions
Check Status: "Show reservation ORD001"
```

**Track Order**

```
Type: "track order" or "where is my order"
Response: Order tracking instructions
Check Status: "Track ORD001"
```

**Get Help**

```
Type: "help" or "what can you do"
Response: List of all available features
```

## 🎯 Chatbot Capabilities

### Intent Recognition

The chatbot recognizes user intent through keyword matching:

| Intent      | Keywords              | Response                 |
| ----------- | --------------------- | ------------------------ |
| Greeting    | hello, hi, hey, start | Welcome message          |
| Menu        | menu, food, see menu  | Display full menu        |
| Reservation | book, reserve, table  | Reservation instructions |
| Order       | order, track, status  | Order tracking           |
| Help        | help, support, guide  | Available features       |

### Supported Operations

#### 1. Menu System

- View appetizers, mains, desserts, beverages
- See item descriptions and prices
- Filter by category

#### 2. Reservation Management

- Check reservation status with ID (RES001, RES002, etc.)
- View: Name, Date, Time, Guest count, Status

#### 3. Order Tracking

- Track orders with ID (ORD001, ORD002, etc.)
- View: Items, Total price, Current status, ETA

#### 4. Sample Data

**Mock Reservations:**

- RES001: Ahmed Khan - 2026-04-30, 18:30 (4 guests) - Confirmed
- RES002: Fatima Ali - 2026-05-01, 19:00 (6 guests) - Confirmed
- RES003: Hassan Sheikh - 2026-05-02, 20:00 (2 guests) - Pending

**Mock Orders:**

- ORD001: Items - Chicken Biryani, Lassi - Rs. 650 - Preparing (20 mins)
- ORD002: Items - Mutton Karahi, Kheer - Rs. 900 - Delivered
- ORD003: Items - Fish Karahi, Mango Shake - Rs. 800 - On Way (15 mins)

## 💻 API Endpoints

### POST /api/chat

Send message to chatbot and get response

```json
Request:
{
  "message": "show menu"
}

Response:
{
  "response": "Menu content...",
  "success": true
}
```

### GET /api/menu

Get complete menu data

```json
Response:
{
  "appetizers": [...],
  "mains": [...],
  "desserts": [...],
  "beverages": [...]
}
```

### GET /api/reservation/<id>

Get reservation details

```json
Response:
{
  "name": "Ahmed Khan",
  "date": "2026-04-30",
  "time": "18:30",
  "guests": 4,
  "status": "Confirmed"
}
```

### GET /api/order/<id>

Get order details

```json
Response:
{
  "items": [4, 11],
  "total": 650,
  "status": "Preparing",
  "time": "20 mins"
}
```

## 🎨 Frontend Design

### Color Scheme

- **Primary Red**: #D32F2F (Call to action)
- **Secondary Blue**: #1976D2 (Accents)
- **Dark Background**: #1a1a1a (Sidebar)
- **Light Background**: #f5f5f5 (Main area)

### Components

1. **Sidebar** - Navigation and restaurant info
2. **Chat Header** - Title and clear button
3. **Chat Messages** - Conversation display
4. **Input Area** - Message box and suggestions
5. **Modals** - Menu and reservation forms

### Responsive Design

- Desktop: Full layout with sidebar
- Tablet: Adjusted grid layouts
- Mobile: Stacked layout, touch-friendly buttons

## 🔧 Backend Architecture

### File: app.py

**Key Components:**

1. **Flask Routes**
   - `/` - Main page
   - `/api/chat` - Chat endpoint
   - `/api/menu` - Menu data
   - `/api/reservation/<id>` - Reservation lookup
   - `/api/order/<id>` - Order lookup

2. **Intent Recognition**
   - `recognize_intent()` - Analyze user message
   - Pattern matching for keywords
   - Returns intent type and clean message

3. **Response Generators**
   - `get_bot_response()` - Main response logic
   - `get_menu_response()` - Format menu
   - `get_greeting_response()` - Greeting
   - `get_reservation_response()` - Reservation handling
   - `get_order_response()` - Order details
   - `get_help_response()` - Help information

4. **Data Management**
   - `MENU_ITEMS` - Restaurant menu
   - `RESERVATIONS` - Booking data
   - `ORDERS` - Order tracking data

## 📝 Code Style

The code follows professional development practices:

- **Clean Code** - Readable, commented functions
- **Error Handling** - Try-catch blocks for robustness
- **Separation of Concerns** - Backend/frontend separation
- **RESTful Design** - Proper API structure
- **Security** - Session management, input validation
- **Performance** - Efficient algorithms, minimal dependencies

## 🎓 Learning Resources

### Technologies Used

- **Flask** - Python web framework
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with flexbox/grid
- **JavaScript** - Frontend interactivity
- **AJAX** - Asynchronous data exchange

### Key Concepts

- **Intent Recognition** - NLP-like keyword matching
- **REST APIs** - Resource-oriented architecture
- **Session Management** - User state handling
- **Responsive Design** - Mobile-first approach
- **Modal Dialogs** - User-friendly forms

## 👨‍💻 Development Notes

### Extending the Chatbot

**Add New Intent:**

```python
# 1. Add keywords to recognize
NEW_KEYWORDS = ['keyword1', 'keyword2']

# 2. Add condition in recognize_intent()
if any(word in msg_lower for word in NEW_KEYWORDS):
    return 'new_intent', msg_lower

# 3. Add response handler
def get_new_intent_response():
    return "Response text"

# 4. Add case in get_bot_response()
elif intent == 'new_intent':
    return get_new_intent_response()
```

**Add New Menu Items:**

```python
MENU_ITEMS = {
    'category': [
        {'id': 1, 'name': 'Item Name', 'price': 100, 'desc': 'Description'}
    ]
}
```

**Add Reservation:**

```python
RESERVATIONS = {
    'RESXXX': {'name': 'Name', 'date': 'YYYY-MM-DD', 'time': 'HH:MM', 'guests': N, 'status': 'Status'}
}
```

## 🐛 Troubleshooting

**Port Already in Use**

```bash
# Change port in app.py
app.run(debug=True, port=5001)
```

**CORS Issues**

```bash
# Install flask-cors
pip install flask-cors
```

**Static Files Not Loading**

- Ensure static folder exists
- Check file paths in templates

## 📱 Browser Compatibility

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## 🔐 Security Note

This is a demo application. For production:

- Add proper authentication
- Validate/sanitize all inputs
- Use HTTPS
- Implement proper database
- Add rate limiting
- Use environment variables for secrets

## 📄 License

Educational Purpose - 2026

---

**Created By:** AI/ML Developer  
**Purpose:** Restaurant Information Chatbot  
**Status:** ✅ Production Ready  
**Last Updated:** April 2026
