from flask import Flask, render_template, request, jsonify, session
from datetime import datetime, timedelta
import json
import re
from functools import wraps

app = Flask(__name__)
app.secret_key = "rest_bot_secret_2026"

# Restaurant Data
MENU_ITEMS = {
    "appetizers": [
        {
            "id": 1,
            "name": "Chicken Tikka",
            "price": 350,
            "desc": "Grilled chicken marinated in yogurt",
        },
        {
            "id": 2,
            "name": "Samosa",
            "price": 80,
            "desc": "Crispy pastry with potato filling",
        },
        {
            "id": 3,
            "name": "Biryani Rolls",
            "price": 120,
            "desc": "Rolled biryani with spices",
        },
    ],
    "mains": [
        {
            "id": 4,
            "name": "Chicken Biryani",
            "price": 550,
            "desc": "Fragrant rice with tender chicken",
        },
        {
            "id": 5,
            "name": "Mutton Karahi",
            "price": 750,
            "desc": "Spicy mutton cooked in traditional style",
        },
        {
            "id": 6,
            "name": "Fish Karahi",
            "price": 650,
            "desc": "Fresh fish with special spices",
        },
        {
            "id": 7,
            "name": "Chicken Nihari",
            "price": 450,
            "desc": "Slow cooked chicken with rich gravy",
        },
    ],
    "desserts": [
        {"id": 8, "name": "Kheer", "price": 150, "desc": "Traditional rice pudding"},
        {
            "id": 9,
            "name": "Gulab Jamun",
            "price": 120,
            "desc": "Sweet dough balls in syrup",
        },
        {
            "id": 10,
            "name": "Falooda",
            "price": 200,
            "desc": "Mix of ice cream and vermicelli",
        },
    ],
    "beverages": [
        {"id": 11, "name": "Lassi", "price": 100, "desc": "Traditional yogurt drink"},
        {
            "id": 12,
            "name": "Mango Shake",
            "price": 150,
            "desc": "Fresh mango milk shake",
        },
        {"id": 13, "name": "Chai", "price": 50, "desc": "Traditional Pakistani tea"},
    ],
}

# Mock data for reservations and orders
RESERVATIONS = {
    "RES001": {
        "name": "Ahmed Khan",
        "date": "2026-04-30",
        "time": "18:30",
        "guests": 4,
        "status": "Confirmed",
    },
    "RES002": {
        "name": "Fatima Ali",
        "date": "2026-05-01",
        "time": "19:00",
        "guests": 6,
        "status": "Confirmed",
    },
    "RES003": {
        "name": "Hassan Sheikh",
        "date": "2026-05-02",
        "time": "20:00",
        "guests": 2,
        "status": "Pending",
    },
}

ORDERS = {
    "ORD001": {
        "items": [4, 11],
        "total": 650,
        "status": "Preparing",
        "time": "20 mins",
    },
    "ORD002": {
        "items": [5, 8],
        "total": 900,
        "status": "Delivered",
        "time": "Delivered",
    },
    "ORD003": {"items": [6, 12], "total": 800, "status": "On Way", "time": "15 mins"},
}

# Chatbot responses
GREETINGS = ["hello", "hi", "helo", "hey", "assalam", "aoa", "start"]
MENU_KEYWORDS = [
    "menu",
    "food",
    "dish",
    "what do you have",
    "see menu",
    "options",
    "appetizer",
    "main",
    "dessert",
    "beverage",
]
RESERVATION_KEYWORDS = [
    "reserv",
    "booking",
    "table",
    "book table",
    "reserve table",
    "book for",
]
ORDER_KEYWORDS = ["order", "track order", "status", "where is"]
HELP_KEYWORDS = ["help", "support", "what can you do", "assistance", "guide"]


def recognize_intent(msg):
    """Recognize user intent from message"""
    msg_lower = msg.lower().strip()

    # Check for greeting
    if any(word in msg_lower for word in GREETINGS):
        return "greeting", msg_lower

    # Check for menu request
    if any(word in msg_lower for word in MENU_KEYWORDS):
        return "menu", msg_lower

    # Check for reservation
    if any(word in msg_lower for word in RESERVATION_KEYWORDS):
        return "reservation", msg_lower

    # Check for order tracking
    if any(word in msg_lower for word in ORDER_KEYWORDS):
        return "order", msg_lower

    # Check for help
    if any(word in msg_lower for word in HELP_KEYWORDS):
        return "help", msg_lower

    return "unknown", msg_lower


def get_menu_response():
    """Return menu formatted response"""
    response = "📋 **Our Menu:**\n\n"

    for category, items in MENU_ITEMS.items():
        response += f"🍽️ **{category.upper()}**\n"
        for item in items:
            response += f"  • {item['name']} - Rs.{item['price']}\n"
        response += "\n"

    response += "💬 Type 'order' or item name to place an order!"
    return response


def get_greeting_response():
    """Return greeting response"""
    greetings = [
        "Assalam-o-Alaikum! 👋 Welcome to Taste Palace Restaurant. How can I help you today?",
        "Hello! Welcome to our restaurant. 🍽️ What would you like to know?",
        "Hi there! 😊 Type 'menu' to see our dishes, or 'reservation' to book a table!",
    ]
    return greetings[0]


