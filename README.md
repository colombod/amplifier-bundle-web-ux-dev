# amplifier-bundle-browser-verify

Browser-based visual verification and UI testing for Amplifier.

## Purpose

This bundle addresses the limitation where AI agents cannot visually verify browser UI during frontend development. It enables:

- **Screenshot capture** - Capture pages and elements for visual inspection
- **Visual comparison** - Compare against baselines to detect regressions
- **Console inspection** - Read JavaScript errors and warnings
- **Network debugging** - Identify failed API calls and missing resources
- **DOM analysis** - Inspect page structure and element state

## Prerequisites

- **Node.js 18+** with `npx` in PATH
- **Network access** for first-run package download (~150MB for Chromium)

## Installation

### Include in Your Bundle

```yaml
# In your bundle.md
includes:
  - bundle: foundation
  - bundle: git+https://github.com/microsoft/amplifier-bundle-browser-verify@main
```

### Use Directly

```bash
amplifier run --bundle git+https://github.com/microsoft/amplifier-bundle-browser-verify@main "your prompt"
```

## Quick Start

### 1. Verify Environment

```
"Run preflight-checker to verify browser-verify is ready"
```

### 2. Capture a Screenshot

```
"Navigate to http://localhost:3000 and take a screenshot"
```

### 3. Create a Baseline

```
"Save this screenshot as baseline 'homepage'"
```

### 4. Compare Against Baseline

```
"Take a new screenshot and compare it against the homepage baseline"
```

### 5. Check for Errors

```
"Check the page for console errors and network failures"
```

## Available Agents

| Agent | Purpose |
|-------|---------|
| `browser-verify:preflight-checker` | Verify prerequisites and diagnose issues |
| `browser-verify:visual-verifier` | Screenshot capture and visual comparison |
| `browser-verify:dom-inspector` | Console errors, network, and DOM inspection |

## Available Tools

### Playwright MCP Tools

Browser automation via the official Playwright MCP server:

- `mcp_playwright_browser_navigate` - Navigate to URL
- `mcp_playwright_browser_screenshot` - Capture screenshots
- `mcp_playwright_browser_console_messages` - Get console logs
- `mcp_playwright_browser_snapshot` - Get accessibility tree
- `mcp_playwright_browser_click` - Click elements

### Visual Compare Tool

Custom tool for baseline management and comparison:

- `visual_compare(operation="compare", ...)` - Compare against baseline
- `visual_compare(operation="baseline", ...)` - Save new baseline
- `visual_compare(operation="list_baselines")` - List available baselines
- `visual_compare(operation="delete_baseline", ...)` - Remove baseline

## Use Cases

### Before Claiming Work "Complete"

```
"Navigate to the feature I just built and verify it renders correctly"
```

### Visual Regression Testing

```
"Compare all critical pages against their baselines"
```

### Debugging UI Issues

```
"The modal isn't appearing - check for console errors and inspect the DOM"
```

### Responsive Testing

```
"Take screenshots of the homepage at desktop, tablet, and mobile viewports"
```

## Configuration

### Behavior Configuration

```yaml
# In your behavior YAML
tools:
  - module: tool-mcp
    source: git+https://github.com/microsoft/amplifier-module-tool-mcp@main
    config:
      servers:
        playwright:
          command: npx
          args: ["-y", "@playwright/mcp@latest"]
          env:
            PLAYWRIGHT_BROWSERS_PATH: "${HOME}/.cache/ms-playwright"
```

### Visual Compare Configuration

```yaml
tools:
  - module: tool-visual-compare
    source: ./modules/tool-visual-compare
    config:
      baseline_dir: .visual-baselines
      diff_threshold: 0.1
      diff_output_dir: .visual-diffs
```

## File Structure

```
amplifier-bundle-browser-verify/
├── bundle.md                 # Thin root bundle
├── behaviors/
│   └── browser-verify.yaml   # Behavior with tools + agents
├── agents/
│   ├── visual-verifier.md    # Visual testing expert
│   ├── dom-inspector.md      # DevTools expert
│   └── preflight-checker.md  # Prerequisites verifier
├── context/
│   ├── instructions.md       # Consolidated instructions
│   └── browser-awareness.md  # Thin pointer for root sessions
├── modules/
│   └── tool-visual-compare/  # Custom comparison tool
├── docs/
│   └── VISUAL_TESTING_GUIDE.md
└── README.md
```

## Troubleshooting

### "MCP tools not available"

Run the preflight checker:
```
"Use preflight-checker to diagnose the issue"
```

Common causes:
- Node.js not installed
- Playwright browsers not downloaded
- MCP server failed to start

### "No baseline found"

Create a baseline first:
```
"Create a baseline called 'page-name' from the current screenshot"
```

### "High diff percentage on unchanged pages"

Possible causes:
- Dynamic content (timestamps, ads)
- Animation timing differences
- Font rendering variations

Solutions:
- Mask dynamic content
- Wait for network idle
- Increase comparison threshold

## Philosophy

This bundle follows Amplifier's modular design:

- **Mechanism not policy**: Tools provide capabilities; agents decide when to use them
- **MCP-first**: Leverages battle-tested Playwright MCP instead of custom browser code
- **Thin bundle pattern**: Heavy documentation in context-sink agents
- **Dependency transparency**: Clear prerequisite checking and installation guidance

## Contributing

Contributions welcome! Please ensure:
- Bundle follows thin bundle pattern
- Agents have >100 word descriptions with WHY, WHEN, WHAT, HOW
- Tools follow the Tool protocol contract
- Documentation is updated

## License

MIT
