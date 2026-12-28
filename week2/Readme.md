# Week 2 - Multi-Tool Triage Agent

## Tools
- lookup_order(order_id)
- classify_ticket_category(text)
- check_refund_eligibility(order_id)

## Agent Loop
1. Classify ticket
2. Lookup order
3. If billing -> check refund
4. Max 5 tool calls (safety cap)
5. Final reply

## How to Run
!wget -q https://raw.githubusercontent.com/shwetamomaiwar-rgb/SkillMe-Week3-RAG/main/week2/agent.py
!python agent.py

## Output
All 5 tickets triaged successfully.
# Week 2 - Multi-Tool Triage Agent (TicketPilot)

## Toolset
- `lookup_order(order_id)` - Get order status, amount
- `classify_ticket_category(text)` - Returns billing / shipping / bug / other using keyword rules
- `check_refund_eligibility(order_id)` - Checks if returned within 7 days
- `escalate_to_human(reason)` - Stretch goal, for low-confidence tickets

## System Prompt
Agent reads ticket, gathers context via tools, then drafts short reply + category. Rule: Always check order and refund status before replying about a refund.

## Multi-Round Loop
Loop keeps calling tools until final reply is ready. Safety cap: Max 5 tool-call rounds. If cap hit, logs WARNING and stops. Tested with Ticket 12 (confusing ticket).

## Fix (Step 7)
Before: Ticket 8 'Damaged product' -> other (wrong)
After: Added 'damaged'/'delayed' keywords -> shipping (correct)

## How to Run
1. Download tickets.json + agent.py in same folder
2. In Colab: !python agent.py
