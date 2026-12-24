# Loyalty & Win-back Agent

## 1. Problem Overview

Restaurants and cafes often struggle to retain existing customers and encourage inactive customers to return. Although they collect customer details, purchase history, and loyalty points, they may not use this information effectively to create personalized offers.

The Loyalty & Win-back Agent aims to help restaurants identify inactive customers, understand their loyalty activity, recommend suitable rewards, and generate personalized win-back messages.

## 2. Target Users

The primary users of this agent are:

- **Restaurant and Cafe Owners:** Small and medium-sized restaurant owners who want to increase repeat visits and improve customer retention.
- **Restaurant Managers:** Managers responsible for monitoring customer activity, loyalty programs, and promotional campaigns.
- **Marketing Teams:** Staff who create promotional campaigns and personalized offers to attract inactive customers.
- **CRM Staff:** Employees who manage customer information, purchase history, loyalty points, and customer communication.

These users generally have basic to intermediate technical knowledge. They may use spreadsheets, billing software, POS systems, or customer management platforms to manage customer information.

## 3. Their Pain Today

Restaurants currently face several operational challenges:

1. **Manual identification of inactive customers:** Staff may need to review customer records and transaction histories manually to identify customers who have not visited recently. This takes time and can cause customers to be missed.

2. **Difficulty managing loyalty points:** Employees may need to check loyalty balances and membership levels separately before recommending rewards. This can lead to delays and incorrect information.

3. **Generic promotional offers:** Restaurants often send the same discounts to different customers instead of considering individual purchase history, preferences, and loyalty status.

4. **Time-consuming message creation:** Marketing staff spend time preparing promotional messages and personalizing them for different customers.

5. **Lack of campaign tracking:** Restaurants may not have a simple way to track whether customers received or responded to win-back campaigns.

These challenges increase staff workload, delay customer engagement, and result in missed opportunities to bring inactive customers back.

## 4. Proposed Solution

The Loyalty & Win-back Agent will automate important customer retention activities.

The agent will:

- Retrieve customer details and purchase history.
- Identify customers who have been inactive for a defined period.
- Check loyalty points and membership levels.
- Recommend suitable discounts or rewards based on customer information.
- Generate personalized win-back messages.
- Send campaign details for human review and approval before sending.
- Track campaign delivery status and customer responses.

The goal is to reduce manual work and help restaurants improve customer engagement and repeat visits.

## 5. User Stories

### User Story 1: Identify Inactive Customers

As a restaurant owner, I want to identify customers who have not visited my restaurant for a specified number of days so that I can target them with win-back campaigns.

**Acceptance Criteria:**
- The system should retrieve customer transaction history.
- The system should calculate the number of days since the last purchase.
- Customers who meet the configured inactivity threshold should be identified.
- The system should display the inactive customers.

### User Story 2: Check Customer Loyalty Points

As a restaurant manager, I want to view a customer's available loyalty points and membership tier so that I can understand their loyalty status before recommending rewards.

**Acceptance Criteria:**
- The system should retrieve the customer's loyalty account.
- It should display available points and membership tier.
- It should use the latest available loyalty information.
- It should avoid recommending rewards that the customer is not eligible for.

### User Story 3: Recommend Personalized Offers

As a marketing team member, I want the agent to recommend offers based on customer activity and loyalty status so that I can create relevant promotions.

**Acceptance Criteria:**
- The agent should consider purchase history and loyalty points.
- It should recommend eligible discounts or rewards.
- The recommendation should include a reason for selecting the offer.
- The offer should follow the restaurant's reward eligibility rules.

### User Story 4: Generate Personalized Messages

As a CRM staff member, I want the agent to generate personalized win-back messages so that I can communicate with inactive customers without writing every message manually.

**Acceptance Criteria:**
- The agent should use the customer's available information to personalize the message.
- The message should include the recommended offer when applicable.
- The message should be clear, relevant, and customer-friendly.
- The generated message should be available for review before sending.

### User Story 5: Approve and Track Campaigns

As a restaurant owner or manager, I want to review and approve win-back messages before they are sent and track campaign results so that I can maintain control over customer communication and measure campaign performance.

**Acceptance Criteria:**
- The system should display the generated message and recommended offer.
- The user should be able to approve or reject the message.
- The system must not send a customer-facing campaign without human approval.
- The system should record campaign delivery status.
- The system should track available customer responses.

## 6. Success Metrics

The following metrics will be used to evaluate the agent:

- **Inactive Customer Identification:** Correctly identify customers based on the configured inactivity period.
- **Loyalty Accuracy:** Match displayed loyalty balances with the source loyalty account records.
- **Offer Eligibility:** Ensure recommended rewards follow the configured eligibility rules.
- **Message Generation Time:** Generate a personalized message within 30 seconds under normal test conditions.
- **Human Approval:** Ensure 100% of customer-facing campaign messages require approval before sending.
- **Campaign Tracking:** Record a delivery status for every campaign sending attempt.
- **Customer Reactivation:** Measure the percentage of targeted inactive customers who make another purchase after receiving a campaign.

These are proposed project targets and evaluation metrics that will be tested during development.