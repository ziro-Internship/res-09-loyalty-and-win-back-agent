# Problem Definition – Loyalty & Win-back Agent

## 1. Project Overview

The Loyalty & Win-back Agent is an AI-powered solution designed to help restaurants improve customer retention, manage loyalty programs, identify inactive customers, and generate personalized offers.

Many restaurants struggle to maintain customer relationships after their first purchase. This agent helps businesses understand customer activity and reconnect with customers through personalized loyalty rewards and win-back campaigns.

## 2. Target Users

The primary users of this agent are:

### 1. Restaurant Owners
- Organisation: Small, medium, and multi-location restaurants.
- Responsibilities: Managing customer relationships, increasing repeat purchases, and improving revenue.
- Current challenge: They often lack time and tools to track customer loyalty and identify customers who have stopped visiting.
- Technology level: Basic to intermediate.

### 2. Restaurant Managers
- Organisation: Restaurant branches and food service businesses.
- Responsibilities: Monitoring customer activity, managing loyalty programs, and tracking offers.
- Current challenge: Manually checking customer purchase history and reward points takes time.
- Technology level: Intermediate.

### 3. Marketing Teams
- Organisation: Restaurant marketing departments and food business chains.
- Responsibilities: Creating promotional campaigns and attracting inactive customers.
- Current challenge: Sending generic promotional messages instead of personalized offers reduces customer engagement.
- Technology level: Intermediate to advanced.

### 4. CRM and Customer Relationship Staff
- Organisation: Restaurant customer support and CRM teams.
- Responsibilities: Maintaining customer information, tracking interactions, and communicating with customers.
- Current challenge: Preparing personalized follow-up messages and tracking customer responses manually is repetitive.
- Technology level: Basic to intermediate.

## 3. Current Problems and Pain Points

Restaurants face several challenges when managing customer loyalty and retention.

1. Manual Customer Tracking: Identifying customers who have not visited recently requires checking purchase records manually.

2. Low Customer Retention: Restaurants find it difficult to reconnect with customers after their previous purchases.

3. Generic Marketing Messages: Sending the same promotional message to every customer does not address individual preferences.

4. Manual Loyalty Management: Tracking earned points, available rewards, and customer membership levels can be time-consuming.

5. Delayed Campaign Preparation: Marketing teams spend considerable time identifying target customers and preparing promotional messages.

6. Limited Customer Insights: Restaurants may not have an easy way to understand customer purchase frequency and engagement.

## 4. Proposed Solution

The Loyalty & Win-back Agent will automate important customer retention activities using AI and structured customer data.

The agent will:

- Retrieve customer information and purchase history.
- Analyze customer purchase activity.
- Identify inactive customers based on a configurable inactivity threshold.
- Check customer loyalty points and membership levels.
- Recommend suitable discounts and rewards.
- Generate personalized win-back messages.
- Request human approval before sending customer-facing messages.
- Track campaign delivery and customer responses when available.

## 5. User Stories

### User Story 1: Customer Activity Identification

As a restaurant owner, I want to identify customers who have not purchased recently so that I can take action to bring them back.

Acceptance Criteria:
- The system retrieves customer purchase history.
- The system checks the last purchase date.
- Customers are classified as active or inactive using a configurable threshold.

### User Story 2: Loyalty Points Management

As a restaurant manager, I want to view customer loyalty points and membership levels so that I can provide appropriate rewards.

Acceptance Criteria:
- The system retrieves available loyalty points.
- The system displays membership levels.
- The system checks whether customers qualify for available rewards.

### User Story 3: Personalized Win-back Offers

As a marketing team member, I want the agent to recommend personalized offers based on customer activity and loyalty points so that I can improve customer engagement.

Acceptance Criteria:
- The system identifies the target customer.
- The system considers customer activity and available points.
- The system recommends a suitable discount or reward.

### User Story 4: Personalized Message Generation

As a CRM staff member, I want the agent to generate personalized customer messages so that I can reduce the time spent preparing promotional communication.

Acceptance Criteria:
- The agent generates messages using customer and offer information.
- The message includes relevant promotional details.
- The message is prepared for human review before sending.

### User Story 5: Human Approval and Campaign Tracking

As a restaurant owner or manager, I want to review and approve campaign messages before they are sent so that I can maintain control over customer communication.

Acceptance Criteria:
- The generated message is presented for approval.
- An authorized user can approve or reject the message.
- Only approved messages can proceed to campaign sending.
- Campaign delivery status and customer responses are recorded when available.

## 6. Success Metrics

The success of the Loyalty & Win-back Agent will be measured using the following metrics:

| Metric | Target |
|---|---|
| Customer inactivity identification | Identify inactive customers from available purchase records |
| Loyalty point accuracy | 100% agreement with stored loyalty account balances |
| Offer recommendation | Every recommendation must satisfy configured reward eligibility rules |
| Message generation time | Generate a draft within 30 seconds |
| Human approval | 100% of outgoing campaign messages require approval |
| Campaign tracking | Record delivery status for every attempted campaign message |
| Customer reactivation | Measure the percentage of targeted inactive customers who make another purchase |

These are proposed development targets and evaluation criteria, not measured results.

## 7. Expected Benefits

- Reduces manual customer tracking.
- Helps restaurants identify inactive customers.
- Improves loyalty program management.
- Supports personalized promotional campaigns.
- Saves time when preparing customer messages.
- Maintains human control over campaign execution.
- Helps restaurants measure customer engagement and retention.

## 8. Conclusion

The Loyalty & Win-back Agent aims to make customer retention easier for restaurants by combining customer data analysis, loyalty management, personalized offer recommendations, and AI-generated messages.

With LangGraph-based workflows and human approval checkpoints, the agent will provide a structured and controlled approach to reconnecting with inactive customers and encouraging repeat purchases.