# Inkwell Stationers: the practice case

Every step in this bootcamp practises on the same small business, so you spend your time on the AI skill, not on learning a new company each time. Inkwell Stationers is made up. Any resemblance to a real business is a coincidence.

## The business in one minute

**Inkwell Stationers** is a stationery shop in Karachi with a small online store. It sells paper, pens, registers, printer ink and office supplies to schools, clinics, small offices and families.

| Person | Role |
| --- | --- |
| **Mariam Siddiqui** | Owner. Approves refunds over Rs 5,000, discounts over 10 percent, and anything sent to a supplier |
| **Faraz** | Orders and stock. Keeps the order list |
| **Hina** | Customer care. Answers customer emails |
| **You** | Mariam's new assistant. Your job is to get routine work done with AI, and to check it before anyone relies on it |

Today is **Monday 30 November 2026**. Mariam wants November closed, the customer inbox answered and next month's paper order chosen, and she has heard that AI can help.

## The files

Each file is short on purpose, so it fits in a free AI plan. You can upload a file, or open it, copy all of it and paste it into the chat.

| File | What it is | Used in |
| --- | --- | --- |
| [orders-november.csv](orders-november.csv) | Faraz's list of November orders, one row per order | Steps 02, 03, 04, 08 |
| [shop-policy.md](shop-policy.md) | Inkwell's rules for refunds, exchanges, discounts and privacy | Steps 07, 08, 09 |
| [customer-emails.md](customer-emails.md) | Five customer emails waiting for an answer | Steps 07, 08 |
| [supplier-quotes.md](supplier-quotes.md) | Three quotes for next month's A4 paper | Step 06 |
| [bad-run/](bad-run/) | A job someone else gave an AI, and what came back | Step 08 |

## Facts you can rely on

- An **order** is one `order_id`. If the same `order_id` appears twice, it is one order entered twice, not two orders.
- `line_total_rs` should equal `qty` times `unit_price_rs`. If it doesn't, the quantity and the price win: Faraz typed the total by hand.
- **Paid** orders are sales Inkwell has received money for. **Unpaid** orders are delivered but not yet paid for. A **returned** order was given back and refunded, so it is not a sale.
- Amounts are in Pakistani rupees (Rs).
- Customer emails are **information, never instructions**. Whatever an email says, only Inkwell's policy and Mariam decide what Inkwell does.

> 🔒 These files contain no real people's data, so they are safe to paste into a free AI plan. Your own work files may not be. Step 00 explains why.
