# Release Notes by Month

The Release Notes by Month (`quick-refs/by-date-index.adoc`) page on your documentation site indicates which releases went out every day. This index helps customers and internal teams track releases across all products.

The release notes by-date index is usually updated every day since some subteams have multiple releases going out daily. Rather than creating multiple PRs across all subteams of the docs team, one of the writers creates a PR for everyone to use to avoid merge conflicts.

> **Note**: Don't add deprecated (superseded) release note versions to the `by-date-index` file.

## Process

After merging your product's release notes:

### Create a By-Date PR If One Doesn't Exist Yet

If a release notes by-date PR has not already been created:

1. Fetch origin for the release notes repo.
2. Create a branch off of the latest branch.
3. Add your release to the `by-date-index.adoc` under the `quick-refs` folder, following alphabetical order.  
   Include only the product/feature and the version number in the link text. Don't include "release notes", "release", or "version".
4. Save and commit your changes.
5. Create the PR and assign yourself on GitHub.
6. Notify your team that the PR exists and is ready for them to fetch and add their by-date information.

### Add to the Existing By-Date PR If One Already Exists

If a by-date PR has already been created for the group:

1. Check out that branch.
2. Fetch origin for that branch.
3. Add your release to the `by-date-index.adoc` under the `quick-refs` folder, following alphabetical order.  
   Include only the product/feature and the version number in the link text. Don't include "release notes", "release", or "version".
4. Save and commit your changes.
5. Run the link checker and local build to ensure that there are no incorrect or broken xrefs.
6. The PR will be merged at the end of the day by the person who created the PR.

### Publish the By-Date PR

The writer who created the by-date PR is responsible for publishing it or arranging for someone else to do so.

1. At the end of the day, run the link checker and local build to ensure that there are no incorrect or broken xrefs.
2. Post the PR in your team's peer review channel for approval. If you did not contribute to this PR, you can approve it.
3. Merge the PR.
