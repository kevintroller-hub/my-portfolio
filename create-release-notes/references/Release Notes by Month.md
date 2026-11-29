# Release Notes by Month

The Release Notes by Month (`quick-refs/by-date-index.adoc`) page on the docs site indicates which releases went out every day.

The by-date page is usually updated every day since some subteams have multiple releases going out daily. Rather than creating multiple PRs across all subteams of the docs team, one of the writers creates a PR for everyone to use to avoid merge conflicts on GitHub.

> **Note**: Don't add deprecated (superseded) RN versions to the `by-date-index` file.

## Process

After merging your product's release notes:

### Create a By-Date PR If One Doesn't Exist Yet

If a by-date PR has not already been created:

1. Fetch origin for the release notes repo.
2. Create a branch off of latest.
3. Add your release to the `by-date-index.adoc` under the `quick-refs` folder, following alphabetical order.  
   Include only the product/feature and the version number in the link text. Don't include "release notes", "release", or "version".
4. Save and commit your changes.
5. Create the PR and assign yourself on GitHub.
6. Post the PR link in the team channel to notify the team that the PR exists and is ready for them to fetch and add their by-date information.

### Add to the Existing By-Date PR If One Already Exists

If a by-date PR has already been created for the group:

1. Check out that branch. (origin/branch-name)
2. Fetch origin for that branch.
3. Add your release to the `by-date-index.adoc` under the `quick-refs` folder, following alphabetical order.  
   Include only the product/feature and the version number in the link text. Don't include "release notes", "release", or "version".
4. Save and commit your changes.
5. Run the link checker and local build to ensure that there are no incorrect or broken xrefs.
6. The PR will be merged at the end of the day by the person who creates the PR.

### Publish the By-Date PR

The writer who created the by-date PR is responsible for publishing it or arranging for someone else to do so.

1. At the end of the day, run the link checker and local build to ensure that there are no incorrect or broken xrefs.
2. Post the PR in the team review channel for approval. If you did not contribute to this PR, you can approve the PR.
3. Merge the PR.
