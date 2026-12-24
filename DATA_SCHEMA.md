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
=======
## 1. Overview

The Loyalty & Win-back Agent helps restaurants and cafes manage customer loyalty, track bills and purchases, identify regular and inactive customers, recommend rewards, and run personalized win-back campaigns.

The database contains six main tables:

1. Customers
2. Bills
3. Loyalty Accounts
4. Loyalty Rules
5. Campaigns
6. Campaign Interactions

## 2. Database Tables

### Table 1: Customers

Stores customer information and registration details.

| Field Name | Data Type | Description |
|---|---|---|
| customer_id | INT (Primary Key) | Unique customer ID |
| customer_name | VARCHAR(100) | Customer's full name |
| email | VARCHAR(150) | Customer email |
| phone | VARCHAR(15) | Customer phone number |
| city | VARCHAR(100) | Customer's city |
| registration_date | DATE | Date customer registered |
| customer_status | VARCHAR(20) | Active or Inactive |

### Table 2: Bills

Stores customer purchase and billing information.

| Field Name | Data Type | Description |
|---|---|---|
| bill_id | INT (Primary Key) | Unique bill ID |
| customer_id | INT (Foreign Key) | References Customers |
| bill_date | DATE | Date of purchase |
| bill_amount | DECIMAL(10,2) | Total bill amount in INR |
| points_earned | INT | Loyalty points earned |
| payment_status | VARCHAR(20) | Paid, Pending, or Cancelled |

### Table 3: Loyalty Accounts

Tracks each customer's loyalty points and membership information.

| Field Name | Data Type | Description |
|---|---|---|
| account_id | INT (Primary Key) | Unique account ID |
| customer_id | INT (Foreign Key) | References Customers |
| total_points | INT | Total points earned |
| available_points | INT | Points currently available |
| membership_tier | VARCHAR(30) | Bronze, Silver, or Gold |
| last_updated | DATE | Last account update |

### Table 4: Loyalty Rules

Defines the rules for earning and redeeming loyalty points.

| Field Name | Data Type | Description |
|---|---|---|
| rule_id | INT (Primary Key) | Unique rule ID |
| rule_name | VARCHAR(100) | Name of loyalty rule |
| minimum_bill_amount | DECIMAL(10,2) | Minimum purchase amount |
| points_per_100 | INT | Points earned per ₹100 spent |
| reward_name | VARCHAR(100) | Reward description |
| points_required | INT | Points required to redeem reward |
| rule_status | VARCHAR(20) | Active or Inactive |

### Table 5: Campaigns

Stores promotional and win-back campaign details.

| Field Name | Data Type | Description |
|---|---|---|
| campaign_id | INT (Primary Key) | Unique campaign ID |
| campaign_name | VARCHAR(100) | Campaign name |
| target_group | VARCHAR(50) | Regular or Inactive customers |
| offer_details | VARCHAR(255) | Promotional offer |
| start_date | DATE | Campaign start date |
| end_date | DATE | Campaign end date |
| approval_status | VARCHAR(20) | Pending, Approved, or Rejected |
| campaign_status | VARCHAR(20) | Draft, Active, or Completed |

### Table 6: Campaign Interactions

Tracks customer responses and campaign communication history.

| Field Name | Data Type | Description |
|---|---|---|
| interaction_id | INT (Primary Key) | Unique interaction ID |
| customer_id | INT (Foreign Key) | References Customers |
| campaign_id | INT (Foreign Key) | References Campaigns |
| interaction_date | DATE | Date of interaction |
| channel | VARCHAR(30) | SMS, Email, or WhatsApp |
| message_status | VARCHAR(20) | Sent, Delivered, or Failed |
| response_status | VARCHAR(30) | Interested, Redeemed, or No Response |

## 3. Sample Data

### Customers

| customer_id | customer_name | email | phone | city | registration_date | customer_status |
|---|---|---|---|---|---|---|
| 101 | Ananya Reddy | ananya@gmail.com | 9876543210 | Hyderabad | 2026-01-10 | Active |
| 102 | Rahul Sharma | rahul@gmail.com | 9876543211 | Vijayawada | 2026-02-15 | Active |
| 103 | Priya Kumar | priya@gmail.com | 9876543212 | Hyderabad | 2026-03-20 | Inactive |

### Bills

