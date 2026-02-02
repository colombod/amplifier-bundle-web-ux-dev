# Browser Verification Capabilities

You have access to browser-based visual verification and testing tools.

## Prerequisites

This bundle requires:
- **Node.js 18+** with `npx` available in PATH
- Network access for npm package download on first use

**First-run note**: Playwright auto-downloads Chromium (~150MB) on first use.

## When to Use

Use browser verification when:
- User needs to visually verify UI implementation
- Screenshots need to be captured for comparison
- Console errors or network issues need investigation
- DOM state needs inspection
- Visual regression testing is required

## Available Agents

| Agent | Use For |
|-------|---------|
| `browser-verify:preflight-checker` | Verify prerequisites (Node.js, Playwright) before operations |
| `browser-verify:visual-verifier` | Screenshot capture, visual comparison, baseline management |
| `browser-verify:dom-inspector` | Console errors, network inspection, DOM analysis |

## Delegation Pattern

**ALWAYS run preflight-checker first** if unsure about environment setup.

**Delegate to visual-verifier** when:
- User needs screenshots captured
- Visual comparison against baselines
- UI verification before presenting work as "complete"
- Visual regression detection

**Delegate to dom-inspector** when:
- User reports UI issues that might be JS errors
- Network requests failing
- DOM structure analysis needed
- Console errors need investigation

## Available Tools

### Playwright MCP Tools (via `mcp_playwright_*`)

| Tool | Purpose |
|------|---------|
| `mcp_playwright_browser_navigate` | Navigate to URL |
| `mcp_playwright_browser_screenshot` | Capture page or element |
| `mcp_playwright_browser_console_messages` | Get console logs/errors |
| `mcp_playwright_browser_snapshot` | Get accessibility tree (DOM state) |
| `mcp_playwright_browser_click` | Click elements |

### Visual Compare Tools

| Tool | Purpose |
|------|---------|
| `visual_compare` | Compare screenshots, returns diff percentage |
| `visual_baseline` | Save/manage baseline images |

## Error Handling

If MCP tools fail to initialize:
1. Delegate to `preflight-checker` to diagnose
2. Check logs at `~/.amplifier/logs/mcp-servers/playwright.log`
3. Ensure `npx @playwright/mcp` runs successfully manually

## Philosophy

Visual verification is a **mechanism** that enables:
- Catching UI bugs before claiming work is "complete"
- Reducing user-as-QA anti-pattern
- Objective visual regression detection

The agent decides **when** to verify; the tools provide the **capability**.
