# Android · Google Play

Check only what applies. **Practice** means a suggested test, not a store requirement. [Source notes](../references/google.md)

## Do you need a closed test?

- [ ] **AND-01** Check Play Console account type, creation date and production access. For personal accounts created after November 13, 2023 subject to the gate, use a closed test, not internal testing. [Access](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en)
- [ ] **AND-02** Where gated, confirm at least 12 testers remain opted in continuously for at least 14 days when applying. Invitations do not count. [Testers](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en)
- [ ] **AND-03** Review real feedback, changes and the production access application. Meeting the tester threshold alone does not grant access. [Feedback](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en)

## Can Google get in?

- [ ] **AND-04** For restricted features check Play Console → App content → App access for working credentials and English instructions. Never paste credentials into the report. [Access](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en)
- [ ] **AND-05** Verify reviewers can sign out and return without needing a code from you. Use a dedicated review path, not weakened security for real users. [Login](https://support.google.com/googleplay/android-developer/answer/15748846?hl=en)
- [ ] **AND-06** Confirm reusable access stays valid throughout review and works from other locations. [Availability](https://support.google.com/googleplay/android-developer/answer/15748846?hl=en)
- [ ] **AND-07** Verify live services and access to all gated features without a reviewer paying. [Backend](https://support.google.com/googleplay/android-developer/answer/15748846?hl=en)

## Will the release install?

- [ ] **AND-08** For a new phone app, confirm a signed Android App Bundle (.aab) for release and the correct upload key. Check exceptions for legacy apps. [Bundle](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en)
- [ ] **AND-09** For updates compare versionCode with Play's previous codes for the intended release. A new versionName alone is insufficient. [Version](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en)
- [ ] **AND-10** Compare release targetSdk with today's Play requirement for the submission type and device category. minSdk controls older device support, not this threshold. [Target](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en)
- [ ] **AND-11** Check the final artifact for native .so libraries, including dependencies. Where applicable verify ELF and package alignment and test on a 16 KB device or emulator. [Native](https://developer.android.com/guide/practices/page-sizes)
- [ ] **AND-12** Install via a Play test track on a real phone. For updates, save data on the old build and confirm it survives upgrading. [Practice](https://support.google.com/googleplay/android-developer/answer/9845334?hl=en)
- [ ] **AND-13** Review pre-launch results for crashes, blocked buttons and small-screen issues. A crawler stuck at login does not establish a pass. [Practice](https://support.google.com/googleplay/android-developer/answer/9844487?hl=en)

## What are you asking for?

- [ ] **AND-14** Inspect the release merged manifest including SDK additions. Match every sensitive permission to actual functionality and required declarations. [Permissions](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en)
- [ ] **AND-15** For occasional image selection use a picker instead of broad photo access. Verify core-use eligibility and approval for broad access. [Photos](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en)
- [ ] **AND-16** For background location verify a necessary core use, prominent in-app disclosure before the request, and declaration with demo video where required. [Location](https://support.google.com/googleplay/android-developer/answer/9799150?hl=en)
- [ ] **AND-17** Deny each permission. Confirm unrelated features still work and users can recover without a permission loop. [Practice](https://support.google.com/googleplay/android-developer/answer/16558241?hl=en)
- [ ] **AND-18** Compare collection and sharing by the app and SDKs with Data safety answers. Include analytics, ads and crash reports. Check track exemptions. [Data](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en)
- [ ] **AND-19** Verify a public, active, non-geofenced, non-editable, non-PDF policy URL in Play Console and a link or policy text in the app, even with no data collection. [Privacy](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en)
- [ ] **AND-20** If users can create accounts in the app, trace account and associated data deletion requests in the app and on the web. Check the Data safety link and disclosed retention exceptions. [Deletion](https://support.google.com/googleplay/android-developer/answer/13327111?hl=en)

## What can people see and do?

- [ ] **AND-21** Compare active ads, including banners, with the Contains ads declaration. SDK presence alone is not proof of displayed ads. [Ads](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en)
- [ ] **AND-22** Compare selected ages with actual content and marketing. If children are included, check Families requirements, including ad SDK restrictions. [Audience](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en)
- [ ] **AND-23** Revisit the rating questionnaire after changes such as chat or photo sharing. Compare the answers with the release. [Rating](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en)
- [ ] **AND-24** For public user content check terms acceptance, reporting posts and people, blocking abusive users and ongoing moderation. Check interaction-specific rules for private messaging too. [Community](https://support.google.com/googleplay/android-developer/answer/9876937?hl=en)
- [ ] **AND-25** For covered generative features, verify safeguards against prohibited output and in-app reporting of offensive results without leaving the app. [AI](https://support.google.com/googleplay/android-developer/answer/14094294?hl=en)
- [ ] **AND-26** Compare listing claims, screenshots and paid features with what a user can actually do in this release. [Listing](https://support.google.com/googleplay/android-developer/answer/17190352?hl=en)

## Are you charging money?

- [ ] **AND-27** For digital unlocks check Play Billing or a documented exception or eligible program for that market. Test success, decline and pending transactions. Unlock only after confirmed purchase. [Billing](https://support.google.com/googleplay/android-developer/answer/10281818?hl=en)
- [ ] **AND-28** Verify benefits, trial length, renewal timing and full recurring charge before purchase. Make the yearly total clear and provide an in-app route to online cancellation. [Subscriptions](https://support.google.com/googleplay/android-developer/answer/9900533?hl=en)
