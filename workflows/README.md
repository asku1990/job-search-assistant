# n8n workflows

## Run the manual analysis MVP

1. In n8n, open a new workflow and choose **⋯ → Import from File**. Select [`job-suitability-analysis.n8n.json`](job-suitability-analysis.n8n.json).
2. Open **Google Gemini Chat Model** and select a Gemini API credential from n8n's credential store. If the configured `gemini-3.5-flash-lite` model is unavailable to your account, select an available Gemini text model.
3. Click **Execute workflow** to run with the bundled synthetic data. Open the final **Code in JavaScript** node's output to see the validated analysis.
4. To check input rejection, change `preferences.work_modes[0]` in **Edit Fields** from `hybrid` to `hybrd`. The run should stop at **Code in JavaScript1** before Gemini is called. Restore `hybrid` after the test.

For another analysis, supply the profile and preferences as JSON and the job description as a string in **Edit Fields**. Review the recommendation yourself. Before using real data, see [Privacy](../docs/privacy.md); keep any workflow copies containing real input outside version control.

For a classification check, use the bundled profile with a synthetic senior analyst posting that requires four years of professional data analysis, production SQL, and fluent Finnish. In one run with `gemini-3.8-flash`, the analysis reported fluent Finnish as a gap and the experience and production SQL requirements as unknown. Earlier runs with `gemini-3.5-flash-lite` sometimes treated unverified experience as a confirmed gap.

The export embeds the analysis schema in **Structured Output Parser** and standalone Ajv validators in the two Code nodes. No extra n8n packages are required. If a repository schema changes, update the corresponding embedded validator and parser schema together.
