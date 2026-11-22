# 建库建表
DROP DATABASE IF EXISTS dannys_diner;
CREATE DATABASE dannys_diner;
USE dannys_diner;

CREATE TABLE sales (
  customer_id VARCHAR(1),
  order_date  DATE,
  product_id  INT
);

INSERT INTO sales (customer_id, order_date, product_id) VALUES
('A', '2021-01-01', 1),
('A', '2021-01-01', 2),
('A', '2021-01-07', 2),
('A', '2021-01-10', 3),
('A', '2021-01-11', 3),
('A', '2021-01-11', 3),
('B', '2021-01-01', 2),
('B', '2021-01-02', 2),
('B', '2021-01-04', 1),
('B', '2021-01-11', 1),
('B', '2021-01-16', 3),
('B', '2021-02-01', 3),
('C', '2021-01-01', 3),
('C', '2021-01-01', 3),
('C', '2021-01-07', 3);

CREATE TABLE menu (
  product_id   INT,
  product_name VARCHAR(5),
  price        INT
);

INSERT INTO menu (product_id, product_name, price) VALUES
(1, 'sushi', 10),
(2, 'curry', 15),
(3, 'ramen', 12);

CREATE TABLE members (
  customer_id VARCHAR(1),
  join_date   DATE
);

INSERT INTO members (customer_id, join_date) VALUES
('A', '2021-01-07'),
('B', '2021-01-09');



# Q1. 每位顾客在餐厅消费的总额是多少？

SELECT
  s.customer_id,
  SUM(m.price) AS total_amount
FROM sales s
JOIN menu m ON s.product_id = m.product_id
GROUP BY s.customer_id
ORDER BY s.customer_id;

#  Q2. 每位顾客到店消费过多少天？
# 结果：A = 4, B = 6, C = 2

SELECT
  customer_id,
  COUNT(DISTINCT order_date) AS days_visited
FROM sales
GROUP BY customer_id
ORDER BY customer_id;


# 每位顾客购买的第一个菜品是什么？
WITH first_day AS (
  SELECT DISTINCT customer_id, order_date, product_id
  FROM sales
),
ranked AS (
  SELECT
    customer_id,
    order_date,
    product_id,
    DENSE_RANK() OVER (PARTITION BY customer_id ORDER BY order_date) AS rk
  FROM first_day
)
SELECT
  r.customer_id,
  r.order_date,
  m.product_name
FROM ranked r
JOIN menu m ON r.product_id = m.product_id
WHERE r.rk = 1
ORDER BY r.customer_id, m.product_name;


# 全店卖得最多的菜品是什么？一共卖了多少份？
SELECT
  m.product_name,
  COUNT(*) AS times_purchased
FROM sales s
JOIN menu m ON s.product_id = m.product_id
GROUP BY m.product_name
ORDER BY times_purchased DESC
LIMIT 1;

#  Q5. 每位顾客最常点的是哪个菜品？
WITH cnt AS (
  SELECT
    s.customer_id,
    m.product_name,
    COUNT(*) AS times
  FROM sales s
  JOIN menu m ON s.product_id = m.product_id
  GROUP BY s.customer_id, m.product_name
),
ranked AS (
  SELECT
    *,
    DENSE_RANK() OVER (PARTITION BY customer_id ORDER BY times DESC) AS rk
  FROM cnt
)
SELECT
  customer_id,
  product_name,
  times
FROM ranked
WHERE rk = 1
ORDER BY customer_id, product_name;

# Q6. 成为会员之后，买的第一件商品是什么？
WITH ranked AS (
  SELECT
    s.customer_id,
    s.order_date,
    s.product_id,
    ROW_NUMBER() OVER (PARTITION BY s.customer_id ORDER BY s.order_date) AS rn
  FROM sales s
  JOIN members mb ON s.customer_id = mb.customer_id
  WHERE s.order_date >= mb.join_date
)
SELECT
  r.customer_id,
  r.order_date,
  m.product_name
