---
bundle:
  name: web-ux-expert
  version: 1.0.0
  description: Web UX development expert - testing, verification, and debugging for frontend workflows

includes:
  # Browser automation primitives from Samuel's bundle
  - bundle: git+https://github.com/samueljklee/amplifier-bundle-browser@main
  # Our testing and verification extensions
  - bundle: web-ux-expert:behaviors/ux-testing.yaml
---

# Web UX Expert Bundle

Expert-level support for web UX development workflows: visual testing, regression detection, 
console debugging, and verification before shipping.

## Philosophy

This bundle extends browser automation with **development-focused verification**:

- **Test before commit**: Catch visual regressions before they reach main
- **Debug with evidence**: Console errors, network failures, DOM state
- **Verify before claiming done**: Screenshots prove the UI works

## Delegation

For web UX development tasks, delegate to `web-ux-expert:ux-expert`:

```
"Verify the login page renders correctly and has no console errors"
"Compare the homepage against our visual baseline"
"Debug why the modal isn't appearing - check for JS errors"
```

## Included Capabilities

### From browser bundle (samueljklee)
- Browser navigation and interaction
- Form filling and data extraction
- Web research capabilities

### From this bundle (testing/verification)
- Visual regression testing with baselines
- Console error and network failure detection
- DOM/accessibility inspection
- Development workflow integration

@web-ux-expert:context/ux-awareness.md
