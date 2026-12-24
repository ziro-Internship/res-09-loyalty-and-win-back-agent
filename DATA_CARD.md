# DATA CARD – Loyalty & Win-back Agent

## 1. Dataset Overview

This dataset was created for the Loyalty & Win-back Agent project as part of the Ziro.digital 20-Day Agent Internship.

It contains synthetic restaurant customer information, loyalty accounts, purchase transactions, and reward details.

The dataset is designed to help develop and test an AI agent that identifies inactive customers and supports personalized loyalty and win-back campaigns.

## 2. Data Generation Method

The dataset was generated using Python Faker and the Pandas library.

- Faker locale: en_IN
- Python random module: Used for generating random values.
- Pandas: Used for organizing and exporting datasets into CSV files.
- All records are artificially generated.

## 3. Dataset Contents

| Dataset | Number of Records | Description |
|---|---:|---|
| customers.csv | 200 | Customer details |
| loyalty_accounts.csv | 200 | Loyalty points and membership tiers |
| transactions.csv | 500 | Restaurant purchase history |
| rewards.csv | 3 | Available loyalty rewards |

## 4. Local Context

The synthetic data includes:

- Indian customer names.
- Indian cities such as Hyderabad, Bengaluru, Chennai, Mumbai and Pune.
- Indian restaurant purchase amounts represented in INR (₹).
- Loyalty membership levels: Silver, Gold and Platinum.
- Restaurant rewards such as discounts and free desserts.

## 5. Intended Uses

The dataset can be used to:

1. Identify inactive customers.
2. Analyze customer purchase history.
3. Track loyalty points.
4. Understand customer membership levels.
5. Recommend suitable loyalty rewards.
6. Support win-back campaign development.
7. Test AI agent workflows.

## 6. Data Quality

The generator creates unique IDs for each record.

Customer IDs in loyalty accounts and transactions reference the customers dataset.

Purchase amounts and loyalty points are generated as non-negative values.

CSV files are generated using consistent column names.

## 7. Limitations

- All customer records are synthetic.
- The generated purchase history does not represent actual restaurant customers.
- Randomly generated customer activity may not reflect real purchasing patterns.
- Campaign response and customer behavior are not yet modeled in detail.
- The dataset is intended for development and testing, not real business decisions.

## 8. Privacy and Safety

No real customer information is intentionally used.

The dataset is generated for educational and development purposes only.

## 9. Future Improvements

- Generate more realistic customer purchase patterns.
- Add campaign engagement and response data.
- Include customer inactivity duration.
- Add restaurant locations and categories.
- Improve customer segmentation for win-back recommendations.