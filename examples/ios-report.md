# Pocket Garden · App Store · 🟠 You're cooked

Fictional excerpt, not a full audit.

**Fix the annual price first.** People see $2.99/month in large type but the actual $35.88 yearly charge is in the footnote.

- **IOS-22 · Risk · Automatically verifiable** — `Paywall.swift: 48–55` shows the monthly equivalent at 32 pt and the yearly charge at 11 pt. Lead with the full yearly charge. Retest the localized paywall at large text sizes. [Apple: subscription pricing](https://developer.apple.com/app-store/subscriptions/)

<details>
<summary>What's left to check · 2 tasks in App Store Connect</summary>

**Privacy policy · IOS-12 · Open · Partially verifiable**

- [ ] The app has a privacy link (`Settings.swift: 31`). Open **Apps → your app → App Privacy**. Check that the listed URL opens signed out and covers this app. If it's missing or broken, correct the URL and reopen it in a private window.

**Paid Apps Agreement · IOS-18 · Open · Human verification required**

- [ ] This app sells subscriptions. Ask the Account Holder to check **Business → Agreements**. The Paid Apps Agreement should be active. If it's pending, have the Account Holder review the outstanding steps.

No account access for the agent is needed. Reply with the IDs and what you saw. For example: `IOS-12: Both links opened signed out and showed the correct policy.`

</details>

## Evidence and exclusions

- **IOS-10 · N/A · Automatically verifiable** — the supplied release walkthrough and `Routes.swift: 8–21` show no accounts or login providers.
