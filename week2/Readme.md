# Week 2 - Multi-Tool Triage Agent (TicketPilot)

## Toolset
- lookup_order(order_id) - Get order status, amount
- classify_ticket_category(text) - Returns billing / shipping / bug / other
- check_refund_eligibility(order_id) - Checks if returned within 7 days
- escalate_to_human(reason) - For low-confidence tickets

## System Prompt
Agent reads ticket, gathers context via tools, then drafts short reply + category. Rule: Always check order and refund status before replying about a refund.

## Multi-Round Loop
Loop keeps calling tools until final reply is ready. Safety cap: Max 5 tool-call rounds. If cap hit, logs WARNING and stops. Tested with Ticket 12 (confusing ticket).

## Fix
Before: Ticket 8 Damaged product -> other (wrong)
After: Added damaged/delayed keywords -> shipping (correct)

## How to Run
!wget -q https://raw.githubusercontent.com/shwetamomaiwar-rgb/SkillMe-Week3-RAG/main/week2/tickets.json
!wget -q https://raw.githubusercontent.com/shwetamomaiwar-rgb/SkillMe-Week3-RAG/main/week2/agent.py
!python agent.py
