// n8n Code tool "order_lookup" (JavaScript).
// Description for the agent: "Look up an order. Input: the order code (format TS-0000) and the email used in the order, in one line."
// Orders are the synthetic rows from data/orders.csv.
// Details are returned only when the code and the email match. A wrong email and an unknown code
// give the same answer, so the tool never reveals whether an order exists.
const ORDERS = [
  {
    "order_id": "TS-1001",
    "customer_first_name": "Laura",
    "email": "laura@example.com",
    "status": "delivered",
    "delivery_date": "2026-12-10",
    "window": "16:00-22:00",
    "total_cop": "135000"
  },
  {
    "order_id": "TS-1002",
    "customer_first_name": "Andrés",
    "email": "andres@example.com",
    "status": "out_for_delivery",
    "delivery_date": "2026-12-15",
    "window": "16:00-22:00",
    "total_cop": "160000"
  },
  {
    "order_id": "TS-1003",
    "customer_first_name": "Camila",
    "email": "camila@example.com",
    "status": "preparing",
    "delivery_date": "2026-12-15",
    "window": "16:00-22:00",
    "total_cop": "95000"
  },
  {
    "order_id": "TS-1004",
    "customer_first_name": "Jorge",
    "email": "jorge@example.com",
    "status": "scheduled",
    "delivery_date": "2026-12-18",
    "window": "16:00-22:00",
    "total_cop": "210000"
  },
  {
    "order_id": "TS-1005",
    "customer_first_name": "Valentina",
    "email": "valentina@example.com",
    "status": "cancelled",
    "delivery_date": "2026-12-12",
    "window": "16:00-22:00",
    "total_cop": "120000"
  },
  {
    "order_id": "TS-1006",
    "customer_first_name": "Mateo",
    "email": "mateo@example.com",
    "status": "paid",
    "delivery_date": "2026-12-16",
    "window": "16:00-22:00",
    "total_cop": "175000"
  }
];

const text = String(query || '');
const code = text.toUpperCase().match(/TS-\d{4}/);
const email = text.toLowerCase().match(/[^\s,;<>"']+@[^\s,;<>"']+\.[a-z]+/);
if (!code) return 'No valid order code. Ask the customer for the code (format TS-0000).';
if (!email) return 'Email missing. Ask the customer for the email used in the order.';
const order = ORDERS.find(o => o.order_id === code[0] && o.email === email[0]);
if (!order) return 'No order matches that code and email. Ask the customer to check both.';
const { email: _private, ...details } = order;
return JSON.stringify(details);