| bill_id | customer_id | bill_date | bill_amount | points_earned | payment_status |
|---|---|---|---:|---:|---|
| 1001 | 101 | 2026-12-20 | 500.00 | 50 | Paid |
| 1002 | 101 | 2026-12-22 | 800.00 | 80 | Paid |
| 1003 | 102 | 2026-12-10 | 350.00 | 35 | Paid |
| 1004 | 103 | 2026-09-15 | 600.00 | 60 | Paid |

### Loyalty Accounts

| account_id | customer_id | total_points | available_points | membership_tier | last_updated |
|---|---|---:|---:|---|---|
| 201 | 101 | 500 | 300 | Gold | 2026-12-22 |
| 202 | 102 | 250 | 150 | Silver | 2026-12-10 |
| 203 | 103 | 150 | 100 | Bronze | 2026-09-15 |

### Loyalty Rules

| rule_id | rule_name | minimum_bill_amount | points_per_100 | reward_name | points_required | rule_status |
|---|---|---:|---:|---|---:|---|
| 301 | Standard Points | 100.00 | 10 | Free Beverage | 100 | Active |
| 302 | Silver Reward | 200.00 | 15 | 10% Discount | 200 | Active |
| 303 | Gold Reward | 300.00 | 20 | Free Meal | 500 | Active |

### Campaigns

| campaign_id | campaign_name | target_group | offer_details | start_date | end_date | approval_status | campaign_status |
|---|---|---|---|---|---|---|---|
| 401 | Welcome Back | Inactive | 15% discount | 2026-12-20 | 2026-12-31 | Approved | Active |
| 402 | Regular Customer Reward | Regular | Free beverage | 2026-12-21 | 2026-12-30 | Approved | Active |
| 403 | New Year Special | All Customers | 20% discount | 2026-12-25 | 2027-01-05 | Pending | Draft |

### Campaign Interactions

| interaction_id | customer_id | campaign_id | interaction_date | channel | message_status | response_status |
|---|---|---|---|---|---|---|
| 501 | 103 | 401 | 2026-12-21 | WhatsApp | Delivered | Interested |
| 502 | 101 | 402 | 2026-12-22 | Email | Delivered | Redeemed |
| 503 | 102 | 402 | 2026-12-22 | SMS | Sent | No Response |

## 4. Table Relationships

The tables are connected through primary keys and foreign keys.

1. Customers → Bills: One customer can have multiple bills. `bills.customer_id` references `customers.customer_id`.

2. Customers → Loyalty Accounts: Each customer has one loyalty account. `loyalty_accounts.customer_id` references `customers.customer_id`.

3. Customers → Campaign Interactions: One customer can have multiple campaign interactions. `campaign_interactions.customer_id` references `customers.customer_id`.

4. Campaigns → Campaign Interactions: One campaign can have multiple customer interactions. `campaign_interactions.campaign_id` references `campaigns.campaign_id`.

5. Loyalty Rules → Loyalty Accounts: Loyalty rules define how points are earned and rewards are redeemed. They are applied when updating customer loyalty accounts.

## 5. How the Agent Uses This Data

- Customer Identification: Retrieves customer details from the Customers table.
- Regular Customer Detection: Analyzes bill dates and purchase frequency from the Bills table.
- Inactive Customer Detection: Checks the last purchase date to identify customers who have stopped visiting.
- Points Tracking: Retrieves available and total points from Loyalty Accounts.
- Reward Eligibility: Checks Loyalty Rules to determine eligible rewards.
- Offer Recommendation: Uses purchase history and loyalty information to recommend relevant offers.
- Win-back Campaigns: Identifies inactive customers and generates personalized campaign messages.
- Human Approval: Stores campaign approval status before sending messages.
- Campaign Tracking: Records delivery status and customer responses in Campaign Interactions.

## 6. Assumptions

- All monetary values are stored in Indian Rupees (INR).
- Customer IDs, bill IDs, account IDs, rule IDs, campaign IDs, and interaction IDs are unique.
- Only paid bills are considered for loyalty point calculations.
- A customer is classified as inactive when they have not made a purchase for 30 days or more. This threshold can be configured.
- Loyalty points are calculated using the active loyalty rules.
- Campaign messages must receive human approval before being sent.
- Sample records are synthetic data created for development and testing purposes.

## 7. Conclusion

This database schema provides the foundation for the Loyalty & Win-back Agent. It enables customer tracking, purchase analysis, loyalty point management, reward eligibility checks, personalized win-back campaigns, human approval, and campaign performance tracking.

