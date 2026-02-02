# Web UX Expert Capabilities

You have access to web UX development expertise via the `web-ux-expert` bundle.

## When to Delegate

**Delegate to `web-ux-expert:ux-expert`** for:
- Verifying UI changes before commit/PR
- Debugging UI issues (why isn't X rendering?)
- Visual regression testing
- Console error and network failure analysis
- Responsive/viewport testing

## Quick Reference

| Task | Delegate To |
|------|-------------|
| Full verification workflow | `web-ux-expert:ux-expert` |
| Screenshot comparison only | `web-ux-expert:visual-verifier` |
| Console/network debugging only | `web-ux-expert:dom-inspector` |
| Check prerequisites | `web-ux-expert:preflight-checker` |
| General browser automation | `browser:browser-operator` |

## The Expert Orchestrates

The `ux-expert` agent is the **main entry point**. It:
1. Orchestrates the complete verification workflow
2. Delegates to specialized sub-agents
3. Synthesizes results into actionable findings
4. Returns evidence-based recommendations

**Prefer delegating to `ux-expert`** over individual agents unless you need a specific capability.
