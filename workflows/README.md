# n8n workflows

## Run the manual analysis MVP

Open n8n in your browser at **http://localhost:5678** when its Docker container publishes the default port `5678` on your computer. If your existing n8n setup uses a different host port or address, use that address instead; this repository does not configure or start the Docker installation.

1. In n8n, open a new workflow and choose **⋯ → Import from File**. Select [`job-suitability-analysis.n8n.json`](job-suitability-analysis.n8n.json).
2. Open **Google Gemini Chat Model** and select a Gemini API credential from n8n's credential store. If the configured `gemini-3.5-flash-lite` model is unavailable to your account, select an available Gemini text model.
3. Click **Execute workflow**. If the form does not open automatically, open **Job Analysis Form → Test URL**. Paste [`examples/job-description.example.txt`](../examples/job-description.example.txt) into **Job description** and click **Analyze**. The workflow uses the bundled synthetic profile and preferences and displays an English report in the browser.
4. To check input rejection, change `hybrid` to `hybrd` in **Preferences → work_modes**, then submit the form again. The run should stop at **Validate Input** before Gemini is called. Restore `hybrid` after the test.

## Enter your own inputs

1. **Candidate Profile → JSON Output:** Replace the entire editor contents with your standalone candidate profile JSON.
2. **Preferences:** Enter your roles, locations, work modes, and application languages in their own text fields. Separate values with commas or line breaks, or leave unused fields empty. The supported work modes are `on-site`, `hybrid`, and `remote`; the application languages are `en` and `fi`.
3. **Job Analysis Form:** Paste the posting into the browser form's **Job description** field and click **Analyze**.

For another posting, submit a fresh form. Update the profile or preferences only when they change. Use the local **Test URL** for personal runs; this export does not configure authentication for a publicly exposed form. Before using real data, see [Privacy](../docs/privacy.md) and keep workflow copies containing real input outside version control.

The browser report starts with the recommendation and summary, then lists what to check before applying, strengths, and confirmed gaps. Open **Validate Analysis → Output → JSON** for the complete analysis and evidence IDs. The analysis assesses role requirements, such as a required degree or grade, without checking whether application attachments are ready.

For a classification check, use the bundled profile with a synthetic senior analyst posting that requires four years of professional data analysis, production SQL, and fluent Finnish. In one run with `gemini-3.8-flash`, the analysis reported fluent Finnish as a gap and the experience and production SQL requirements as unknown. Earlier runs with `gemini-3.5-flash-lite` sometimes treated unverified experience as a confirmed gap.

The export embeds the analysis schema in **Structured Output Parser** and standalone Ajv validators in the two Code nodes. No extra n8n packages are required. If a repository schema changes, update the corresponding embedded validator and parser schema together.
