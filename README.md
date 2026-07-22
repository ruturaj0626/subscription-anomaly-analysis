# Subscription Revenue Leakage: Silent Dunning Retry Analysis

## Executive Summary

During routine subscription performance reviews, Customer Support reported recurring payment friction among subscribers whose payment methods were failing despite no corresponding spike in cancellation events. To investigate, I conducted an operational audit of subscription transaction logs spanning November 2025 through mid-February 2026.

Using Python for data cleaning, cohort analysis, and exploratory visualization, I identified a silent logic flaw within the subscription platform's automated dunning workflow. Accounts exceeding the expected retry threshold continued cycling through multiple failed billing attempts while remaining classified as ACTIVE or PAUSED, generating silent revenue leakage without triggering meaningful customer intervention.

This project isolates the affected subscriber cohort, quantifies the recurring revenue exposed to prolonged retry cycles, and proposes operational improvements to reduce involuntary churn caused by payment collection failures.

---

# Analytical Framework

## 1. Business Problem

Recurring subscription revenue was leaking without a corresponding increase in cancellations, making the issue difficult to detect through traditional retention metrics.

---

## 2. Data Audit

Audited approximately **65,000 subscription transaction records** exported from StayAI and Shopify.

The audit focused on:

- payment retry history
- subscription lifecycle
- customer tenure
- cart value
- subscription status (ACTIVE, PAUSED, CANCELLED)

Data cleaning included currency normalization, date standardization, missing value handling, and payment retry validation.

---

## 3. Exploratory Analysis

Exploratory analysis revealed an unexpected concentration of subscriptions exceeding the normal dunning retry threshold.

A visual inspection showed that many subscriptions continued accumulating **4–7 failed billing attempts** while remaining operationally classified as ACTIVE or PAUSED instead of progressing through expected recovery workflows.

---

## 4. Hypothesis

The working hypothesis was that the automated dunning workflow was repeatedly attempting payment collection without escalating customers into an appropriate payment update process, creating a silent retry loop that trapped otherwise recoverable subscription revenue.

---

## 5. Validation

To distinguish genuine operational failures from routine payment noise:

- retry attempts of **1–3** were treated as normal transient declines
- subscriptions with **more than 3 failed attempts** and no cancellation date were isolated for investigation

This identified:

- **190 unresolved ACTIVE/PAUSED subscriptions**
- recurring retry counts between **4 and 7 attempts**
- approximately **$14.2K** in monthly cart revenue remaining trapped inside unresolved retry cycles

Additional cohort profiling showed the issue affected subscribers across multiple tenure ranges rather than being isolated to a single customer segment.

---

## 6. Business Impact

The investigation identified several operational risks:

- Approximately **$14,196** in recurring monthly cart value remained trapped inside unresolved retry loops.
- **170 ACTIVE** and **20 PAUSED** subscriptions continued retrying payment without cancellation.
- Customers experienced prolonged payment friction despite remaining active subscribers.
- Operational reporting understated subscription payment failures because affected accounts never entered traditional churn workflows.

---

## 7. Recommendations

### Retry Threshold

Introduce a hard cap of **3 failed billing attempts** before pausing subscription fulfillment.

### Payment Recovery

Trigger automated email and SMS payment update reminders before continued retry attempts.

### Monitoring

Implement webhook-based alerting between StayAI and the merchant platform so unresolved payment failures become operationally visible immediately.

---

## 8. Implementation Roadmap

### Phase 1

Pause subscriptions exceeding three consecutive failed retries and automatically initiate payment update communication.

### Phase 2

Introduce payment validation checks before future scheduled billing events.

### Phase 3

Implement proactive payment recovery workflows using Klaviyo or Attentive to contact customers before prolonged retry sequences develop.

---

## 9. Limitations

- Historical payment token exports did not expose raw card expiry information, requiring inference through retry behaviour rather than direct expiry validation.
- Analysis relied on exported operational datasets rather than raw gateway event logs.
- Dates within this repository have been shifted to preserve business confidentiality while maintaining the original analytical relationships.

---

# Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- VS Code
- Git

---

# Repository Structure

```
data/
src/
notebooks/
images/
README.md
requirements.txt
```

---

# How to Run

```bash
git clone https://github.com/your-username/stayai-dunning-analysis.git

cd stayai-dunning-analysis

pip install -r requirements.txt

python src/analyze_dunning_anomaly.py
```