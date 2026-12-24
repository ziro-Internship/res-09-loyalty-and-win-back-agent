# DESIGN – Loyalty & Win-back Agent

## 1. Project Overview

The Loyalty & Win-back Agent is an AI-powered application designed to help restaurants improve customer retention and manage loyalty programs.

The agent analyzes customer purchase history, identifies inactive customers, checks loyalty points, recommends suitable offers, and generates personalized win-back messages.

The system uses LangGraph to manage the agent workflow, state, tools, routing, and human approval.

## 2. Agent Architecture

The agent follows a multi-step workflow.

Main components:

1. Customer Data Loader
2. Customer Analysis Agent
3. Inactive Customer Detection
4. Loyalty Points Checker
5. Offer Recommendation Agent
6. Message Generation Agent
7. Human Approval
8. Campaign Execution

### Architecture Flow

Customer Request  
↓  
Load Customer Data  
↓  
Analyze Customer Activity  
↓  
Identify Inactive Customers  
↓  
Check Loyalty Points  
↓  
Recommend Suitable Offers  
↓  
Generate Personalized Message  
↓  
Human Approval  
↓  
Send Approved Campaign  
↓  
Track Customer Response

## 3. LangGraph Workflow Diagram

The following diagram represents the proposed agent workflow.

```mermaid
flowchart TD
    A([Start]) --> B[Receive User Request]
    B --> C[Load Customer Data]
    C --> D[Analyze Customer Activity]
    D --> E{Inactive Customer?}

    E -->|No| F[Return Customer Status]
    E -->|Yes| G[Check Loyalty Points]

    G --> H[Recommend Win-back Offer]
    H --> I[Generate Personalized Message]
    I --> J{Human Approval}

    J -->|Approved| K[Send Campaign Message]
    J -->|Rejected| L[Revise Message]
    L --> I

    K --> M[Track Customer Response]
    M --> N[Update Campaign Status]

    F --> O([End])
    N --> O
```

## 4. Agent State

LangGraph uses a shared state to store information throughout the workflow.

The proposed state contains:

| State Field | Data Type | Purpose |
|---|---|---|
| customer_id | Integer | Customer identifier |
| customer_data | Dictionary | Customer details |
| purchase_history | List | Previous transactions |
| loyalty_points | Integer | Available loyalty points |
| last_purchase_date | String | Most recent purchase date |
| inactive_status | Boolean | Indicates customer inactivity |
| recommended_offer | String | Suggested win-back offer |
| generated_message | String | Personalized message |
| approval_status | String | Pending, Approved, or Rejected |
| campaign_status | String | Draft, Sent, or Failed |
| customer_response | String | Customer response |

The state is updated as the workflow progresses through different nodes.

## 5. Agent Tools

The agent uses tools to perform specific operations.

### Tool 1: Customer Data Tool
- Retrieves customer information.
- Loads customer purchase history.
- Provides customer activity details.

### Tool 2: Inactive Customer Detection Tool
- Checks the customer's last purchase date.
- Identifies customers who have not purchased recently.
- Classifies customers as active or inactive based on a configured inactivity threshold.

### Tool 3: Loyalty Points Tool
- Retrieves available loyalty points.
- Checks customer membership tiers.
- Determines reward eligibility.

### Tool 4: Offer Recommendation Tool
- Recommends suitable discounts or rewards.
- Considers loyalty points and customer activity.
- Suggests personalized win-back offers.

### Tool 5: Message Generation Tool
- Generates personalized customer messages.
- Includes relevant offers and rewards.
- Prepares messages for review.

### Tool 6: Campaign Sending Tool
- Sends approved campaign messages through a configured communication service.
- Records campaign delivery status.
- Does not send messages without approval.

## 6. Routing Logic

The LangGraph workflow uses conditional routing to decide the next step.

### Routing 1: Customer Activity

After analyzing customer activity:

- If the customer is active, return the customer status.
- If the customer is inactive, continue to loyalty points analysis.

### Routing 2: Human Approval

After generating a personalized message:

- If approved, continue to campaign execution.
- If rejected, return to message generation for revision.
- If approval is pending, pause the workflow until a human makes a decision.

### Routing 3: Campaign Status

After sending the campaign:

- Record whether the message was successfully sent.
- Record failed delivery attempts.
- Track customer responses when available.

## 7. Human Approval Points

Human approval is important because the agent should not independently perform sensitive customer-facing actions.

### Approval Point 1: Offer Review

The restaurant manager reviews the recommended offer before it is included in a campaign.

### Approval Point 2: Message Review

The manager checks the generated message for correctness, tone, and offer details.

### Approval Point 3: Campaign Execution

The campaign is sent only after an authorized human approves it.

If the manager rejects the message, the workflow returns to the message generation step for revision.

LangGraph can use an interrupt to pause execution and wait for human approval.

## 8. Error Handling

The agent should handle errors during execution.

Examples:

- Customer data unavailable: return an appropriate error.
- Missing purchase history: request additional information or skip analysis.
- Loyalty points unavailable: avoid recommending point-based rewards.
- Message generation failure: retry or return an error.
- Campaign sending failure: record the failure and report it to the user.

## 9. Expected Benefits

The proposed agent architecture provides:

- Faster identification of inactive customers.
- Better customer segmentation.
- Personalized loyalty recommendations.
- Reduced manual campaign preparation.
- Human control over customer-facing messages.
- Improved customer engagement and retention.

## 10. Future Improvements

- Integrate WhatsApp and email communication services.
- Add advanced customer segmentation.
- Track campaign conversion rates.
- Improve offer recommendations using customer behavior.
- Add analytics dashboards for restaurant managers.

## 11. Conclusion

The Loyalty & Win-back Agent uses LangGraph to coordinate customer analysis, loyalty evaluation, offer recommendation, and message generation.

Conditional routing controls the workflow, while human approval ensures that customer-facing campaigns are reviewed before execution.

This architecture provides a structured foundation for developing the agent.