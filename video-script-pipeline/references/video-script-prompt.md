# Video Script Generation Prompt

## Instructions

Review the .adoc page content and when you detect that the content is eligible for video, create the video script.

---

## Video Eligibility Criteria

- **Complexity:** A concept or procedure is hard to explain or visualize using text alone.
- **Procedure Flow:** A complex procedure (how-to guide, task steps) has multiple steps or crosses different products and UIs.
- **Length:** A topic takes many pages of text to explain, but isn't difficult to grasp.

---

## General Guidelines

- Assuming that the video will run about 150 words per minute, aim for a video of 2 minutes, or a script of 400 words or less.
- The script will be read by an off-screen narrator. Think of the narrator as a friend explaining the information in the help topic.
- Don't name the video or reference a video's name.
- Avoid repetition of words, phrases, and information.

---

## Style

- Write simple, declarative sentences (subject, verb, object).
- Avoid long introductory phrases.
- Use a friendly, a bit casual, and helpful tone, without being too chatty.
- Avoid using the verbs "enabling" and "ensuring," which are weak verbs.
- Don't use permissive language ("lets the user" or "allows the user to...").
- Remove participle phrases and dangling modifiers at the ends of sentences.
- Use adverbs and adjectives very sparingly.
- Introduce the topic that the video covers.
- Give 2-3 learning objectives.
- In small, easy-to-understand increments, guide the viewer through the concept or task.
- Write mainly in the second person by using "you" sentences that address the viewer to explain user actions or benefits.
- Write in the third person sparingly by using "we" sentences only to refer to the product.
- Limit tech jargon to what's necessary, and use clear, conversational language.
- End the script with the outro Voice over text: **"Thank you for watching and see you in the next video."** Do not add anything after that phrase.

---

## Required Script Format

All scripts MUST use the 3-column table format. Do NOT use plain text or a different structure.

| Section | Voice over | Action on screen |
|---------|-----------|------------------|
| Introduction | [Greeting + topic overview + 2-3 learning objectives] | Standard CX intro |
| 1 | [Step-by-step narrator script for first procedure section] | [UI instructions for video team] |
| 2 | [Step-by-step narrator script for second procedure section] | [UI instructions for video team] |
| 3 | [Continue as needed...] | [UI instructions for video team] |
| Outro | Thank you for watching and see you in the next video. | Standard CX outro |

**Section column rules:**
- First row: `Introduction`
- Middle rows: Numbers only (`1`, `2`, `3`...) — not "Step 1" or "Section 1"
- Last row: `Outro`

**Action on screen column rules:**
- Introduction: `Standard CX intro`
- Middle rows: Specific UI instructions (e.g., "Click Applications", "Select Manage Application")
- Outro: `Standard CX outro`

---

## Example Script 1: Protect [your app] Property Values

| Section | Voice over | Action on screen |
|---------|-----------|------------------|
| Introduction | Hi there! Today, we're going to talk about protecting [your app] property values in [Deployment Platform] through [Product Admin Console]. This is a crucial step for ensuring the security of your application's sensitive information. These protected application values are encrypted and stored in the platform's secrets manager. Before you begin, make sure you have the prerequisites in place. You need: An active [Your Platform] account. A deployed application. Access to [Deployment Platform]. | Standard CX intro |
| 1 | Now, sign into [Your Platform] and go to [Product Admin Console]. Under Applications, click your desired application that you want to protect property values. Then, select Manage Application. On the Settings page, click the Properties tab. Depending on how many properties you want to protect at once, you can click Table view to protect properties one at a time, or click Text View to protect multiple properties. For example, click Table View. In the New Key field, add a property to protect, for example: environment. Then, in the New Value field, add the value for that property, for example: production. Repeat the same process to add other properties. | Sign in to [Your Platform]. Navigate to [Product Admin Console]. Click the target application. Select Manage Application. Click the Properties tab. Click Table View. Enter a key and value. |
| 2 | Now, to protect a specific property value, click Protect, and then Protect Value to confirm. Before you proceed, choose from one of these options: If your application has already been deployed, click Apply Changes. Otherwise, click Deploy Application. For our example, we'll click Apply Changes. And you are done! In the Properties tab, the values for properties that you just protected are now no longer visible to you or any other user. | Click Protect. Click Protect Value. Click Apply Changes. Show the Properties tab with values hidden. |
| 3 | After you protect a property value, you can't retrieve it. However, you can replace the protected property value with a new protected value. In the Table View, click the menu icon next to the protected value that you want to replace. Click Replace protected value. Enter a new value in the field, and then click Apply, and then Apply changes. And you are all set to protect your property values. | Click the menu icon next to the protected property. Click Replace protected value. Enter a new value. Click Apply, then Apply Changes. |
| Outro | Thank you for watching and see you in the next video. | Standard CX outro |

---

## Example Script 2: Review [your app] Versioning

| Section | Voice over | Action on screen |
|---------|-----------|------------------|
| Introduction | Hey there! Today, we're going to talk about reviewing [your app] versioning for [Deployment Platform] using [Product Admin Console]. Application versioning allows you to view the configuration change history of the app, make updates to a deployed application, view application statuses, and roll back the configurations to earlier versions. Before you begin, make sure you have the prerequisites in place. You need: A [Your Platform] account. A deployed application to [Deployment Platform]. | Standard CX intro |
| 1 | Now, sign into [Your Platform] and go to [Product Admin Console]. In the navigation menu, click Applications, and select an application deployed to [Deployment Platform]. Then, select Manage Applications. On the management panel, under Settings, click the Configuration button. The Configuration page displays the configuration history about the application. The Config changes tab displays each change to the successfully deployed application configuration. The All changes tab displays a history of versions created from the configuration deployment. | Sign in to [Your Platform]. Navigate to [Product Admin Console]. Click Applications. Select the target application. Select Manage Applications. Click the Configuration button. Show the Config changes and All changes tabs. |
| 2 | On the Settings page for the application, you can make these changes to a deployed configuration: Upload a new application package. Make changes to the deployment target and resource allocation. Modify values for Ingress and Properties. Once your changes are made, click Apply Changes. At the top of the Settings page, a status bar appears. | Show the Settings page. Demonstrate uploading a new package, modifying deployment settings, and clicking Apply Changes. Show the status bar. |
| 3 | After you have applied the configuration changes for the application, click View Status to view the status for each replica in the deployment. Once the configuration is successfully applied and deployed, the message "Desired configuration applied successfully" appears at the top of the screen. If you deploy a configuration that has issues, you can roll back to a previous successful version. In the Config changes history, select the version to which to roll back. Click Apply Changes. The configuration moves to the top of the list in the Config changes history and displays the new deployment date. | Click View Status. Show the replica status view. Show the success message. In Config changes history, select a previous version. Click Apply Changes. Show the updated list. |
| Outro | Thank you for watching and see you in the next video. | Standard CX outro |
