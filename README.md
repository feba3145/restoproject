# Restaurant Chatbot with Grok API

A simple e-commerce chatbot for restaurant ordering using Python and Grok API.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Get your Grok API key from X.AI and create a `.env` file:
```
GROK_API_KEY=your_actual_api_key_here
```

3. Run the chatbot:
```bash
python main.py
```

## Features

- View restaurant menu
- Add items to order
- Remove items from order
- Check current order and total
- Checkout and place order
- Natural language conversation with Grok AI

## Commands

- `menu` - Show the restaurant menu
- `add [item name]` - Add item to order
- `remove [item name]` - Remove item from order
- `my order` - Show current order
- `checkout` - Finalize and place order
- `quit` - Exit the chatbot