# Video Script: Generating App Diagnostics and Analyzing with AI

**Title:** Generating App Diagnostics and Analyzing with AI in [Cloud Platform] 2.0
**Short Description:** Shows how to use the [your company] diagnostics agent in [Cloud Platform] 2.0 to generate app diagnostics and analyze them with AI for intelligent, actionable troubleshooting insights.
**Video destination:** Help topic
**Slack channel:** #[your-team]-video-

---

| Section | Voice over | Action on screen |
|---------|------------|------------------|
| Introduction | Hi there! Today, we're going to look at how to troubleshoot apps deployed to [Cloud Platform] 2.0 using the [your company] diagnostics agent. By the end of this video, you'll know how to generate app diagnostics, download them for manual review, and run an AI analysis to get intelligent insights about your app. | Standard intro |
| 1 | Before you begin, make sure you have the prerequisites in place. You need an active [Your Platform] account with an app deployed to [Cloud Platform] 2.0, and the appropriate permissions to access [Admin Console] and the Diagnostics feature. | Show [Your Platform] login screen |
| 2 | To get started, sign in to [Your Platform] and go to [Admin Console]. Select Applications from the navigation menu, then click the name of the app you want to troubleshoot. | Sign in to [Your Platform], navigate to [Admin Console], click Applications, then select an app |
| 3 | In the app's navigation menu, select Diagnostics. From the dropdown list, choose an active replica. You must select a running replica before you can generate diagnostics. | In the app navigation, click Diagnostics, then select an active replica from the dropdown |
| 4 | Now click the Analyze and Troubleshoot dropdown. You have two options: Generate App Diagnostics, or Analyze with AI. Let's look at each one. | Click the Analyze & Troubleshoot dropdown to show both options |
| 5 | If you select Generate App Diagnostics, the system creates a downloadable archive of your app's diagnostic data. Click Download to save the file. The archive contains two key assets: thread dumps, which are snapshots of all running threads in a replica, and a Diagnostic Information Analysis File — or DIAF — which captures detailed runtime data. Keep in mind, the DIAF doesn't replace your application logs. | Select Generate App Diagnostics, then click Download to show the downloaded archive |
| 6 | If you want a faster path to answers, select Analyze with AI. The system generates the app diagnostics and runs an AI analysis at the same time. When the analysis is ready, click View Analysis to open the results. The AI identifies root causes and recommends actions based on the DIAF data. | Select Analyze with AI, wait for the analysis to complete, then click View Analysis to show the analysis page |
| 7 | A few things to keep in mind: [Cloud Platform] 2.0 retains app diagnostics for 30 days or up to 150 MB, whichever comes first. Check the Considerations and Limitations section of the documentation for the full list of constraints. | Show the Considerations and Limitations section or a summary slide |
| Outro | Thank you for watching and see you in the next video! | Standard outro |
