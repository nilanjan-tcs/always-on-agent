# Compliance drift - 2026-12-16

## acme-data-platform.md

# Compliance review: acme-data-platform.md

**Counterparty:** Acme Data Platform Ltd. | **Effective:** 2025-09-01

| Rule | Verdict | Exact clause quoted |
|---|---|---|
| Data residency | **Violation** | §2: "Vendor may process customer data in any region where Vendor maintains infrastructure, including the United States, Ireland, and Singapore. Vendor will use reasonable efforts to keep EU data within EU regions but does not guarantee residency." |
| Audit rights | Compliant | §3: "The customer may audit Vendor's information security controls once per calendar year, on not less than 60 days' written notice." |
| Termination | Compliant | §4: "Termination for convenience is permitted by either party on 90 days' written notice." |
| Liability cap | Compliant (see note 2) | §5: "Vendor's aggregate liability under this Agreement is capped at fees paid by the customer in the 12 months preceding the event giving rise to the claim. This cap does not apply to liability arising from a data breach caused by Vendor's gross negligence." |
| Subprocessors | **Violation** | §6: "Vendor maintains a list of subprocessors at vendor.example/subprocessors. Vendor will update the list within 30 days of any change." |
| Breach notification | **Violation** | §7: "Vendor will notify the customer within 96 hours of confirming a security incident affecting the customer's data." |
| Governing law | Compliant (see note 3) | §8: "This Agreement is governed by the laws of the State of California, United States." |

## Violations ranked by risk

1. **Data residency (high).**
   - §2 expressly permits processing in the US and Singapore and disclaims any residency guarantee. "Reasonable efforts" is not an enforceable commitment.
   - This is the most direct conflict with the policy and carries the greatest regulatory exposure for EU customer data.
   - Recommended action: require "EU/EEA processing only" language, or at minimum a binding EU-residency commitment for EU customer data.

2. **Breach notification (high/medium).**
   - The 96-hour window exceeds the 72-hour limit.
   - The clock also starts on "confirming" an incident, not on "detecting" it, so the effective delay could be longer.
   - Recommended action: require notice within 72 hours of detection.

3. **Subprocessors (medium).**
   - The contract has no advance written notice. The vendor only updates a web page within 30 days *after* a change.
   - We would have no opportunity to review a new subprocessor beforehand.
   - Recommended action: require written notice at least 30 days *before* a new subprocessor is added. This would ideally come with an objection right, though the policy does not require one.

## Notes and gaps

1. **Scope of EU data:** The contract does not say whether we send EU customer data to this vendor. The residency verdict assumes we do. If we don't, the rule's impact changes, but §2 would still be non-compliant as written.
2. **Liability cap:** I read the gross-negligence carve-out as removing the cap for that scenario, which favors us. For data breaches without gross negligence, the 12-month cap applies. The policy's "cap excludes data breach scenarios" wording is ambiguous, so legal should confirm this reading.
3. **Governing law:** California is not named in the policy's examples, but I treated it as "similar" because it has a recognised data protection regime. This is a judgment call that legal may want to confirm.
4. **Observations that are not policy violations:**
   - Audit is limited to once per calendar year.
   - Auto-renewal requires 120 days' notice of non-renewal. This is separate from the 90-day termination for convenience.
   - Neither clause breaches the stated thresholds.
5. **Missing evidence:** Schedule A, any data processing addendum, and any transfer mechanisms (e.g., SCCs) were not provided. They could change the residency and breach analysis if they exist and override the MSA.

I have not opened any issues or contacted the vendor. These are recommendations only.

## globex-messaging.md

# Contract compliance review: globex-messaging.md

Counterparty: Globex Messaging Inc. Effective 2026-01-15.

| Rule | Verdict | Exact clause quoted |
|---|---|---|
| Data residency | **Compliant** | §2: "All customer data will be processed exclusively within the European Economic Area (EEA). Globex will not transfer customer data outside the EEA without the customer's prior written consent." |
| Audit rights | **Compliant** | §3: "The customer may request an audit of Globex's security controls on 30 days' written notice, not more than twice per calendar year." |
| Termination | **Compliant** | §4: "The customer may terminate for convenience on 60 days' written notice." |
| Liability cap | **Compliant** (policy wording is ambiguous, see note 1) | §5: "Globex's aggregate liability is capped at the fees paid in the 12 months preceding the claim. The cap does not apply to liability for data breach, gross negligence, or wilful misconduct." |
| Subprocessors | **Compliant** | §6: "Globex will provide the customer with at least 30 days' written notice before engaging any new subprocessor." |
| Breach notification | **Compliant** (trigger wording caveat, see note 2) | §7: "Globex will notify the customer within 24 hours of detecting a confirmed security incident affecting the customer's data." |
| Governing law | **Compliant** | §8: "This Agreement is governed by the laws of England and Wales." |

No rule is silent in this contract.

## Notes on borderline points

