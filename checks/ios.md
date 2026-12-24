# iOS · App Store

Check only what applies. **Practice** means a suggested test, not a store requirement. [Source notes](../references/apple.md)

## Can Apple get in?

- [ ] **IOS-01** For gated features, test the reviewer path from a fresh install. Supply a working demo account or approved alternative. No code should go to your phone. [2.1](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-02** Check that production services respond and review access unlocks paid features without a real charge. [2.1](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-03** Compare Review Notes with the release. Explain non-obvious features and changes. Include steps, sample data and any required QR code or hardware instructions. [2.1](https://developer.apple.com/app-store/review/guidelines/)

## Does it work?

- [ ] **IOS-04** Check real-device release results for a clean install and, for updates, an upgrade that preserves saved data. [Practice](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-05** Deny each permission, go offline and retry. Verify recovery without crashes, endless spinners or unusable unrelated features. [Practice](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-06** Follow reachable routes for placeholders, broken links and unfinished screens. Use TestFlight for beta builds. [2.1–2.2](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-07** Identify value beyond a web wrapper. Check feature flags against the listing and review notes for hidden or undocumented functionality. [2.3.1/4.2](https://developer.apple.com/app-store/review/guidelines/)

## What are you asking for?

- [ ] **IOS-08** Trace the first useful action. If the app lacks significant account-based features, make it available without login. [5.1.1(v)](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-09** For every mandatory personal field, identify the core functionality or legal obligation that needs it. Make the rest optional. [5.1.1](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-10** For social login to the primary account, check exceptions first. Otherwise verify an equivalent privacy-preserving option: limited data, email hiding and no ad tracking without consent. Sign in with Apple is one option. [4.8](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-11** If account creation is supported, trace deletion from inside the app. A web finish must lead directly to deletion. Deactivation alone is not enough. Check regulated exceptions. [Deletion](https://developer.apple.com/support/offering-account-deletion-in-your-app/)
- [ ] **IOS-12** Locate an accessible privacy policy link in the app and in App Store Connect, even if nothing is collected. [5.1.1](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-13** Compare actual SDK configuration and data flows with App Privacy answers, including data linked to users and tracking. Check applicable privacy manifests and required reasons. [Privacy](https://developer.apple.com/app-store/app-privacy-details/)
- [ ] **IOS-14** Match sensitive API use to clear purpose strings. Where Apple's tracking definition applies, verify ATT authorization precedes tracking and denial is respected. [5.1.1–2](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-15** Before sharing personal data with third-party AI, identify the recipient and data, explain the use and obtain explicit permission. Check what happens on refusal. [5.1.2](https://developer.apple.com/app-store/review/guidelines/)

## Can people share content?

- [ ] **IOS-16** For user-generated content, check filtering, reporting and blocking abusive users. Check AI creation and sharing against current scope; an AI dependency alone does not prove a public feed. [1.2](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-17** For these services, find published contact details and evidence someone handles reports promptly. [1.2](https://developer.apple.com/app-store/review/guidelines/)

## Are you charging money?

- [ ] **IOS-18** For paid apps or in-app purchases, confirm the Account Holder accepted the current Paid Apps Agreement in App Store Connect. [Agreement](https://developer.apple.com/help/app-store-connect/manage-agreements/sign-and-update-agreements)
- [ ] **IOS-19** Trace digital unlocks to in-app purchase. Check storefront, product category, applicable entitlements and exceptions before flagging other payment paths. [3.1](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-20** Verify the first purchase of each type accompanies a new app version. Confirm submission status for new subscriptions and groups in App Store Connect. [Submission](https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/submit-an-in-app-purchase/)
- [ ] **IOS-21** Check sandbox results for purchase, cancellation, expiration and restoring eligible purchases. Confirm entitlements after relaunch. [Practice](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-22** On yearly plans, make the amount actually billed the most prominent price, not the monthly equivalent. [Pricing](https://developer.apple.com/app-store/subscriptions/)
- [ ] **IOS-23** Before confirmation, show benefits, billing period, trial or discount end and the full renewal cost. Compare localized prices with the store products. [Renewal](https://developer.apple.com/app-store/subscriptions/)
- [ ] **IOS-24** For auto-renewing subscriptions, check working Terms of Use and Privacy Policy links in the app and metadata. [Terms](https://developer.apple.com/app-store/subscriptions/)

## Ready to submit?

- [ ] **IOS-25** Compare the actual archive's Xcode and iOS SDK versions with the submission date's requirements. Do not confuse SDK with minimum supported iOS. [Build](https://developer.apple.com/news/upcoming-requirements/)
- [ ] **IOS-26** Match screenshots to real screens, identify paid extras and confirm rights to artwork, media and other content. [2.3/5.2](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-27** Confirm whether the standard Apple license or a custom EULA applies. Do not flag a missing custom EULA by itself. Check any displayed link. [Practice](https://developer.apple.com/app-store/review/guidelines/)
- [ ] **IOS-28** Compare age rating responses with current features. Verify reviewer contact details and open every listing link, including Support. [2.1/2.3](https://developer.apple.com/app-store/review/guidelines/)
