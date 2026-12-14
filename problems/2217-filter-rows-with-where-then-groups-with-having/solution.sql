-- Repeat buyers by completed orders
SELECT customer_id, count(*) as completed_orders, sum(amount) as total_spent from orders where status like 'completed' group by customer_id having completed_orders>1 and total_spent>=100


