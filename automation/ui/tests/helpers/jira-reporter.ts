/**
 * JiraReporter — posts Playwright test results to Jira as test execution records.
 *
 * Requires env vars:
 *   JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN, JIRA_PROJECT_KEY
 *
 * If vars are missing/placeholder, reporter silently no-ops.
 */

export interface TestResult {
  title: string;
  status: 'passed' | 'failed' | 'skipped';
  duration: number;
  error?: string;
}

export class JiraReporter {
  private baseUrl: string;
  private email: string;
  private token: string;
  private projectKey: string;
  private enabled: boolean;

  constructor() {
    this.baseUrl = (process.env.JIRA_BASE_URL ?? '').replace(/\/$/, '');
    this.email    = process.env.JIRA_EMAIL ?? '';
    this.token    = process.env.JIRA_API_TOKEN ?? '';
    this.projectKey = process.env.JIRA_PROJECT_KEY ?? 'QA';

    // Disable if any placeholder value detected
    this.enabled =
      this.baseUrl !== '' &&
      !this.baseUrl.includes('your-org') &&
      this.token !== '' &&
      !this.token.includes('your-') &&
      !this.token.includes('<');
  }

  private get authHeader(): string {
    return 'Basic ' + Buffer.from(`${this.email}:${this.token}`).toString('base64');
  }

  async createTestExecutionIssue(
    summary: string,
    results: TestResult[],
  ): Promise<string | null> {
    if (!this.enabled) {
      console.log('[JiraReporter] Disabled (placeholder credentials). Skipping.');
      return null;
    }

    const passed  = results.filter(r => r.status === 'passed').length;
    const failed  = results.filter(r => r.status === 'failed').length;
    const skipped = results.filter(r => r.status === 'skipped').length;

    const description = [
      `*Test Execution Summary*`,
      `Total: ${results.length} | Passed: ${passed} | Failed: ${failed} | Skipped: ${skipped}`,
      '',
      '*Results:*',
      ...results.map(r => `- [${r.status.toUpperCase()}] ${r.title}${r.error ? `\n  Error: ${r.error}` : ''}`),
    ].join('\n');

    const payload = {
      fields: {
        project: { key: this.projectKey },
        summary,
        description: { type: 'doc', version: 1, content: [{ type: 'paragraph', content: [{ type: 'text', text: description }] }] },
        issuetype: { name: 'Test' },
        labels: ['automation', 'playwright', 'inventree-parts'],
      },
    };

    try {
      const resp = await fetch(`${this.baseUrl}/rest/api/3/issue`, {
        method: 'POST',
        headers: {
          Authorization: this.authHeader,
          'Content-Type': 'application/json',
          Accept: 'application/json',
        },
        body: JSON.stringify(payload),
      });

      if (!resp.ok) {
        console.warn(`[JiraReporter] Failed to create issue: ${resp.status} ${await resp.text()}`);
        return null;
      }

      const data = await resp.json() as { key: string };
      console.log(`[JiraReporter] Created Jira issue: ${data.key}`);
      return data.key;
    } catch (err) {
      console.warn(`[JiraReporter] Network error: ${err}`);
      return null;
    }
  }

  async transitionIssue(issueKey: string, transitionName: 'Done' | 'In Progress' | 'To Do'): Promise<void> {
    if (!this.enabled || !issueKey) return;

    const transResp = await fetch(
      `${this.baseUrl}/rest/api/3/issue/${issueKey}/transitions`,
      { headers: { Authorization: this.authHeader, Accept: 'application/json' } },
    );

    if (!transResp.ok) return;
    const { transitions } = await transResp.json() as { transitions: Array<{ id: string; name: string }> };
    const t = transitions.find(x => x.name === transitionName);
    if (!t) return;

    await fetch(`${this.baseUrl}/rest/api/3/issue/${issueKey}/transitions`, {
      method: 'POST',
      headers: { Authorization: this.authHeader, 'Content-Type': 'application/json' },
      body: JSON.stringify({ transition: { id: t.id } }),
    });
  }
}

export const jiraReporter = new JiraReporter();
