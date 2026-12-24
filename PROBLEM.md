# Loyalty & Win-back Agent

## 1. Problem Overview

Restaurants and cafes depend on regular customers and repeat visits to maintain their business. Many small businesses use traditional paper stamp cards to reward customers for repeated purchases.

However, paper-based loyalty programs make it difficult to track customer visits, identify regular customers, monitor reward points, and reconnect with customers who have stopped visiting.

The Loyalty & Win-back Agent aims to solve these problems by helping restaurants manage customer loyalty information, identify inactive customers, recommend personalized rewards, and generate win-back messages.

## 2. Who Uses This Agent?

The primary users of the Loyalty & Win-back Agent are:

1. **Restaurant Owners:** Small and medium-sized restaurant owners who want to increase repeat purchases, retain customers, and improve business revenue.

2. **Cafe Owners:** Cafe owners who use paper stamp cards or digital loyalty programs to encourage customers to visit regularly.

3. **Cafe and Restaurant Managers:** Managers responsible for tracking customer visits, managing loyalty points, monitoring rewards, and maintaining customer relationships.

4. **Marketing Teams:** Employees who create promotional offers and campaigns to attract inactive customers.

5. **Customer Relationship Management (CRM) Staff:** Staff who manage customer records, purchase history, loyalty accounts, and customer communication.

These users generally have basic to intermediate technical knowledge. They may currently depend on paper stamp cards, spreadsheets, billing systems, POS software, or basic digital loyalty applications.

## 3. Their Pain Today

Restaurants and cafes face several operational challenges when managing customer loyalty and retention.

### 1. Manual Paper Stamp Cards

Many cafes use physical stamp cards where customers receive a stamp after each qualifying purchase. After collecting a specific number of stamps, customers receive a free item or discount.

These cards can be lost, damaged, or forgotten by customers. Staff must manually update the cards, making it difficult to maintain accurate loyalty records and track customer visits.

### 2. Unknown Regular Customers

Restaurants may recognize familiar faces but often do not have a centralized system to identify regular customers and understand their purchase history.

Without proper customer records, businesses struggle to know how frequently customers visit, what they purchase, and which customers are becoming inactive.

### 3. Difficulty Tracking Loyalty Points and Rewards

Managing stamps, points, and reward eligibility manually can cause calculation mistakes and confusion. Staff may not know how many points a customer has earned or whether they qualify for a reward.

### 4. Lack of Win-back Outreach

When regular customers stop visiting, restaurants may not notice their absence. They often lack an automated way to identify inactive customers and contact them with relevant offers.

This results in missed opportunities to reconnect with previous customers.

### 5. Generic Promotional Messages

Restaurants may send the same discounts to every customer instead of considering individual purchase history, loyalty status, and preferences.

This reduces the effectiveness of promotional campaigns.

### 6. No Proper Campaign Tracking

Restaurant owners may not know whether customers received promotional messages, redeemed rewards, or returned after receiving an offer. This makes it difficult to measure campaign effectiveness.

These challenges increase manual work, reduce customer engagement, and make it harder for restaurants to maintain long-term customer relationships.

## 4. Proposed Solution

The Loyalty & Win-back Agent will automate customer loyalty management and win-back activities.

The agent will:

- Retrieve customer details and purchase history.
- Identify regular and inactive customers.
- Calculate customer inactivity based on the last purchase date.
- Track available loyalty points and stamp progress.
- Check customer reward eligibility.
- Recommend personalized discounts and rewards.
- Generate customized win-back messages.
- Require human approval before sending customer-facing messages.
- Track campaign delivery status and available customer responses.

The goal is to reduce manual work, improve customer retention, and encourage repeat visits.

## 5. User Stories

### User Story 1: Identify Regular and Inactive Customers

As a restaurant owner, I want to identify regular customers and customers who have not visited for a specified number of days so that I can understand customer activity and target inactive customers with win-back campaigns.

**Acceptance Criteria:**
- The system should retrieve customer records and transaction history.
- It should calculate the time since each customer's last purchase.
- It should identify customers based on configured activity and inactivity rules.
- It should display customer activity information.

### User Story 2: Track Customer Loyalty Points

As a cafe manager, I want to view each customer's loyalty points and stamp progress so that I can provide accurate rewards and encourage repeat visits.

**Acceptance Criteria:**
- The system should retrieve the customer's loyalty account.
- It should display available points or stamp progress.
- It should calculate reward eligibility using configured rules.
- It should prevent recommendations for rewards that the customer has not earned.

### User Story 3: Recommend Personalized Rewards

As a restaurant owner, I want the agent to recommend suitable rewards and discounts based on customer purchase history and loyalty status so that I can encourage customers to visit again.

**Acceptance Criteria:**
- The agent should consider customer purchase history.
- It should consider available loyalty points and reward eligibility.
- It should recommend relevant discounts or rewards.
- It should provide a reason for each recommendation.

### User Story 4: Generate Win-back Messages

As a marketing team member, I want the agent to generate personalized messages for inactive customers so that I can reconnect with them without manually writing every promotional message.

**Acceptance Criteria:**
- The agent should identify eligible inactive customers.
- It should generate messages using available customer information.
- Messages should include relevant offers or rewards when applicable.
- Generated messages should be available for human review.

### User Story 5: Approve and Track Campaigns

As a restaurant owner or manager, I want to review and approve personalized win-back messages before sending them so that I can control customer communication and monitor campaign performance.

**Acceptance Criteria:**
- The system should display the generated message and recommended offer.
- Authorized users should be able to approve or reject messages.
- Messages must not be sent without human approval.
- The system should record campaign delivery status.
- The system should track available customer responses and repeat purchases.

## 6. Success Metrics

The project will be evaluated using the following measurable indicators:

- **Customer Identification:** Correctly identify regular and inactive customers using transaction history.
- **Loyalty Accuracy:** Ensure displayed loyalty points and stamp progress match the available source records.
- **Reward Eligibility:** Recommend only rewards that customers qualify for.
- **Message Generation:** Generate personalized win-back messages within 30 seconds under normal test conditions.
- **Human Approval:** Ensure 100% of customer-facing campaign messages require approval before sending.
- **Campaign Tracking:** Record delivery status for every campaign sending attempt.
- **Customer Reactivation:** Measure the percentage of targeted inactive customers who make another purchase after receiving a win-back campaign.

These are proposed project targets and evaluation metrics that will be tested during development.