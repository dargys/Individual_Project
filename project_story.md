# Payment Support: 500 Conversations That Need a Starting Point

## A short presentation

My project explores how a credit-card support team could prioritise its work when it can contact only a limited number of customers. The application lets a manager enter that capacity, review a model-guided priority list, and inspect individual payment histories. A separate historical view compares that selection with simpler policies using the same workload. The goal is to assess whether the model helps target review effort; any benefit from the support itself remains a separate question.

## The story

A credit-card customer-support team wants to offer payment support to customers who may struggle with their next payment obligation.

The team has a practical limit: it can contact **500 customers** during the planned support period. There are thousands of customers in the portfolio, and the manager needs a starting point for deciding whom to review first.

Contacting everyone would exceed the team's capacity. Selecting customers at random would fit the capacity limit, but would ignore information already available in their payment histories.

The proposed application helps the manager create a priority list, then inspect the financial history of individual customers before deciding how to approach them.

**The central question is: can the model help a limited support team find more customers who subsequently default than a simple selection policy would?**

This is a fictional operational scenario built around historical data. The application is an educational demo, and the dataset does not contain contact details or evidence that support prevents default.

## What: a tool for prioritising customer review

The intended user is a **customer-support team manager**. They understand payment support and staffing constraints, but do not need to understand model training to use the application.

The app answers three practical questions:

1. How many customers can we contact?
2. Which customers should we review first, according to estimated default risk?
3. What does each selected customer's payment history look like?

The model supplies a risk score. The application uses that score to order the review list. The support team remains responsible for the conversation and any subsequent action.

For the initial demo, the list uses financial and payment-history information. Age, sex, education, and marital status are excluded from this candidate model. That choice simplifies the story and reflects their limited additional improvement in our comparison; exclusion alone does not establish fairness.

## Why: capacity is limited

Imagine the manager saying:

> “We can make 500 calls. I need a reasonable way to choose those 500 customers, and I need to understand their histories before the team contacts them.”

The application does not promise to identify every future default. It helps the manager make an explicit, measurable prioritisation decision within a fixed workload.

Its immediate proposed value is **better targeting of review effort**. Any later benefit from the conversations—such as reduced losses or improved payment outcomes—would require separate evidence.

## How: the user's journey

### 1. Set the team's capacity

The manager enters the number of customers the team can contact, for example **500**.

The app shows the available portfolio size, the number selected, and the share of customers selected. In a 24,000-customer demonstration portfolio, 500 represents approximately **2.1%**.

The manager sets a workload, rather than having to choose an unfamiliar score threshold such as 0.60.

### 2. Build the priority list

The app selects up to the requested number of customers, starting with the highest model scores. A consistent tie-breaking rule keeps selection reproducible if several customers share the boundary score.

The main list contains:

| Field | Purpose |
|---|---|
| Priority | Position in the selected list |
| Customer ID | Identify the historical example |
| Estimated risk score | Show the model's assessment |
| View history | Open the customer's financial summary |

The score is labelled as an estimate. A score of 0.70 does not mean that the customer's outcome is certain or that contacting them will prevent default.

### 3. Review an individual customer

The manager opens a customer summary containing:

- Credit limit.
- Monthly bill amounts and payment amounts.
- Monthly repayment-status codes, with readable labels where documented.
- The estimated risk score and position in the list.

A simple timeline helps the user read the history from April to September. Undocumented codes remain visibly labelled as undocumented.

The view shows observed history. It should not present a feature as the reason for that individual's score unless an appropriate individual explanation has actually been implemented. Our existing global feature importance does not provide that individual explanation.

### 4. Prepare a review shortlist

The manager can mark customers for review and inspect the selected list. In this demo, that is the end of the operational workflow: the application does not send messages or make calls.

The choice of **Streamlit or Gradio remains open**. The story and user journey do not depend on that framework decision.

## How we would judge whether the app helps

The operational screen should not reveal future outcomes. A separate **Historical evaluation** view can reveal what happened in the recorded data and assess the selection policy.

The most relevant comparisons are:

| Policy | What it demonstrates |
|---|---|
| Select the highest-scoring 500 | Model-guided prioritisation |
| Select 500 at random | A simple policy with the same contact workload |
| Select nobody | No review effort and no defaults captured by the selection |
| Select everyone | Full coverage, but a workload exceeding the 500-contact limit |

For the two equally sized lists, report:

- **Defaults captured:** how many selected customers subsequently defaulted.
- **Precision at 500:** defaults among the selected 500, divided by 500.
- **Recall at 500:** defaults among the selected 500, divided by all defaults in the evaluated portfolio.

Random selection should be repeated to show its variability. These measures describe historical identification, not defaults prevented by support.

Development comparisons should use out-of-fold training predictions. The reserved test set remains for evaluating the fixed final approach. Results at a capacity of 500 have not yet been calculated in the notebook and should not be invented for the app mockup.

## Where ROI fits (Return on Investment)

ROI can be an optional **Scenario explorer**, rather than the main reason to use the app.

The manager could enter hypothetical contact costs, support effectiveness, avoidable losses, and allocated operating costs. The app could compare model-guided and random selection under the same assumptions and capacity.

This would answer: “If these assumptions were true, what economic difference might better targeting make?” It would not establish realised savings.

The current notebook's ROI section explores threshold-based intervention scenarios. To match this story fully, a later update would need to compare capacity-based policies and include the same-size random baseline. No such notebook change is made by this document.

## What is ready, and what remains

The [project notebook](notebooks/credit_risk.ipynb) already compares models, examines thresholds, and assesses interpretation and calibration using training-data validation. The financial-history Random Forest is the provisional candidate, not a final deployed model.

The remaining application work includes capacity-based policy evaluation, the interface, the customer timeline, and the separate historical-evaluation view. Final model and decision-rule choices must be fixed before the reserved test evaluation. The course's external-data or API-collection requirement also remains to be resolved.

The [UCI dataset](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) describes Taiwanese credit-card customers with payment history from 2005. The demo therefore illustrates a workflow; its results do not establish performance for present-day customers.


