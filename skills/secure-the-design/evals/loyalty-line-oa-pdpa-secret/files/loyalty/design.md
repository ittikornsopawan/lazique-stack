# Loyalty points via LINE OA
- Customer adds our LINE OA, types their phone number, bot replies with points balance and last 5 purchases.
- Bot backend (Node) calls POS API GET /customers?phone=... with a shared API key, then replies.
- Staff admin page /admin (basic auth, one shared account for all 12 branches) can adjust points manually.
- Points can be redeemed at the counter by showing the LINE chat screen.
