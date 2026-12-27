# DATA SCHEMA – Loyalty & Win-back Agent

## 1. Project Overview

The Loyalty & Win-back Agent helps restaurants and cafes manage customer loyalty programs, track bills and reward points, identify regular and inactive customers, recommend personalized offers, and create win-back campaigns.

The database uses fictional synthetic data for development and testing.

## 2. Database Tables

The system contains six tables:

1. Customers
2. Bills
3. Loyalty Accounts
4. Loyalty Rules
5. Win-back Campaigns
6. Campaign Interactions

## 3. Table Structures

### Table 1: Customers

Stores customer information and marketing communication preferences.

| Field | Data Type | Description |
|---|---|---|
| customer_id | INT (Primary Key) | Unique customer ID |
| customer_name | VARCHAR(100) | Customer's full name |
| email | VARCHAR(150) | Customer email |
| phone | VARCHAR(15) | Customer phone number |
| city | VARCHAR(100) | Customer's city |
| registration_date | DATE | Registration date |
| customer_status | VARCHAR(20) | Active or Inactive |
| opt_in_status | BOOLEAN | Whether customer agreed to receive promotional messages |

Sample Data:

| customer_id | customer_name | email | city | registration_date | customer_status | opt_in_status |
|---|---|---|---|---|---|---|
| 101 | Ananya Reddy | ananya@example.com | Hyderabad | 2026-01-10 | Active | TRUE |
| 102 | Rahul Sharma | rahul@example.com | Vijayawada | 2026-02-15 | Active | TRUE |
| 103 | Priya Kumar | priya@example.com | Hyderabad | 2026-03-20 | Inactive | FALSE |

### Table 2: Bills

Stores customer purchase and billing history.

| Field | Data Type | Description |
|---|---|---|
| bill_id | INT (Primary Key) | Unique bill ID |
| customer_id | INT (Foreign Key) | References Customers |
| bill_date | DATE | Purchase date |
| bill_amount | DECIMAL(10,2) | Total bill amount in INR |
| points_earned | INT | Loyalty points earned |
| payment_status | VARCHAR(20) | Paid, Pending, or Cancelled |

Sample Data:

| bill_id | customer_id | bill_date | bill_amount | points_earned | payment_status |
|---|---|---|---:|---:|---|
| 1001 | 101 | 2026-12-20 | 500.00 | 50 | Paid |
| 1002 | 101 | 2026-12-22 | 800.00 | 80 | Paid |
| 1003 | 102 | 2026-12-10 | 350.00 | 35 | Paid |
| 1004 | 103 | 2026-09-15 | 600.00 | 60 | Paid |

### Table 3: Loyalty Accounts

Tracks customer loyalty points and membership levels.

| Field | Data Type | Description |
|---|---|---|
| account_id | INT (Primary Key) | Unique account ID |
| customer_id | INT (Foreign Key, UNIQUE) | References Customers |
| total_points | INT | Total points earned |
| available_points | INT | Points available for redemption |
| membership_tier | VARCHAR(30) | Bronze, Silver, or Gold |
| last_updated | DATE | Last account update |

Sample Data:

| account_id | customer_id | total_points | available_points | membership_tier | last_updated |
|---|---|---:|---:|---|---|
| 201 | 101 | 500 | 300 | Gold | 2026-12-22 |
| 202 | 102 | 250 | 150 | Silver | 2026-12-10 |
| 203 | 103 | 150 | 100 | Bronze | 2026-09-15 |

### Table 4: Loyalty Rules

Defines how customers earn and redeem loyalty points.

| Field | Data Type | Description |
|---|---|---|
| rule_id | INT (Primary Key) | Unique rule ID |
| rule_name | VARCHAR(100) | Loyalty rule name |
| minimum_bill_amount | DECIMAL(10,2) | Minimum qualifying purchase |
| points_per_100 | INT | Points earned per ₹100 spent |
| reward_name | VARCHAR(100) | Reward description |
| points_required | INT | Points required for redemption |
| rule_status | VARCHAR(20) | Active or Inactive |

Sample Data:

| rule_id | rule_name | minimum_bill_amount | points_per_100 | reward_name | points_required | rule_status |
|---|---|---:|---:|---|---:|---|
| 301 | Standard Points | 100.00 | 10 | Free Beverage | 100 | Active |
| 302 | Silver Reward | 200.00 | 15 | 10% Discount | 200 | Active |
| 303 | Gold Reward | 300.00 | 20 | Free Meal | 500 | Active |

### Table 5: Win-back Campaigns

Stores promotional campaigns designed to retain regular customers and reactivate inactive customers.

