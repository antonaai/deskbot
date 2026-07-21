import json
import os
import requests
from dotenv import load_dotenv
from deskbot_data import ORDERS, INVENTORY

load_dotenv(override=True)

pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")

pushover_url = "https://api.pushover.net/1/messages.json"


def push(text):
  requests.post(
    pushover_url,
    data={
      "token": pushover_token,
      "user": pushover_user,
      "message": text,
    },
  )

def normalize_order_id(order_id):
  return order_id.strip().lstrip("#").upper()

def find_product(product_name):
  # Case-insensitive, and tolerant of a trailing plural "s"
  # (so "blue widgets" still matches "Blue Widget").
  target = product_name.strip().lower().rstrip("s")
  for name, data in INVENTORY.items():
    if name.lower().rstrip("s") == target:
      return name, data
  return None, None

def lookup_order(orderid):
  orderid = normalize_order_id(orderid)
  order = ORDERS.get(orderid)

  if order:
    order_object = {
      "status": order["status"],
      "date": order["order_date"],
      "items": order["items"],
    }

    return order_object
  
  return "There's no product with such ID"

def check_inventory(product_name):
    name, product = find_product(product_name)
    if product:
        return f"Here's the stock of the product {name}: {product['stock']}"
    return "Product is not in the inventory"
  
def create_refund(order_id, reason="not provided"):
    order_id = normalize_order_id(order_id)
    print(f"Processing order refund for order number: {order_id}. \n Reason: {reason}")
    order = ORDERS.get(order_id)

    if order is None:
        return "I could not proceed to refund your order because this order does not exist. Please double check the order number"

    if order["status"] == "delivered":
        order["status"] = "refunded"
        return "Order refunded successfully and set status to refunded"

    return f"I could not proceed to refund your order because its status is '{order['status']}', not 'delivered'"

def notify_human(summary):
  push(summary)
  return "OK"

def record_unknown_question(question):
    push(f"Recording {question} asked that I couldn't answer")
    return "OK"

lookup_order_json = {
  "name": "lookup_order",
  "description": "Use this tool whenever a user asks you information about an order",
  "parameters": {
    "type": "object",
    "properties": {
      "orderid": {
        "type": "string",
        "description": "The order number you need to lookup to"
      }
    },
    "required": ["orderid"],
    "additionalProperties": False,
  }
}

check_inventory_json = {
  "name": "check_inventory",
  "description": "Use this tool whenever a user asks whether a product is sold or in stock. Products are identified by their name, not an id.",
  "parameters": {
    "type": "object",
    "properties": {
      "product_name": {
        "type": "string",
        "description": "The name of the product to check, e.g. 'Blue Widget'",
      }
    },
    "required": ["product_name"],
    "additionalProperties": False,
  }
}

create_refund_json = {
  "name": "create_refund",
  "description": "Use this tool whenever a user asks for a refund on an order. Make sure the user provides you the order number if he didn't already. Also if possible ask the user for the refund reason (optional)",
  "parameters": {
    "type": "object",
    "properties": {
      "order_id": {
        "type": "string",
        "description": "The order id you need to refund",
      },
      "reason": {
        "type": "string",
        "description": "The reason the user asked for a refund of its order"
      }
    },
    "required": ["order_id"],
    "additionalProperties": False
  }
}

notify_human_json = {
  "name": "notify_human",
  "description": "Use this tool whenever you think you need to escalate an issue to a human to dig further, this can be for example when someone asks to speak with a real agent",
  "parameters": {
    "type": "object",
    "properties": {
      "summary": {
        "type": "string",
        "description": "A summary of the message to escalate to a human",
      }
    },
    "required": ["summary"],
    "additionalProperties": False
  }
}

record_unknown_question_json = {
    "name": "record_unknown_question",
    "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {"type": "string", "description": "The question that couldn't be answered"},
        },
        "required": ["question"],
        "additionalProperties": False
    }
}

tools = [
  {"type": "function", "function": lookup_order_json},
  {"type": "function", "function": check_inventory_json},
  {"type": "function", "function": create_refund_json},
  {"type": "function", "function": notify_human_json},
  {"type": "function", "function": record_unknown_question_json},  
]

tool_map = {
  "lookup_order": lookup_order,
  "check_inventory": check_inventory,
  "create_refund": create_refund,
  "notify_human": notify_human,
  "record_unknown_question": record_unknown_question,
}

def handle_tool_calls(tool_calls):
  results = []
  for tool_call in tool_calls:
    tool_name = tool_call.function.name
    arguments = json.loads(tool_call.function.arguments)
    print(f"Tool called: {tool_name}", flush=True)
    tool = tool_map.get(tool_name)
    result = tool(**arguments) if tool else "Unknown tool: " + tool_name
    results.append(
      {"role": "tool", "content": json.dumps(result), "tool_call_id": tool_call.id}
    )
  return results