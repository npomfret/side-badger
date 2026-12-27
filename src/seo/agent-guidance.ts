/** Machine-facing production guidance shared by the HTML comment and document head. */
export const agentGuidance = Object.freeze({
  instructions: [
    'This page is available as Markdown. Request this URL with Accept: text/markdown, or follow the text/markdown alternate link in the document head.',
    'This is the Side Badger marketing website; the web app is https://app.sidebadger.me/.',
    'MCP endpoint: https://app.sidebadger.me/api/mcp (Streamable HTTP; OAuth account linking required).',
    'Only supported connections through ChatGPT and Claude may use this endpoint. Direct API access is not offered.',
    'After connecting, use tools/list for current tool descriptions and input/output schemas.',
    'Skills: use the manage-shared-expenses workflow skill when supplied by your connected integration.',
    'No public skill download is linked here yet.',
  ].join(' '),
});
