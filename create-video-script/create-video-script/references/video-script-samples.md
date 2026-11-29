# Video Script Sample

This is a complete example of a finished video script. Use it to calibrate the format, tone, and level of detail expected in each column.

---

## Script Metadata

| Field | Value |
|---|---|
| **Title** | Protect App Property Values in [Your Product] |
| **Short Description** | Shows how [your platform] enables you to protect application property values by displaying the property name, but not its value, in [your management UI]. |
| **Technical Writer** | [Your Name] |
| **Org ID** | _(fill in)_ |
| **Username** | _(fill in)_ |
| **Password** | _(fill in)_ |
| **Is 2FA enabled?** | _(fill in)_ |
| **Video destination** | Help topic, in-app, developer docs |
| **Slack channel** | #video-team |
| **Stakeholders** | List all stakeholders who will be part of the final approval (writers, PMs). All stakeholders should be added to the Slack channel. |

**Production can't start until these steps have been taken:**

- [ ] Your script has been approved by the editorial team
- [ ] Action On Screen column has accurate and clear instructions
- [ ] Your test environment is functional and has presentable data
- [ ] Final title and short description filled out
- [ ] All stakeholders have given feedback on the script

---

## Script

| Section | Voice over | Action on screen |
|---|---|---|
| Introduction | Hi there! Today, we're going to talk about protecting app property values in [your platform] through [your management UI]. This is a crucial step for ensuring the security of your application's sensitive information. These protected application values are encrypted and stored in the platform's secrets manager. | Standard intro |
| 1 | Before you begin, make sure you have the prerequisites in place. You need: an active platform account, a deployed application, and access to the deployment runtime. | Slide presentation |
| 2 | **ADD PROPERTIES** — Now, sign in to [your platform] and go to [your management UI]. Under Applications, click the application whose property values you want to protect. Then, select **Manage Application**. On the Settings page, click the **Properties** tab. Depending on how many properties you want to protect at once, you can click **Table View** to protect properties one at a time, or click **Text View** to protect multiple properties. For example, click **Table View**. In the **New Key** field, add a property to protect, for example: `environment`. Then, in the **New Value** field, add the value for that property, for example: `production`. Repeat the same process to add other properties. | Sign in to [your platform] and navigate to [your management UI]. Show the action to add properties and their values. |
| 3 | **PROTECT PROPERTY VALUES** — Now, to protect a specific property value, click **Protect**, and then **Protect Value** to confirm. Before you proceed, choose from one of these options: if your application has already been deployed, click **Apply changes**; otherwise, click **Deploy Application**. For our example, we'll click **Apply Changes**. And you are done! In the Properties tab, the values for properties you just protected are now no longer visible to you or any other user. | Show the action to protect property values. |
| 4 | **REPLACE A PROTECTED PROPERTY VALUE** — After you protect a property value, you can't retrieve it. However, you can replace the protected property value with a new protected value. In the Table View, click the icon next to the protected value that you want to replace. Click the menu icon next to the value and then click **Replace protected value**. Enter a new value in the field, and then click **Apply**, and then **Apply changes**. And you are all set to protect your property values. | Show the action to replace a protected property value. |
| Outro | Thank you for watching and see you in the next video. | Standard outro |
