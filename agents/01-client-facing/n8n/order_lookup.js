// n8n Code tool "order_lookup" (JavaScript).
// Description for the agent: "Look up an order by its code (format TS-0000). Input: the order code."
// Orders are the synthetic rows from data/orders.csv.
const ORDERS = [
  {
    "order_id": "TS-1001",
    "customer_first_name": "Laura",
    "status": "delivered",
    "delivery_date": "2026-12-10",
    "window": "morning",
    "total_cop": "135000"
  },
  {
    "order_id": "TS-1002",
    "customer_first_name": "Andrés",
    "status": "out_for_delivery",
    "delivery_date": "2026-12-15",
    "window": "afternoon",
    "total_cop": "160000"
  },
  {
    "order_id": "TS-1003",
    "customer_first_name": "Camila",
    "status": "preparing",
    "delivery_date": "2026-12-15",
    "window": "afternoon",
    "total_cop": "95000"
  },
  {
    "order_id": "TS-1004",
    "customer_first_name": "Jorge",
    "status": "scheduled",
    "delivery_date": "2026-12-18",
    "window": "morning",
    "total_cop": "210000"
  },
  {
    "order_id": "TS-1005",
    "customer_first_name": "Valentina",
    "status": "cancelled",
    "delivery_date": "2026-12-12",
    "window": "morning",
    "total_cop": "120000"
  },
  {
    "order_id": "TS-1006",
    "customer_first_name": "Mateo",
    "status": "paid",
    "delivery_date": "2026-12-16",
    "window": "afternoon",
    "total_cop": "175000"
  }
];

const code = String(query || '').toUpperCase().match(/TS-\d{4}/);
if (!code) return 'No valid order code. Ask the customer for the code (format TS-0000).';
const order = ORDERS.find(o => o.order_id === code[0]);
return order ? JSON.stringify(order) : `Order ${code[0]} not found.`;