| Field | Data Type | Description |
|---|---|---|
| campaign_id | INT (Primary Key) | Unique campaign ID |
| campaign_name | VARCHAR(100) | Campaign name |
| target_group | VARCHAR(50) | Regular, Inactive, or All Customers |
| offer_details | VARCHAR(255) | Promotional offer |
| start_date | DATE | Campaign start date |
| end_date | DATE | Campaign end date |
| approval_status | VARCHAR(20) | Pending, Approved, or Rejected |
| campaign_status | VARCHAR(20) | Draft, Active, or Completed |

Sample Data:

| campaign_id | campaign_name | target_group | offer_details | start_date | end_date | approval_status | campaign_status |
|---|---|---|---|---|---|---|---|
| 401 | Welcome Back | Inactive | 15% Discount | 2026-12-20 | 2026-12-31 | Approved | Active |
| 402 | Regular Customer Reward | Regular | Free Beverage | 2026-12-21 | 2026-12-30 | Approved | Active |
| 403 | New Year Special | All Customers | 20% Discount | 2026-12-25 | 2027-01-05 | Pending | Draft |

### Table 6: Campaign Interactions

Tracks campaign messages, delivery status, and customer responses.

| Field | Data Type | Description |
|---|---|---|
| interaction_id | INT (Primary Key) | Unique interaction ID |
| customer_id | INT (Foreign Key) | References Customers |
| campaign_id | INT (Foreign Key) | References Win-back Campaigns |
| interaction_date | DATE | Interaction date |
| channel | VARCHAR(30) | SMS, Email, or WhatsApp |
| message_status | VARCHAR(20) | Sent, Delivered, or Failed |
| response_status | VARCHAR(30) | Interested, Redeemed, or No Response |

Sample Data:

| interaction_id | customer_id | campaign_id | interaction_date | channel | message_status | response_status |
|---|---|---|---|---|---|---|
| 501 | 103 | 401 | 2026-12-21 | WhatsApp | Delivered | Interested |
| 502 | 101 | 402 | 2026-12-22 | Email | Delivered | Redeemed |
| 503 | 102 | 402 | 2026-12-22 | SMS | Sent | No Response |

## 4. Relationships Between Tables

The database uses primary keys and foreign keys to connect the tables.

1. Customers → Bills: One customer can have multiple bills. `bills.customer_id` references `customers.customer_id`.

2. Customers → Loyalty Accounts: One customer has one loyalty account. `loyalty_accounts.customer_id` references `customers.customer_id` and must be unique.

3. Customers → Campaign Interactions: One customer can have multiple campaign interactions. `campaign_interactions.customer_id` references `customers.customer_id`.

4. Win-back Campaigns → Campaign Interactions: One campaign can have multiple interactions. `campaign_interactions.campaign_id` references `win_back_campaigns.campaign_id`.

5. Loyalty Rules → Bills: Active loyalty rules are applied when calculating points earned from qualifying bills. The applicable rule determines the points calculation.

6. Loyalty Rules → Loyalty Accounts: Loyalty rules define the earning and redemption conditions used when updating customer loyalty accounts.

## 5. How the Agent Uses This Data

- Customer Identification: Retrieves customer information from the Customers table.
- Consent Checking: Checks opt_in_status before sending promotional messages.
- Regular Customer Detection: Analyzes bill dates and purchase frequency.
- Inactive Customer Detection: Identifies customers who have not purchased for 30 days or more.
- Loyalty Tracking: Checks total and available points in Loyalty Accounts.
- Reward Eligibility: Uses Loyalty Rules to determine eligible rewards.
- Offer Recommendation: Recommends offers based on purchase history and loyalty status.
- Win-back Campaigns: Generates personalized offers for inactive customers.
- Human Approval: Requires campaign approval before sending customer-facing messages.
- Campaign Tracking: Records message delivery and customer responses.

## 6. Data Quality Rules and Assumptions

- All monetary values are stored in Indian Rupees (INR).
- Every table has a unique primary key.
- Foreign keys must reference existing records.
- Each customer can have only one loyalty account.
- Bill amounts and loyalty points cannot be negative.
- Only paid bills qualify for loyalty point calculations.
- Customers with no purchases for 30 days or more are considered inactive.
- Customers must have opted in before receiving promotional messages.
- Campaign messages require human approval before sending.
- Campaign end dates must not be earlier than start dates.
- All sample records are fictional synthetic data.

## 7. Conclusion

This schema provides the data foundation for the Loyalty & Win-back Agent. It supports customer identification, bill tracking, loyalty point management, reward recommendations, customer consent checking, win-back campaigns, human approval, and campaign performance tracking.