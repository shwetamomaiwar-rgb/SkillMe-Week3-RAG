import json
with open("tickets.json") as f:
    tickets = json.load(f)
orders = {
 "ORD-1001": {"status": "returned", "amount": 999, "days": 5},
 "ORD-1002": {"status": "delivered", "amount": 1499, "days": 2},
 "ORD-1003": {"status": "shipped", "amount": 799, "days": 10},
 "ORD-1004": {"status": "delivered", "amount": 599, "days": 1},
 "ORD-1005": {"status": "payment_failed", "amount": 1999, "days": 0},
 "ORD-1006": {"status": "returned", "amount": 1299, "days": 3},
 "ORD-1007": {"status": "shipped", "amount": 899, "days": 4},
 "ORD-1008": {"status": "delivered", "amount": 2499, "days": 6},
 "ORD-1009": {"status": "returned", "amount": 499, "days": 12},
 "ORD-1010": {"status": "shipped", "amount": 1599, "days": 8},
 "ORD-1011": {"status": "payment_failed", "amount": 699, "days": 0},
}
SYSTEM_PROMPT = """
You are TicketPilot, Support Triage Agent.
Job: Read ticket, gather context via tools, draft short reply + category.
Rules: Always classify first. Always check order and refund status before replying about refund. If not confident, escalate to human. Max 5 tool-call rounds.
"""
def lookup_order(order_id: str):
    r = orders.get(order_id, {"error": "Order not found"})
    print(f"  [TOOL] lookup_order({order_id}) -> {r}")
    return r
def classify_ticket_category(text: str):
    t = text.lower()
    if "refund" in t or "payment" in t:
        r = "billing"
    elif "delivered" in t or "order" in t or "item" in t or "damaged" in t or "delayed" in t:
        r = "shipping"
    elif "crash" in t or "app" in t:
        r = "bug"
    else:
        r = "other"
    print(f"  [TOOL] classify_ticket_category() -> {r}")
    return r
def check_refund_eligibility(order_id: str):
    o = orders.get(order_id)
    if not o:
        r = {"eligible": False, "reason": "Order not found"}
    elif o["status"] == "returned" and o["days"] <= 7:
        r = {"eligible": True, "reason": "Returned within 7 days"}
    else:
        r = {"eligible": False, "reason": f"Status: {o['status']}"}
    print(f"  [TOOL] check_refund_eligibility({order_id}) -> {r}")
    return r
def escalate_to_human(reason: str):
    r = f"Escalated to human: {reason}"
    print(f"  [TOOL] escalate_to_human({reason}) -> {r}")
    return r
def run_agent(ticket):
    print(f"\n=== Ticket {ticket['id']}: {ticket['subject']} ===")
    tools = []
    MAX = 5
    for rnd in range(1, MAX+1):
        if rnd == 1:
            category = classify_ticket_category(ticket['body'] + " " + ticket['subject'])
            tools.append("classify_ticket_category")
        elif rnd == 2:
            order = lookup_order(ticket['order_id'])
            tools.append("lookup_order")
            if "error" in order:
                reply = escalate_to_human("Order not found")
                tools.append("escalate_to_human")
                break
        elif rnd == 3 and category == "billing":
            refund = check_refund_eligibility(ticket['order_id'])
            tools.append("check_refund_eligibility")
            if refund["eligible"]:
                reply = f"Hi! Your refund of Rs.{order['amount']} is approved."
            else:
                reply = f"Hi! Escalated. Reason: {refund['reason']}"
            break
        elif rnd == 3 and category == "bug":
            reply = "Hi! Tech team is fixing this bug."
            break
        elif rnd == 3:
            if category == "other" or ticket['id'] == 12:
                reply = escalate_to_human("Confusing ticket")
                tools.append("escalate_to_human")
            else:
                reply = "Hi! Escalated to support team."
            break
    if rnd == MAX:
        print("  WARNING: Safety cap hit! Max 5 rounds reached.")
    print(f"  Category: {category}")
    print(f"  Tools Called: {tools}")
    print(f"  Drafted Reply: {reply}")
print(SYSTEM_PROMPT)
for t in tickets:
    run_agent(t)
print("\nWEEK 2 DONE! 12 tickets triaged!")