1. **Liability cap.** The cap is set at 12 months of fees, which meets the minimum. The policy says a violation occurs if the "cap excludes data breach scenarios." §5 carves data breach out of the cap, so breach liability is uncapped. I read that as favourable to us and as meeting the policy's intent. A purely literal reading of the policy phrase could be taken the other way, so the policy owner should confirm the intended meaning.
2. **Breach notification trigger.** The 24-hour window is well inside the 72-hour limit. However, the clock runs from detecting a *confirmed* security incident. The policy measures from detecting a *breach*. If Globex takes time to "confirm" an incident, notice could arrive later than 72 hours after first detection. The contract does not define "confirmed" or "security incident," and I can't tell from the text how Globex would apply them.
3. **Audit wording.** The customer "may request" an audit, which is not an unconditional right to audit. The text doesn't say Globex must grant the request. The contract meets the policy's stated tests (an audit clause exists, with 30 days' notice), so I don't count this as a violation.
4. **Missing document.** §1 refers to an Order Form that was not provided. If it contains terms that override or add to the above, such as fees, locations or subprocessor lists, this review does not cover them.

## Violations ranked by risk

**No violations found** against the seven policy rules.

Ranked watch items, which are not violations:
1. Breach notification: the "confirmed security incident" trigger (note 2). This is the only one that could affect real-world compliance with the 72-hour requirement.
2. Liability cap: ambiguous policy wording (note 1). This needs a policy clarification, not a contract change.
3. Audit rights: "may request" phrasing (note 3). Low risk.

## Suggested actions (recommendations only)
- Ask Globex to change §7 to run the clock from *detection* of a suspected or actual breach, or to define "confirmed."
- Ask the policy owner to clarify the liability-cap breach wording.
- Obtain and review the Order Form.

## sirius-storage.md

# Compliance Review: `sirius-storage.md`

**Counterparty:** Sirius Storage SDN BHD | **Effective:** 2025-11-12 | **Service:** Object storage and archival

| Rule | Verdict | Exact clause quoted |
|---|---|---|
| Data residency | **Violation** | §2: "Customer data is stored in Sirius's data centres in Malaysia and Singapore. Sirius may relocate data between its facilities at its sole discretion for operational reasons." |
| Audit rights | **Violation** | §3: "The customer may, on not less than 180 days' notice and not more than once every two years, conduct an audit of Sirius's security controls. All audit costs are borne by the customer." |
| Termination | **Violation** | §4: "This Agreement has an initial term of 5 years and renews automatically for successive 5-year terms unless either party gives notice of non-renewal at least 365 days before the end of the then-current term. Termination for convenience is not permitted during the initial term." |
| Liability cap | **Violation** | §5: "Sirius's aggregate liability under this Agreement is capped at three (3) months of fees paid. This cap applies to all claims, including those arising from data breach or loss." |
| Subprocessors | **Violation** | §6: "Sirius may engage any subprocessor it deems appropriate without prior notice to or consent from the customer." |
| Breach notification | **Violation** | §7: "Sirius will notify the customer of confirmed security incidents in due course, taking into account the nature and circumstances of the incident." |
| Governing law | **Compliant** (judgment call, see note) | §8: "This Agreement is governed by the laws of Malaysia." |

## Notes on the verdicts
- **Data residency:** The contract never mentions EU data. It places all data in Malaysia and Singapore and lets Sirius move it freely. That matches the policy's violation test: a clause allowing APAC processing, plus silence on EU residency. **Missing evidence:** whether any EU customer data is actually sent to Sirius. If none is, the practical exposure is lower, but the contract still doesn't comply as written.
- **Breach notification:** "Confirmed" incidents only and "in due course" give no specific window. The policy treats that as a violation, and the trigger is also narrower than "detecting a breach."
- **Governing law:** Malaysia isn't on the policy's named list. I'm treating it as compliant because the policy only flags jurisdictions "without recognised data protection regime," and Malaysia has a statutory regime (the Personal Data Protection Act 2010, from my general knowledge, not from the provided documents). The "mature" and "weak enforcement" language is a judgment call, so I recommend Legal confirm.

## Violations ranked by risk
1. **Data residency (§2):** Highest regulatory exposure. Unrestricted relocation outside the EU could mean unlawful transfers of EU data, with no contractual control over where data sits.
2. **Breach notification (§7):** No deadline and a "confirmed only" trigger. This could prevent us from meeting our own regulatory notification duties, such as the 72-hour GDPR deadline.
3. **Liability cap (§5):** 3 months of fees against a 12-month minimum, and it explicitly covers data breach and loss. Recovery would be minimal in the scenarios that matter most.
4. **Subprocessors (§6):** No notice or consent. We can't vet or object to new parties handling our data, which compounds the residency problem.
5. **Audit rights (§3):** 180 days' notice (limit 90), one audit every two years, and customer-paid. This makes verifying controls impractical.
6. **Termination (§4):** A 5-year lock-in with a 365-day non-renewal window and no termination for convenience. This is a serious commercial and lock-in risk, but it carries less direct data-protection harm than items 1–5.

## Recommended actions (not performed)
- Open a compliance issue for `sirius-storage.md` covering six violations.
- Block or escalate before any EU customer data goes to this vendor.
- Send redline requests to Sirius for §§2–7. Ask Legal to confirm the §8 judgment call.
