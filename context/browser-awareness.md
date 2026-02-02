# Browser Verification (Thin Pointer)

You have browser visual verification capabilities available.

## Quick Reference

**Before using browser tools**: Delegate to `browser-verify:preflight-checker` to verify Node.js and Playwright are available.

**For visual testing**: Delegate to `browser-verify:visual-verifier`
- Screenshot capture and comparison
- Visual regression detection
- Baseline image management

**For debugging UI issues**: Delegate to `browser-verify:dom-inspector`
- Console errors and warnings
- Network request failures
- DOM structure analysis

## When to Verify Visually

**CRITICAL**: Before claiming frontend/UI work is "complete", verify it visually:
1. Navigate to the relevant page
2. Capture screenshot
3. Compare against baseline (if exists)
4. Check for console errors
5. Only then present as complete

This prevents the "builds but doesn't work" anti-pattern.

For detailed usage, delegate to the expert agents above.
