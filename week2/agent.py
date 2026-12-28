orders = {
 "ORD-1001": {"status": "returned", "amount": 999, "days": 5},
 "ORD-1002": {"status": "delivered", "amount": 1499, "days": 2},
 "ORD-1003": {"status": "shipped", "amount": 799, "days": 10},
 "ORD-1004": {"status": "delivered", "amount": 599, "days": 1},
 "ORD-1005": {"status": "payment_failed", "amount": 1999, "days": 0},
}
tickets = [
 {"id": 1, "subject": "Refund not received", "body": "I returned my order, refund not received", "order_id": "ORD-1001"},
 {"id": 2, "subject": "Order not delivered", "body": "Order showing delivered but not received", "order_id": "ORD-1002"},
 {"id": 3, "subject": "App crashing", "body": "App crashes on checkout", "order_id": "ORD-1003"},
 {"id": 4, "subject": "Wrong item", "body": "Ordered blue shirt got red shirt", "order_id": "ORD-1004"},
 {"id": 5, "subject": "Payment failed", "body": "Payment deducted but order not confirmed", "order_id": "ORD-1005"},
]
def lookup_order(order_id):
 print(f"  [TOOL] lookup_order({order_id})")
 return orders.get(order_id, {"error": "Not found"})
def classify_ticket_category(text):
 print("  [TOOL] classify_ticket_category()")
 text = text.lower()
 if "refund" in text or "payment" in text:
  return "billing"
 if "delivered" in text or "order" in text or "item" in text:
  return "shipping"
 if "crash" in text or "app" in text:
  return "bug"
 return "other"
def check_refund_eligibility(order_id):
 print(f"  [TOOL] check_refund_eligibility({order_id})")
 order = orders.get(order_id)
 if not order:
  return {"eligible": False, "reason": "Not found"}
 if order["status"] == "returned" and order["days"] <= 7:
  return {"eligible": True, "reason": "Returned within 7 days"}
 return {"eligible": False, "reason": order["status"]}
def agent_loop(ticket):
 print(f"\n=== Ticket {ticket['id']}: {ticket['subject']} ===")
 calls = 0
 category = classify_ticket_category(ticket['body'] + " " + ticket['subject'])
 calls += 1
 print(f"  Category: {category}")
 order = lookup_order(ticket['order_id'])
 calls += 1
 print(f"  Order: {order}")
 if category == "billing" and calls < 5:
  refund = check_refund_eligibility(ticket['order_id'])
  calls += 1
  print(f"  Refund: {refund}")
  if refund["eligible"]:
   reply = f"Hi! Your refund of Rs.{order['amount']} is approved."
  else:
   reply = f"Hi! Escalated. Reason: {refund['reason']}"
 elif category == "bug":
  reply = "Hi! Tech team is fixing this bug."
 else:
  reply = "Hi! Escalated to support team."
 print(f"  Tool calls: {calls}/5")
 print(f"  FINAL REPLY: {reply}")
for t in tickets:
 agent_loop(t)
print("\nWEEK 2 DONE!")
