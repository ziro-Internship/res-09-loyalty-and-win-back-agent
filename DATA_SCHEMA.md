# DATA SCHEMA – Loyalty & Win-back Agent

## 1. Project Overview

The Loyalty & Win-back Agent helps restaurants manage customer loyalty programs, track reward points, identify inactive customers, and create personalized win-back campaigns.

This project uses synthetic customer and transaction data for development and testing.

No real customer information is used.

## 2. Database Tables

The system contains six main tables:

1. Customers
2. Loyalty Accounts
3. Transactions
4. Rewards
5. Campaigns
6. Customer Interactions

## 3. Table Structures

### Table 1: Customers

Stores basic customer information.

| Field | Data Type | Description |
|---|---|---|
| customer_id | INTEGER | Primary key |
| customer_name | VARCHAR(100) | Customer name |
| email | VARCHAR(150) | Customer email |
| phone | VARCHAR(20) | Contact number |
| registration_date | DATE | Registration date |
| status | VARCHAR(20) | Active or inactive |

Sample data:

| customer_id | customer_name | email | registration_date | status |
|---|---|---|---|---|
| 101 | Ananya | ananya@example.com | 2026-01-10 | Active |
| 102 | Rahul | rahul@example.com | 2026-02-15 | Inactive |
| 103 | Priya | priya@example.com | 2026-03-20 | Active |

### Table 2: Loyalty Accounts

Stores customer loyalty points and membership information.

| Field | Data Type | Description |
|---|---|---|
| account_id | INTEGER | Primary key |
| customer_id | INTEGER | Foreign key |
| total_points | INTEGER | Total earned points |
| available_points | INTEGER | Points available |
| membership_tier | VARCHAR(30) | Membership level |
| last_updated | DATE | Last update date |

Sample data:

| account_id | customer_id | total_points | available_points | membership_tier |
|---|---|---|---|---|
| 201 | 101 | 500 | 350 | Gold |
| 202 | 102 | 200 | 100 | Silver |
| 203 | 103 | 800 | 650 | Platinum |

### Table 3: Transactions

Stores customer purchase history.

| Field | Data Type | Description |
|---|---|---|
| transaction_id | INTEGER | Primary key |
| customer_id | INTEGER | Foreign key |
| transaction_date | DATE | Purchase date |
| amount | DECIMAL(10,2) | Purchase amount |
| points_earned | INTEGER | Points earned |
| payment_status | VARCHAR(20) | Payment status |

Sample data:

| transaction_id | customer_id | transaction_date | amount | points_earned | payment_status |
|---|---|---|---|---|---|
| 301 | 101 | 2026-12-01 | 500.00 | 50 | Completed |
| 302 | 102 | 2026-10-10 | 300.00 | 30 | Completed |
| 303 | 103 | 2026-12-05 | 800.00 | 80 | Completed |

### Table 4: Rewards

Stores available rewards and customer redemption details.

| Field | Data Type | Description |
|---|---|---|
| reward_id | INTEGER | Primary key |
| reward_name | VARCHAR(100) | Reward name |
| points_required | INTEGER | Points needed |
| reward_type | VARCHAR(50) | Discount or free item |
| validity_days | INTEGER | Reward validity |

Sample data:

| reward_id | reward_name | points_required | reward_type | validity_days |
|---|---|---|---|---|
| 401 | 10% Discount | 100 | Discount | 30 |
| 402 | Free Dessert | 150 | Free Item | 15 |
| 403 | 20% Discount | 250 | Discount | 30 |

### Table 5: Campaigns

Stores loyalty and win-back campaign information.

| Field | Data Type | Description |
|---|---|---|
| campaign_id | INTEGER | Primary key |
| campaign_name | VARCHAR(100) | Campaign name |
| target_group | VARCHAR(100) | Target customer group |
| offer_details | TEXT | Campaign offer |
| start_date | DATE | Campaign start date |
| end_date | DATE | Campaign end date |
| campaign_status | VARCHAR(20) | Campaign status |

Sample data:

| campaign_id | campaign_name | target_group | offer_details | campaign_status |
|---|---|---|---|---|
| 501 | Welcome Back | Inactive Customers | 15% Discount | Active |
| 502 | Gold Member Offer | Gold Members | Free Dessert | Active |
| 503 | Weekend Special | All Customers | 10% Discount | Draft |

### Table 6: Customer Interactions

Stores communication and engagement history.

| Field | Data Type | Description |
|---|---|---|
| interaction_id | INTEGER | Primary key |
| customer_id | INTEGER | Foreign key |
| campaign_id | INTEGER | Foreign key |
| interaction_date | DATE | Interaction date |
| channel | VARCHAR(30) | Email or WhatsApp |
| message_status | VARCHAR(30) | Sent, Delivered, or Failed |
| response_status | VARCHAR(30) | Responded or No Response |

Sample data:

| interaction_id | customer_id | campaign_id | interaction_date | channel | message_status | response_status |
|---|---|---|---|---|---|---|
| 601 | 101 | 502 | 2026-12-10 | Email | Delivered | Responded |
| 602 | 102 | 501 | 2026-12-11 | WhatsApp | Sent | No Response |
| 603 | 103 | 503 | 2026-12-12 | Email | Delivered | Responded |

## 4. Relationships Between Tables

- Customers → Loyalty Accounts: One customer has one loyalty account.
- Customers → Transactions: One customer can have multiple transactions.
- Customers → Customer Interactions: One customer can have multiple interactions.
- Campaigns → Customer Interactions: One campaign can have multiple customer interactions.
- Rewards: Stores reward definitions that can be offered to eligible customers.

## 5. How the Agent Uses This Data

The Loyalty & Win-back Agent uses these tables to:

1. Identify customers who have not purchased recently.
2. Check customer purchase history.
3. Analyze available loyalty points.
4. Identify suitable rewards and offers.
5. Generate personalized win-back campaign messages.
6. Track customer engagement and campaign responses.

## 6. Synthetic Data Generation

All sample records are fictional and created for development and testing purposes.

The data generator will create customers, loyalty accounts, transactions, rewards, campaigns, and customer interaction records.

The generated dataset will help test the agent's ability to identify inactive customers and recommend relevant loyalty offers.

## 7. Data Quality Rules

- Every table must have a unique primary key.
- Foreign keys must reference existing records.
- Customer email addresses must follow a valid format.
- Transaction amounts cannot be negative.
- Loyalty points cannot be negative.
- Campaign end dates must not be earlier than start dates.
- Customer interaction records must reference valid customers and campaigns.
- Synthetic data must not contain real customer personal information.