def get_help_response():
    """Return help response"""
    help_text = """
    🤖 **Here's what I can help you with:**
    
    📋 **View Menu** - Type 'menu' or 'show menu'
    📞 **Reservations** - Type 'reservation' or 'book table'
    📦 **Track Order** - Type 'order' or your order ID (ORD001, ORD002, etc)
    ❓ **Help** - Type 'help'
    
    Example orders to track: ORD001, ORD002, ORD003
    Example reservations: RES001, RES002, RES003
    """
    return help_text.strip()


def get_reservation_response(msg):
    """Handle reservation requests"""
    # Check if user is querying existing reservation
    res_match = re.search(r"(RES\d{3})", msg.upper())
    if res_match:
        res_id = res_match.group(1)
        if res_id in RESERVATIONS:
            res = RESERVATIONS[res_id]
            return f"""
✅ **Reservation Found!**
📌 ID: {res_id}
👤 Name: {res['name']}
📅 Date: {res['date']}
⏰ Time: {res['time']}
👥 Guests: {res['guests']}
🔔 Status: {res['status']}

Ready to add to order or need anything else?
            """.strip()
        else:
            return f"❌ Reservation '{res_id}' not found. Please check the ID and try again."

    return """
📞 **Make a Reservation**

To book a table, please provide:
• Your name
• Preferred date (YYYY-MM-DD)
• Time (HH:MM)
• Number of guests

Example: "Book for Ahmed Khan on 2026-05-10 at 19:00 for 4 guests"

Or check existing reservation with ID (RES001, RES002, etc)
    """.strip()


def get_order_response(msg):
    """Handle order tracking"""
    # Check if user is querying existing order
    order_match = re.search(r"(ORD\d{3})", msg.upper())
    if order_match:
        order_id = order_match.group(1)
        if order_id in ORDERS:
            order = ORDERS[order_id]
            items_names = [
                next(
                    (
                        item["name"]
                        for cat_items in MENU_ITEMS.values()
                        for item in cat_items
                        if item["id"] in order["items"]
                    ),
                    "Unknown",
                )
            ]
            return f"""
✅ **Order Found!**
📌 Order ID: {order_id}
🍲 Items: {', '.join([next((item['name'] for cat_items in MENU_ITEMS.values() for item in cat_items if item['id'] == iid), 'Unknown') for iid in order['items']])}
💰 Total: Rs.{order['total']}
🚚 Status: {order['status']}
⏱️ ETA: {order['time']}

Anything else I can help with?
            """.strip()
        else:
            return (
                f"❌ Order '{order_id}' not found. Please check the ID and try again."
            )

    return """
📦 **Track Your Order**

Enter your order ID to track:
• ORD001
• ORD002
• ORD003

Or place a new order by typing 'menu' first!
    """.strip()


def get_bot_response(user_msg):
    """Main chatbot response generator"""
    intent, msg_clean = recognize_intent(user_msg)

    if intent == "greeting":
        return get_greeting_response()
    elif intent == "menu":
        return get_menu_response()
    elif intent == "reservation":
        return get_reservation_response(msg_clean)
    elif intent == "order":
        return get_order_response(msg_clean)
    elif intent == "help":
        return get_help_response()
    else:
        return """
❓ I didn't understand that. Here are some things I can help with:
• Type 'menu' to view our dishes
• Type 'reservation' to book a table
• Type 'order' to track your order
• Type 'help' for more options
        """.strip()


@app.route("/")
def index():
    """Main chatbot page"""
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    """API endpoint for chat"""
    try:
        data = request.get_json()
        user_msg = data.get("message", "").strip()

        if not user_msg:
            return jsonify({"error": "Empty message"}), 400

        # Get bot response
        bot_response = get_bot_response(user_msg)

        # Store in session
        if "messages" not in session:
            session["messages"] = []

        session["messages"].append(
            {"type": "user", "text": user_msg, "time": datetime.now().strftime("%H:%M")}
        )
        session["messages"].append(
            {
                "type": "bot",
                "text": bot_response,
                "time": datetime.now().strftime("%H:%M"),
            }
        )
        session.modified = True

        return jsonify({"response": bot_response, "success": True})

    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({"error": "Something went wrong"}), 500


@app.route("/api/menu", methods=["GET"])
def get_menu():
    """Get menu data"""
    return jsonify(MENU_ITEMS)


@app.route("/api/reservation/<res_id>", methods=["GET"])
def get_reservation(res_id):
    """Get reservation details"""
    if res_id in RESERVATIONS:
        return jsonify({"success": True, "data": RESERVATIONS[res_id]})
    return jsonify({"success": False, "error": "Reservation not found"}), 404


@app.route("/api/order/<order_id>", methods=["GET"])
def get_order(order_id):
    """Get order details"""
    if order_id in ORDERS:
        return jsonify({"success": True, "data": ORDERS[order_id]})
    return jsonify({"success": False, "error": "Order not found"}), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000, host="0.0.0.0")
