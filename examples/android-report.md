# Frame Diary · Google Play · 🔴 You're toast

Fictional excerpt, not a full audit.

**Fix reviewer access first.** The reviewer can't sign back in without a text message sent to you.

- **AND-05 · Blocker · Automatically verifiable** — release test `review-login.md: 12` stops at SMS on the second sign-in. Provide a reusable review account that doesn't depend on your phone. Keep ordinary user security intact. Test twice from another device. [Google: app access](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en)

<details>
<summary>What's left to check · 2 tasks in Play Console</summary>

**Closed testing · AND-02 · Open · Partially verifiable**

- [ ] The supplied closed track shows 12 testers today. For this gated account, check **Dashboard → production access**. Confirm at least 12 testers have stayed opted in continuously for 14 days. If not, keep testing until the requirement is met.

**Ads · AND-21 · Open · Human verification required**

- [ ] No ads declaration or release walkthrough was supplied. Compare **App content → Ads** with the release configuration and screens, including banners. If they differ, correct the declaration. A single ad-free session isn't proof there are no ads.

If you can't see a setting, ask the account owner to confirm it. Reply with each ID and the result, not credentials.

</details>

## Evidence and exclusions

- **AND-09 · Pass · Automatically verifiable** — `app/build.gradle.kts: 18` sets release versionCode to 43. The supplied Play export lists 42 as the highest prior code.
