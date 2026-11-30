# Video Script Samples

These are real completed video scripts that demonstrate the correct format and writing style. Use these as a reference when generating new scripts.

---

## Sample 1: Protect [your app] Property Values in [Product Admin Console]

**Title:** Protect [your app] Property Values in [Product Admin Console]  
**Short Description:** Shows how [Deployment Platform] enables you to protect application property values by displaying the property name, but not its value, in [Product Admin Console].  
**Technical Writer:** [Technical Writer Name]

| Section | Voice over | Action on screen |
|---------|-----------|------------------|
| Introduction | Hi there! Today, we're going to talk about protecting [your app] property values in [Deployment Platform] through [Product Admin Console]. This is a crucial step for ensuring the security of your application's sensitive information. These protected application values are encrypted and stored in the platform's secrets manager. Before you begin, make sure you have the prerequisites in place. You need: An active [Your Platform] account. A deployed application. Access to [Deployment Platform]. | Standard CX intro |
| 1 | Now, sign into [Your Platform] and go to [Product Admin Console]. Under Applications, click your desired application that you want to protect property values. Then, select Manage Application. On the Settings page, click the Properties tab. Depending on how many properties you want to protect at once, you can click Table view to protect properties one at a time, or click Text View to protect multiple properties. For example, click Table View. In the New Key field, add a property to protect, for example: environment. Then, in the New Value field, add the value for that property, for example: production. Repeat the same process to add other properties. | Sign in to [Your Platform] and navigate to [Product Admin Console]. Under Applications, click the target application. Select Manage Application. Click the Properties tab. Click Table View. In the New Key field, type "environment". In the New Value field, type "production". |
| 2 | Now, to protect a specific property value, click Protect, and then Protect Value to confirm. Before you proceed, choose from one of these options: If your application has already been deployed, click Apply Changes. Otherwise, click Deploy Application. For our example, we'll click Apply Changes. And you are done! In the Properties tab, the values for properties that you just protected are now no longer visible to you or any other user. | Click Protect next to the property. Click Protect Value to confirm. Click Apply Changes. Show the Properties tab with values hidden. |
| 3 | After you protect a property value, you can't retrieve it. However, you can replace the protected property value with a new protected value. In the Table View, click the menu icon next to the protected value that you want to replace. Click Replace protected value. Enter a new value in the field, and then click Apply, and then Apply changes. And you are all set to protect your property values. | In Table View, click the menu icon next to the protected property. Click Replace protected value. Enter a new value. Click Apply, then Apply Changes. |
| Outro | Thank you for watching and see you in the next video. | Standard CX outro |

---

## Key Observations from Sample 1

**What this sample demonstrates:**

1. **Introduction row:** Starts with "Hi there!" greeting, explains what the video covers, lists prerequisites as part of the voice over, and maps to "Standard CX intro" on screen.

2. **Numbered rows:** Each row covers a logical group of steps. The voice over guides the viewer through what to do and why. The Action on screen column provides precise UI instructions for the video production team.

3. **Outro row:** Voice over is exactly `Thank you for watching and see you in the next video.` Action on screen is `Standard CX outro`.

4. **Tone:** Conversational and friendly ("Hi there!", "And you are done!", "And you are all set"). Uses "you" for user actions.

5. **Format:** 3 rows of content + Introduction + Outro = 5 total rows. Adapt the number of content rows to match the number of procedure sections in the source .adoc file.

---

## Format Checklist (Verify Before Submitting)

- [ ] Table has exactly 3 columns: `Section | Voice over | Action on screen`
- [ ] First row Section value: `Introduction`
- [ ] Middle row Section values: Sequential numbers (1, 2, 3...)
- [ ] Last row Section value: `Outro`
- [ ] Introduction Action on screen: `Standard CX intro`
- [ ] Outro Action on screen: `Standard CX outro`
- [ ] Outro Voice over text is exactly: `Thank you for watching and see you in the next video.`
- [ ] Voice over column total: 300–400 words
- [ ] Action on screen column: Specific UI instructions (not just descriptions)
- [ ] No PII in voice over or action on screen text
