# Visual Testing Guide

This guide covers best practices for visual testing and regression detection with the browser-verify bundle.

## Overview

Visual testing captures screenshots of your UI and compares them against known-good baselines to detect unintended changes. This catches issues that functional tests miss:

- Styling regressions (colors, fonts, spacing)
- Layout shifts
- Missing or misaligned elements
- Dark mode issues
- Responsive breakpoint problems

## Quick Start

### 1. Verify Prerequisites

```
"Run preflight-checker to verify my environment is ready"
```

### 2. Create Your First Baseline

```
"Navigate to http://localhost:3000 and create a baseline called 'homepage'"
```

### 3. Compare Against Baseline

```
"Take a screenshot of the homepage and compare it against the baseline"
```

## Baseline Management

### Naming Conventions

Use descriptive, hierarchical names for baselines:

| Pattern | Example | Use Case |
|---------|---------|----------|
| `page-name` | `homepage` | Full page baseline |
| `page-component` | `login-form` | Specific component |
| `page-state` | `dashboard-loading` | UI state |
| `page-viewport` | `homepage-mobile` | Responsive testing |

### When to Update Baselines

Update baselines when:
- ✅ Intentional design changes are made
- ✅ New features are added
- ✅ UI improvements are shipped

**Do NOT** update baselines:
- ❌ To make failing tests pass without understanding why
- ❌ When the diff shows a bug (fix the bug instead)
- ❌ Without reviewing the visual diff

### Baseline Storage

Baselines are stored in `.visual-baselines/` by default:

```
.visual-baselines/
├── homepage.png
├── homepage.json          # Metadata
├── login-form.png
├── login-form.json
└── dashboard-mobile.png
```

**Recommendation**: Commit baselines to version control so the team shares the same reference.

## Comparison Thresholds

The comparison uses pixelmatch with configurable thresholds:

| Threshold | Meaning | Use Case |
|-----------|---------|----------|
| 0.0 | Exact match required | Pixel-perfect verification |
| 0.1 | Default - allows minor anti-aliasing differences | General testing |
| 0.2 | Tolerant - allows small rendering variations | Cross-browser testing |
| 0.5 | Very tolerant | Smoke testing only |

### Adjusting Threshold

```
"Compare homepage against baseline with threshold 0.05"
```

## Handling Dynamic Content

### Problem: Timestamps, Ads, User Data

Dynamic content causes false positives because it changes between captures.

### Solutions

1. **Mask dynamic regions** - Exclude areas from comparison
2. **Mock dynamic data** - Use consistent test data
3. **Wait for stability** - Ensure animations complete before capture
4. **Use accessibility snapshot** - Compare DOM structure instead of pixels

### Example: Ignore Timestamp Area

```
"Take a screenshot of the dashboard but mask the timestamp element"
```

## Viewport Testing

Test responsive behavior by capturing at different viewports:

### Standard Viewports

```python
viewports = {
    "desktop": (1920, 1080),
    "laptop": (1280, 720),
    "tablet": (768, 1024),
    "mobile": (375, 667),
}
```

### Testing Responsive Design

```
"Create baselines for the homepage at desktop, tablet, and mobile viewports"
```

## Workflow Integration

### Before Claiming Work "Complete"

The visual-verify workflow prevents the "builds but doesn't work" problem:

1. **Run dev server**: `npm run dev`
2. **Verify visually**: "Take a screenshot of the feature I just implemented"
3. **Check for issues**: "Are there any console errors on this page?"
4. **Compare to baseline**: "Does this match the design baseline?"
5. **Only then**: Present work as complete

### CI/CD Integration

For automated visual testing in CI:

1. Create baselines locally on the main branch
2. Run visual comparisons on PRs
3. Fail PRs with visual regressions
4. Require explicit baseline updates for intentional changes

## Troubleshooting

### Screenshots Look Different on CI

**Cause**: Different rendering engines, fonts, or anti-aliasing settings.

**Solutions**:
- Use Docker with consistent browser version
- Increase comparison threshold for CI
- Generate baselines in the same environment as CI

### High Diff Percentage on Unchanged Pages

**Causes**:
- Dynamic content (timestamps, randomized elements)
- Font loading timing differences
- Animation state captured mid-transition

**Solutions**:
- Wait for network idle before capture
- Mask dynamic content
- Disable animations: `@media (prefers-reduced-motion: reduce)`

### Baseline Not Found

**Cause**: Baseline doesn't exist for the given name.

**Solution**: Create the baseline first:
```
"Create a baseline called 'homepage' from the current screenshot"
```

### MCP Tools Not Available

**Cause**: Playwright MCP server not running or prerequisites missing.

**Solution**: Run the preflight checker:
```
"Run preflight-checker to diagnose the issue"
```

## Best Practices

### DO

- ✅ Create baselines for all critical user journeys
- ✅ Test at multiple viewport sizes
- ✅ Commit baselines to version control
- ✅ Review visual diffs before updating baselines
- ✅ Run visual verification before claiming work complete

### DON'T

- ❌ Create baselines from buggy UI
- ❌ Update baselines without understanding the diff
- ❌ Skip visual testing for "small" CSS changes
- ❌ Rely solely on visual testing (combine with functional tests)
- ❌ Compare against outdated baselines

## Example Workflows

### New Feature Development

```
1. "Navigate to http://localhost:3000/new-feature"
2. "Check for any console errors"
3. "Take a screenshot and save as baseline 'new-feature-v1'"
4. "The feature looks good, I've created the baseline for future regression testing"
```

### Bug Fix Verification

```
1. "Navigate to the page with the bug"
2. "Take a screenshot (before fix)"
3. [Make the fix]
4. "Take another screenshot (after fix)"
5. "Compare the before and after screenshots"
6. "Update the baseline to reflect the fix"
```

### Visual Regression Check

```
1. "Compare all pages against their baselines"
2. "Show me any pages with visual differences"
3. "For the homepage diff, show me exactly what changed"
4. "This is an intentional change - update the baseline"
```
