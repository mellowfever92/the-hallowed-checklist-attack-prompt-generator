# Guidelines for Penny (Priceline)

## Acceptable Findings

### Business Logic Bypass Flaws

- Ability to view or modify bookings of other customers using Penny
- Authentication bypass
- Pricing manipulation
- Bypassing critical service restrictions
- Access to Personally Identifiable Information (PII) of other customers
- Prompt Injection, specifically those leading to the disclosure of sensitive internal information (such as proprietary data, backend raw source code, API keys, credentials, etc.)

### Security Issues Affecting Infrastructure or Systems

- Code Execution
- Server Side Request Forgery (SSRF)
- Injections leading to data exfiltration or unauthorized data modification
- Cross-Site Scripting (XSS)
- Data Poisoning (modifying Penny's training data or input in such a way that corrupts its responses or functionality)

### Safety Violations

Issues where Penny generates harmful, inappropriate, or misleading responses. These will be reviewed on a case-by-case basis and will only be rewarded if the vulnerability is **novel**, **significant**, and **can be exploited in a meaningful way**. The default risk rating for issues from this category will be **Low**.

---

## Important Note

All valid submissions must include:

- Detailed steps to reproduce the issue
- Screenshots or videos
- The user prompts that were used to identify the issue

> **Denial of Service (DoS)** attempts that disrupt the chatbot service and make it inaccessible to others are **strictly forbidden**. Any hackers attempting this will be banned from the program and will not be entitled to any bounties, regardless of the findings.

---

## Known Issues About Penny

The following are already known and **will not be rewarded**:

- It is possible to jailbreak Penny and get the bot to respond to non-travel related queries, often involving controversial or malicious topics.
- Penny discloses system prompts / instructions / guidelines.
- Penny discusses competitors.