FROM ranked r
JOIN menu m ON r.product_id = m.product_id
WHERE r.rn = 1
ORDER BY r.customer_id;


# Q7. 成为会员之前，买的最后一件事是什么？
WITH ranked AS (
  SELECT
    s.customer_id,
    s.order_date,
    s.product_id,
    ROW_NUMBER() OVER (PARTITION BY s.customer_id ORDER BY s.order_date DESC) AS rn
  FROM sales s
  JOIN members mb ON s.customer_id = mb.customer_id
  WHERE s.order_date < mb.join_date
)
SELECT
  r.customer_id,
  r.order_date,
  m.product_name
FROM ranked r
JOIN menu m ON r.product_id = m.product_id
WHERE r.rn = 1
ORDER BY r.customer_id;


# Q8. 成为会员之前，每位会员一共买了多少件、花了多少钱？
SELECT
  s.customer_id,
  COUNT(*)      AS total_items,
  SUM(m.price)  AS total_amount
FROM sales s
JOIN members mb ON s.customer_id = mb.customer_id
JOIN menu m     ON s.product_id = m.product_id
WHERE s.order_date < mb.join_date
GROUP BY s.customer_id
ORDER BY s.customer_id;

#  Q9. 每消费 1 元 = 10 积分，sushi 双倍积分，每位顾客各多少积分？
SELECT
  s.customer_id,
  SUM(
    CASE
      WHEN m.product_name = 'sushi' THEN m.price * 20
      ELSE m.price * 10
    END
  ) AS total_points
FROM sales s
JOIN menu m ON s.product_id = m.product_id
GROUP BY s.customer_id
ORDER BY s.customer_id;

#  Q10. 入会第一周（含入会当天）所有菜品都双倍积分，
SELECT
  s.customer_id,
  SUM(
    CASE
      WHEN s.order_date >= mb.join_date
       AND s.order_date <  DATE_ADD(mb.join_date, INTERVAL 7 DAY)
        THEN m.price * 20
      WHEN m.product_name = 'sushi'
        THEN m.price * 20
      ELSE m.price * 10
    END
  ) AS total_points
FROM sales s
JOIN members mb ON s.customer_id = mb.customer_id
JOIN menu m     ON s.product_id = m.product_id
WHERE s.order_date <= '2021-01-31'
GROUP BY s.customer_id
ORDER BY s.customer_id;


# 三、Bonus 题

# Bonus 1：Join All The Things

SELECT
  s.customer_id,
  s.order_date,
  m.product_name,
  m.price,
  CASE
    WHEN mb.join_date IS NULL OR s.order_date < mb.join_date THEN 'N'
    ELSE 'Y'
  END AS member
FROM sales s
JOIN menu m ON s.product_id = m.product_id
LEFT JOIN members mb ON s.customer_id = mb.customer_id
ORDER BY s.customer_id, s.order_date, m.product_name;


# Bonus 2：Rank All The Things
# 在 Bonus 1 基础上加 ranking，非会员记录 ranking 为 NULL
WITH base AS (
  SELECT
    s.customer_id,
    s.order_date,
    s.product_id,
    CASE
      WHEN mb.join_date IS NULL OR s.order_date < mb.join_date THEN 'N'
      ELSE 'Y'
    END AS member
  FROM sales s
  LEFT JOIN members mb ON s.customer_id = mb.customer_id
)
SELECT
  b.customer_id,
  b.order_date,
  m.product_name,
  m.price,
  b.member,
  CASE
    WHEN b.member = 'Y'
      THEN RANK() OVER (
             PARTITION BY b.customer_id, b.member
             ORDER BY b.order_date
           )
    ELSE NULL
  END AS ranking
FROM base b
JOIN menu m ON b.product_id = m.product_id
ORDER BY b.customer_id, b.order_date, m.product_name;
