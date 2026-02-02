# tool-visual-compare

Visual comparison tool for screenshot regression testing using pixelmatch.

## Features

- Compare screenshots against baselines
- Manage baseline images
- Generate visual diff reports
- Configurable comparison thresholds

## Operations

| Operation | Description |
|-----------|-------------|
| `compare` | Compare a screenshot against a baseline |
| `baseline` | Save a screenshot as a new baseline |
| `list_baselines` | List all available baselines |
| `delete_baseline` | Remove a baseline |

## Usage

```python
# Compare screenshot against baseline
visual_compare(
    operation="compare",
    current_path="/tmp/screenshot.png",
    baseline_name="homepage",
    threshold=0.1
)

# Save new baseline
visual_compare(
    operation="baseline",
    screenshot_path="/tmp/screenshot.png",
    baseline_name="homepage"
)

# List baselines
visual_compare(operation="list_baselines")
```

## Dependencies

- `pillow>=10.0.0` - Image processing
- `pixelmatch>=0.3.0` - Pixel comparison algorithm
- `amplifier-core>=0.1.0` - Amplifier tool interface

## Configuration

| Option | Default | Description |
|--------|---------|-------------|
| `baseline_dir` | `.visual-baselines` | Directory for baseline images |
| `diff_threshold` | `0.1` | Default comparison threshold (0.0-1.0) |
| `diff_output_dir` | `.visual-diffs` | Directory for diff images |
