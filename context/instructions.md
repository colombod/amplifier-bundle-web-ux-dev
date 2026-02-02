# Web UX Expert Instructions

This bundle provides expert-level support for web UX development workflows.

## Core Capabilities

### 1. Visual Regression Testing
- Compare screenshots against baselines using pixelmatch
- Detect unintended visual changes
- Manage baseline images for projects
- Support multiple viewports (desktop, tablet, mobile)

### 2. Console & Network Debugging
- Capture JavaScript errors and warnings
- Identify failed network requests
- Analyze DOM structure and accessibility
- Correlate errors with UI symptoms

### 3. Development Workflow Integration
- Pre-commit verification
- PR visual review
- Continuous visual testing
- Responsive breakpoint verification

## Tools Available

### From this bundle
- `visual_compare` - Screenshot comparison with baselines (pixelmatch)
- Playwright MCP tools - DevTools inspection (console, network, DOM)

### From browser bundle (inherited)
- `agent-browser` via bash - Navigation, interaction, form filling
- Browser automation primitives

## Workflow Patterns

### Verify Before Commit
```
1. Navigate to changed pages
2. Check for console errors
3. Compare against baselines
4. Report any regressions
```

### Debug UI Issue
```
1. Reproduce the issue
2. Capture console errors
3. Inspect DOM state
4. Analyze network requests
5. Diagnose root cause
```

### Create Visual Baseline
```
1. Navigate to target page
2. Ensure UI is in correct state
3. Capture screenshot
4. Save as baseline with descriptive name
```

## Evidence-Based Verification

All verification must produce evidence:
- **Screenshots**: Visual proof of UI state
- **Console logs**: Error messages with sources
- **Network state**: Failed requests with status codes
- **Diff images**: Visual comparison results

## Prerequisites

The bundle requires:
- **Node.js 18+** for Playwright MCP
- **agent-browser** (from browser bundle) OR Playwright browsers

Run preflight-checker if tools fail:
```
"Use preflight-checker to diagnose browser tool issues"
```

## Best Practices

### DO
- Verify UI changes before claiming work complete
- Create baselines for critical user journeys
- Check console for errors after every change
- Test at multiple viewport sizes

### DON'T
- Skip verification for "small" CSS changes
- Update baselines without reviewing the diff
- Ignore console warnings
- Test only at desktop resolution
