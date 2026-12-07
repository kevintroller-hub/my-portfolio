export const meta = {
  name: 'github-monthly-tracker',
  description: 'Generates a monthly doc update tracker — by month (YYYY-MM) or milestone — reads issues, fetches GitHub PRs, builds a category-grouped report and publishes it as a Google Doc',
  phases: [
    { title: 'Milestone Setup', detail: 'Resolve issues by month or milestone' },
    { title: 'Issue Analysis', detail: 'Read each issue and extract GitHub URLs' },
    { title: 'GitHub Analysis', detail: 'Fetch PR diffs and extract doc page URLs' },
    { title: 'Report Generation', detail: 'Build grouped report and publish to Google Docs' },
  ],
}

// ── helpers ──────────────────────────────────────────────────────────────────

// Extract all GitHub PR URLs from a text blob
function extractGitHubURLs(text) {
  if (!text) return []
  const matches = text.match(/https:\/\/github\.com\/[^\s"<>)]+\/pull\/\d+/g) || []
  return [...new Set(matches)]
}

// Map GitHub issue labels → canonical category labels
function detectCategory(labels) {
  if (!labels || labels.length === 0) return 'Other'
  const names = labels.map(l => (l.name || l).toLowerCase())
  if (names.includes('release-notes')) return 'Release Notes'
  if (names.includes('developer-guide')) return 'Developer Guide'
  if (names.includes('tutorials')) return 'Tutorials'
  if (names.includes('api')) return 'API'
  if (names.includes('docs')) return 'Docs'
  return 'Other'
}

// Strip HTML tags for readable text
function stripHtml(html) {
  if (!html) return ''
  return html.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim()
}

// Derive docs page URLs from a list of changed file paths in a docs repo
function filesToDocURLs(repoName, files) {
  const base = 'https://docs.example.com'
  const segment = repoName.replace(/^docs-/, '').replace(/-/g, '-')
  return files
    .filter(f => f.path && f.path.includes('modules/ROOT/pages/') && f.path.endsWith('.adoc'))
    .map(f => {
      const page = f.path.replace('modules/ROOT/pages/', '').replace('.adoc', '')
      return `${base}/${segment}/${page}`
    })
}

// ── schema definitions ────────────────────────────────────────────────────────

const ISSUE_SCHEMA = {
  type: 'object',
  properties: {
    issueNumber: { type: 'string' },
    title:       { type: 'string' },
    category:    { type: 'string' },
    body:        { type: 'string' },
    githubURLs:  { type: 'array', items: { type: 'string' } },
    summary:     { type: 'string', description: 'One or two sentence summary of the documentation update' },
  },
  required: ['issueNumber', 'title', 'category', 'summary'],
}

const PR_SCHEMA = {
  type: 'object',
  properties: {
    title:   { type: 'string' },
    docURLs: { type: 'array', items: { type: 'string' }, description: 'Docs page URLs for changed pages' },
    anchor:  { type: 'string', description: 'Most relevant anchor fragment (e.g. #required-parameters), or empty string' },
    summary: { type: 'string', description: 'One sentence describing the documentation change made in this PR' },
  },
  required: ['title', 'docURLs', 'summary'],
}

// ── main ──────────────────────────────────────────────────────────────────────

// ── Input resolution ──────────────────────────────────────────────────────────
// Supports three input modes:
//   args.month     — "YYYY-MM" e.g. "2026-06"  → queries all issues closed in that month
//   args.milestone — GitHub milestone name or number
//   args.milestoneId / args.milestoneName — aliases for args.milestone

const rawMonth     = args && args.month
const rawMilestone = args && (args.milestone || args.milestoneId || args.milestoneName || '')

const useMonthMode = !!(rawMonth && rawMonth.match(/^\d{4}-\d{2}$/))

let milestoneId = null
if (!useMonthMode && rawMilestone) {
  milestoneId = String(rawMilestone)
}

if (!useMonthMode && !milestoneId) {
  throw new Error(
    'Pass one of:\n' +
    '  args.month     — calendar month, e.g. "2026-06"\n' +
    '  args.milestone — GitHub milestone name or number, e.g. "June 2026" or 42'
  )
}

// ── Phase 1: resolve issues ───────────────────────────────────────────────────
phase('Milestone Setup')

let setupResult

if (useMonthMode) {
  // Month mode: query all issues closed by the current user in the given month
  const [year, month] = rawMonth.split('-')
  const nextMonth = parseInt(month) === 12
    ? `${parseInt(year) + 1}-01`
    : `${year}-${String(parseInt(month) + 1).padStart(2, '0')}`
  const startDate = `${rawMonth}-01T00:00:00Z`
  const endDate   = `${nextMonth}-01T00:00:00Z`
  const monthLabel = new Date(`${rawMonth}-15`).toLocaleString('en-US', { month: 'long', year: 'numeric' })

  setupResult = await agent(
    `You are a GitHub data-fetching agent. Do the following using the gh CLI.

1. List all closed issues for the current user in ${monthLabel}:
   gh issue list --repo <owner>/<repo> --state closed --assignee @me --json number,title,body,labels,closedAt

2. Filter issues where closedAt falls within ${startDate} and ${endDate}.

Return a JSON object with keys:
- milestoneName: "${monthLabel} — Documentation Updates"
- startDate: "${rawMonth}-01"
- endDate: "${nextMonth}-01"
- issues: array of { number, title, body, labels }
  where labels is an array of label objects with a "name" field.

Return ONLY the JSON object, no markdown, no explanation.`,
    { label: 'resolve-month-issues', schema: {
      type: 'object',
      properties: {
        milestoneName: { type: 'string' },
        startDate:     { type: 'string' },
        endDate:       { type: 'string' },
        issues: {
          type: 'array',
          items: {
            type: 'object',
            properties: {
              number: { type: 'number' },
              title:  { type: 'string' },
              body:   { type: 'string' },
              labels: { type: 'array', items: { type: 'object' } },
            },
            required: ['number', 'title'],
          },
        },
      },
      required: ['milestoneName', 'issues'],
    }}
  )
} else {
  // Milestone mode: query by milestone name or number
  setupResult = await agent(
    `You are a GitHub data-fetching agent. Do the following using the gh CLI.

1. List all closed issues in the milestone "${milestoneId}":
   gh issue list --milestone "${milestoneId}" --state closed --json number,title,body,labels,closedAt

Return a JSON object with keys:
- milestoneName: the milestone title (resolved from GitHub)
- startDate: (optional, milestone start date if available, else empty string)
- endDate: (optional, milestone due date if available, else empty string)
- issues: array of { number, title, body, labels }
  where labels is an array of label objects with a "name" field.

Return ONLY the JSON object, no markdown, no explanation.`,
    { label: 'resolve-milestone-issues', schema: {
      type: 'object',
      properties: {
        milestoneName: { type: 'string' },
        startDate:     { type: 'string' },
        endDate:       { type: 'string' },
        issues: {
          type: 'array',
          items: {
            type: 'object',
            properties: {
              number: { type: 'number' },
              title:  { type: 'string' },
              body:   { type: 'string' },
              labels: { type: 'array', items: { type: 'object' } },
            },
            required: ['number', 'title'],
          },
        },
      },
      required: ['milestoneName', 'issues'],
    }}
  )
}

const { milestoneName, startDate, endDate, issues } = setupResult
log(`${useMonthMode ? 'Month' : 'Milestone'}: ${milestoneName} — ${issues.length} issues found`)

if (!issues || issues.length === 0) {
  const label = useMonthMode ? `month ${rawMonth}` : `milestone ${milestoneId}`
  return { milestoneName, issueCount: 0, message: `No closed issues found for ${label}. No Google Doc was created.` }
}

// ── Phase 2: analyse each issue in parallel ───────────────────────────────────
phase('Issue Analysis')

const analysedIssues = await parallel(
  issues.map(issue => async () => {
    const plainBody  = stripHtml(issue.body || '')
    const githubURLs = extractGitHubURLs(issue.body || '')
    const category   = detectCategory(issue.labels || [])

    const result = await agent(
      `You are analysing a GitHub documentation issue.

Issue: #${issue.number}
Title: ${issue.title}
Category (detected from labels): ${category}
Body (plain text):
${plainBody.slice(0, 3000)}

GitHub PR URLs found in body: ${githubURLs.length > 0 ? githubURLs.join(', ') : 'none'}

Write a 1-2 sentence summary of what documentation was updated. Be specific about the content changed.
If there are no GitHub URLs, base the summary on the title and body alone.

Return JSON with:
- issueNumber: "#${issue.number}"
- title: the issue title
- category: the category label (use: Release Notes, Developer Guide, Tutorials, API, Docs, or Other)
- body: plain-text body trimmed to 300 chars
- githubURLs: array of GitHub PR URLs
- summary: your 1-2 sentence documentation update summary (NO links yet — links are added in the next phase)`,
      { label: `analyse-${issue.number}`, schema: ISSUE_SCHEMA }
    )
    return result
  })
)

const validIssues = analysedIssues.filter(Boolean)
log(`Analysed ${validIssues.length} issues`)

// ── Phase 3: fetch GitHub PRs and enrich with doc page links ─────────────────
phase('GitHub Analysis')

// Collect all unique GitHub URLs across all issues
const allGitHubURLs = [...new Set(validIssues.flatMap(i => i.githubURLs || []))]
log(`Fetching ${allGitHubURLs.length} unique GitHub PRs`)

const prResults = await parallel(
  allGitHubURLs.map(prURL => async () => {
    // Extract owner/repo/number from URL
    const match = prURL.match(/github\.com\/([^/]+)\/([^/]+)\/pull\/(\d+)/)
    if (!match) return null
    const [, owner, repo, number] = match

    const result = await agent(
      `You are fetching details from a merged GitHub pull request to extract which documentation pages were updated.

PR URL: ${prURL}
Repo: ${owner}/${repo}  PR number: ${number}

Steps:
1. Run: gh pr view ${prURL} --json title,body,files
2. From the files list, identify all .adoc files under modules/ROOT/pages/
3. For each changed .adoc file, construct the docs page URL:
   - Strip "modules/ROOT/pages/" prefix and ".adoc" suffix
   - URL pattern: https://docs.example.com/<repo-without-docs-prefix>/<page>
   - Example: modules/ROOT/pages/install-guide.adoc in docs-myproduct
     → https://docs.example.com/myproduct/install-guide
4. For the most significant changed file, check if the diff added any [[anchor-name]] blocks.
   If so, append #anchor-name to that URL as the most relevant deep link.
5. Write a one-sentence summary of what documentation was changed.

Return JSON with:
- title: PR title
- docURLs: array of full docs page URLs for changed pages
- anchor: the most relevant anchor fragment (e.g. "#required-parameters") for the primary changed page, or empty string
- summary: one sentence describing the doc change`,
      { label: `pr-${owner}-${number}`, schema: PR_SCHEMA }
    )
    return { prURL, ...result }
  })
)

// Build a lookup: prURL → PR analysis result
const prLookup = {}
prResults.filter(Boolean).forEach(pr => {
  prLookup[pr.prURL] = pr
})

// Enrich each issue with doc page links from its PRs
const enrichedIssues = validIssues.map(issue => {
  const linkedURLs  = []
  const prSummaries = []

  for (const url of (issue.githubURLs || [])) {
    const pr = prLookup[url]
    if (!pr) continue
    const primaryURL = pr.docURLs && pr.docURLs.length > 0
      ? pr.docURLs[0] + (pr.anchor || '')
      : null
    if (primaryURL) linkedURLs.push(primaryURL)
    if (pr.summary) prSummaries.push(pr.summary)
  }

  // Append a deep link to the summary if we have one
  let enrichedSummary = issue.summary
  if (linkedURLs.length > 0) {
    const linkPart = linkedURLs
      .map((u, i) => `[View update${linkedURLs.length > 1 ? ` ${i + 1}` : ''}](${u})`)
      .join(' | ')
    enrichedSummary = `${issue.summary} ${linkPart}`
  }

  return { ...issue, docURLs: linkedURLs, summary: enrichedSummary }
})

// ── Phase 4: build report and publish to Google Docs ─────────────────────────
phase('Report Generation')

const reportResult = await agent(
  `You are writing a monthly documentation tracker report for a technical writer.

Milestone: ${milestoneName}
Dates: ${startDate || 'N/A'} – ${endDate || 'N/A'}

Issues data (JSON):
${JSON.stringify(enrichedIssues, null, 2)}

Instructions:
1. Group issues by their "category" field.
2. Within each group, list each issue as a bullet:
   - **#XXXXXXX** – <summary text including any markdown links already present>
3. Sort category groups alphabetically. Put "Other" last.
4. Add a header with the milestone name and dates.
5. Add a small summary line at the top: "X documentation updates across Y categories."

Output ONLY the markdown content — no explanation, no code fences.`,
  { label: 'generate-report' }
)

// Publish to Google Docs
const docTitle = `${milestoneName} — Doc Tracker`

const docResult = await agent(
  `Create a Google Doc using the google docs_create MCP tool.

Title: ${docTitle}

Content (markdown):
${reportResult}

Return a JSON object with a single key "url" containing the shareable URL of the created document.`,
  { label: 'create-google-doc', schema: { type: 'object', properties: { url: { type: 'string' } }, required: ['url'] } }
)

log(`Google Doc created: ${docResult.url}`)

return {
  milestoneName,
  docUrl: docResult.url,
  docTitle,
  issueCount: enrichedIssues.length,
  categories: [...new Set(enrichedIssues.map(i => i.category))],
  report: reportResult,
}
