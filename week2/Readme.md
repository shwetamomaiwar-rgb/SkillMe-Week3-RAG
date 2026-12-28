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
