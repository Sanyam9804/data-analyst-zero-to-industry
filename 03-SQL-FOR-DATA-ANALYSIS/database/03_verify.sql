-- Sanity checks. Every row should say PASS.
SET search_path TO shop;
SELECT check_name, CASE WHEN ok THEN 'PASS' ELSE 'FAIL' END AS result, detail FROM (
  SELECT 'row counts > 0' AS check_name,
         (SELECT COUNT(*) FROM customers) > 0 AND (SELECT COUNT(*) FROM orders) > 0 AND (SELECT COUNT(*) FROM sales) > 0 AS ok,
         (SELECT COUNT(*) FROM orders) || ' orders, ' || (SELECT COUNT(*) FROM sales) || ' sale lines' AS detail
  UNION ALL
  SELECT 'every order has at least one sale line',
         NOT EXISTS (SELECT 1 FROM orders o WHERE NOT EXISTS (SELECT 1 FROM sales s WHERE s.order_id = o.order_id)), ''
  UNION ALL
  SELECT 'payments reconcile with sale lines + shipping',
         NOT EXISTS (
           SELECT 1 FROM payments p JOIN orders o USING (order_id)
           JOIN (SELECT order_id, SUM(quantity*unit_price*(1-discount_pct/100.0)) t FROM sales GROUP BY order_id) x USING (order_id)
           WHERE ABS(p.amount - (x.t + o.shipping_cost)) > 0.05), 'max 5 paise rounding'
  UNION ALL
  SELECT 'cancelled orders have no ship_date',
         NOT EXISTS (SELECT 1 FROM orders WHERE status='Cancelled' AND ship_date IS NOT NULL), ''
  UNION ALL
  SELECT 'ship_date >= order_date',
         NOT EXISTS (SELECT 1 FROM orders WHERE ship_date < order_date), ''
  UNION ALL
  SELECT 'orders placed after customer signup',
         NOT EXISTS (SELECT 1 FROM orders o JOIN customers c USING (customer_id) WHERE o.order_date < c.signup_date), ''
  UNION ALL
  SELECT 'left employees have termination_date',
         NOT EXISTS (SELECT 1 FROM employees WHERE (status='Left') <> (termination_date IS NOT NULL)), ''
) t;
