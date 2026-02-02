"""
Visual Comparison Tool

Provides screenshot comparison using pixelmatch algorithm for visual regression testing.

Operations:
- compare: Compare two screenshots, return diff percentage
- baseline: Save a screenshot as baseline
- list_baselines: List available baselines
- delete_baseline: Remove a baseline
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

from amplifier_core import ToolResult


class VisualCompareTool:
    """Tool for comparing screenshots and managing visual baselines."""

    def __init__(self, config: dict[str, Any] | None = None):
        self.config = config or {}
        self.baseline_dir = Path(
            self.config.get("baseline_dir", ".visual-baselines")
        ).expanduser()
        self.diff_threshold = self.config.get("diff_threshold", 0.1)
        self.diff_output_dir = Path(
            self.config.get("diff_output_dir", ".visual-diffs")
        ).expanduser()

    @property
    def name(self) -> str:
        return "visual_compare"

    @property
    def description(self) -> str:
        return """Compare screenshots for visual regression testing.

Operations:
- compare: Compare a screenshot against a baseline
  - current_path: Path to current screenshot
  - baseline_name: Name of baseline to compare against
  - threshold: Diff threshold 0.0-1.0 (default: 0.1)
  
- baseline: Save a screenshot as a new baseline
  - screenshot_path: Path to screenshot to save
  - baseline_name: Name for the baseline
  - overwrite: Overwrite existing baseline (default: false)
  
- list_baselines: List all available baselines
  - pattern: Optional glob pattern to filter (default: *)
  
- delete_baseline: Remove a baseline
  - baseline_name: Name of baseline to delete

Examples:
  {"operation": "compare", "current_path": "/tmp/homepage.png", "baseline_name": "homepage"}
  {"operation": "baseline", "screenshot_path": "/tmp/new.png", "baseline_name": "login-page"}
  {"operation": "list_baselines"}
"""

    @property
    def input_schema(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "enum": [
                        "compare",
                        "baseline",
                        "list_baselines",
                        "delete_baseline",
                    ],
                    "description": "Operation to perform",
                },
                "current_path": {
                    "type": "string",
                    "description": "Path to current screenshot (for compare)",
                },
                "screenshot_path": {
                    "type": "string",
                    "description": "Path to screenshot to save (for baseline)",
                },
                "baseline_name": {
                    "type": "string",
                    "description": "Name of the baseline",
                },
                "threshold": {
                    "type": "number",
                    "description": "Diff threshold 0.0-1.0 (default: 0.1)",
                    "minimum": 0.0,
                    "maximum": 1.0,
                },
                "overwrite": {
                    "type": "boolean",
                    "description": "Overwrite existing baseline (default: false)",
                },
                "pattern": {
                    "type": "string",
                    "description": "Glob pattern to filter baselines (default: *)",
                },
            },
            "required": ["operation"],
        }

    async def execute(self, input_data: dict[str, Any]) -> ToolResult:
        """Execute the visual comparison operation."""
        operation = input_data.get("operation")

        try:
            if operation == "compare":
                return await self._compare(input_data)
            elif operation == "baseline":
                return await self._save_baseline(input_data)
            elif operation == "list_baselines":
                return await self._list_baselines(input_data)
            elif operation == "delete_baseline":
                return await self._delete_baseline(input_data)
            else:
                return ToolResult(
                    success=False,
                    error=f"Unknown operation: {operation}",
                )
        except ImportError as e:
            return ToolResult(
                success=False,
                error=f"Missing dependency: {e}. Install with: pip install pillow pixelmatch",
            )
        except Exception as e:
            return ToolResult(
                success=False,
                error=f"Operation failed: {e}",
            )

    async def _compare(self, input_data: dict[str, Any]) -> ToolResult:
        """Compare a screenshot against a baseline."""
        from PIL import Image

        try:
            from pixelmatch import pixelmatch
        except ImportError:
            # Fallback for older pixelmatch versions
            from pixelmatch.contrib.PIL import pixelmatch

        current_path = input_data.get("current_path")
        baseline_name = input_data.get("baseline_name")
        threshold = input_data.get("threshold", self.diff_threshold)

        if not current_path or not baseline_name:
            return ToolResult(
                success=False,
                error="Missing required parameters: current_path and baseline_name",
            )

        current_file = Path(current_path).expanduser()
        baseline_file = self.baseline_dir / f"{baseline_name}.png"

        if not current_file.exists():
            return ToolResult(
                success=False,
                error=f"Current screenshot not found: {current_file}",
            )

        if not baseline_file.exists():
            return ToolResult(
                success=True,
                output=json.dumps(
                    {
                        "status": "NO_BASELINE",
                        "message": f"No baseline found for '{baseline_name}'. Create one with operation='baseline'",
                        "baseline_path": str(baseline_file),
                    }
                ),
            )

        # Load images
        current_img = Image.open(current_file).convert("RGBA")
        baseline_img = Image.open(baseline_file).convert("RGBA")

        # Check dimensions
        if current_img.size != baseline_img.size:
            return ToolResult(
                success=True,
                output=json.dumps(
                    {
                        "status": "FAIL",
                        "reason": "SIZE_MISMATCH",
                        "current_size": list(current_img.size),
                        "baseline_size": list(baseline_img.size),
                        "message": "Screenshots have different dimensions",
                    }
                ),
            )

        # Create diff image
        width, height = current_img.size
        diff_img = Image.new("RGBA", (width, height))

        # Run pixelmatch comparison
        diff_pixels = pixelmatch(
            current_img,
            baseline_img,
            diff_img,
            threshold=threshold,
            includeAA=True,
        )

        total_pixels = width * height
        diff_percentage = (diff_pixels / total_pixels) * 100
        match = diff_pixels == 0

        # Save diff image if there are differences
        diff_path = None
        if diff_pixels > 0:
            self.diff_output_dir.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            diff_path = self.diff_output_dir / f"{baseline_name}_diff_{timestamp}.png"
            diff_img.save(diff_path)

        return ToolResult(
            success=True,
            output=json.dumps(
                {
                    "status": "PASS" if match else "FAIL",
                    "match": match,
                    "diff_pixels": diff_pixels,
                    "total_pixels": total_pixels,
                    "diff_percentage": round(diff_percentage, 4),
                    "threshold_used": threshold,
                    "current_path": str(current_file),
                    "baseline_path": str(baseline_file),
                    "diff_path": str(diff_path) if diff_path else None,
                    "dimensions": {"width": width, "height": height},
                }
            ),
        )

    async def _save_baseline(self, input_data: dict[str, Any]) -> ToolResult:
        """Save a screenshot as a baseline."""
        import shutil

        screenshot_path = input_data.get("screenshot_path")
        baseline_name = input_data.get("baseline_name")
        overwrite = input_data.get("overwrite", False)

        if not screenshot_path or not baseline_name:
            return ToolResult(
                success=False,
                error="Missing required parameters: screenshot_path and baseline_name",
            )

        source_file = Path(screenshot_path).expanduser()
        if not source_file.exists():
            return ToolResult(
                success=False,
                error=f"Screenshot not found: {source_file}",
            )

        # Ensure baseline directory exists
        self.baseline_dir.mkdir(parents=True, exist_ok=True)
        baseline_file = self.baseline_dir / f"{baseline_name}.png"

        if baseline_file.exists() and not overwrite:
            return ToolResult(
                success=False,
                error=f"Baseline '{baseline_name}' already exists. Use overwrite=true to replace.",
            )

        # Copy the screenshot to baseline
        shutil.copy2(source_file, baseline_file)

        # Save metadata
        metadata_file = self.baseline_dir / f"{baseline_name}.json"
        metadata = {
            "name": baseline_name,
            "created_at": datetime.now().isoformat(),
            "source_path": str(source_file),
            "file_size": baseline_file.stat().st_size,
        }
        metadata_file.write_text(json.dumps(metadata, indent=2))

        return ToolResult(
            success=True,
            output=json.dumps(
                {
                    "status": "SAVED",
                    "baseline_name": baseline_name,
                    "baseline_path": str(baseline_file),
                    "created_at": metadata["created_at"],
                }
            ),
        )

    async def _list_baselines(self, input_data: dict[str, Any]) -> ToolResult:
        """List available baselines."""
        pattern = input_data.get("pattern", "*")

        if not self.baseline_dir.exists():
            return ToolResult(
                success=True,
                output=json.dumps(
                    {
                        "baselines": [],
                        "count": 0,
                        "baseline_dir": str(self.baseline_dir),
                    }
                ),
            )

        baselines = []
        for png_file in self.baseline_dir.glob(f"{pattern}.png"):
            name = png_file.stem
            metadata_file = self.baseline_dir / f"{name}.json"

            baseline_info = {
                "name": name,
                "path": str(png_file),
                "size_bytes": png_file.stat().st_size,
            }

            if metadata_file.exists():
                try:
                    metadata = json.loads(metadata_file.read_text())
                    baseline_info["created_at"] = metadata.get("created_at")
                except Exception:
                    pass

            baselines.append(baseline_info)

        return ToolResult(
            success=True,
            output=json.dumps(
                {
                    "baselines": sorted(baselines, key=lambda x: x["name"]),
                    "count": len(baselines),
                    "baseline_dir": str(self.baseline_dir),
                }
            ),
        )

    async def _delete_baseline(self, input_data: dict[str, Any]) -> ToolResult:
        """Delete a baseline."""
        baseline_name = input_data.get("baseline_name")

        if not baseline_name:
            return ToolResult(
                success=False,
                error="Missing required parameter: baseline_name",
            )

        baseline_file = self.baseline_dir / f"{baseline_name}.png"
        metadata_file = self.baseline_dir / f"{baseline_name}.json"

        if not baseline_file.exists():
            return ToolResult(
                success=False,
                error=f"Baseline '{baseline_name}' not found",
            )

        baseline_file.unlink()
        if metadata_file.exists():
            metadata_file.unlink()

        return ToolResult(
            success=True,
            output=json.dumps(
                {
                    "status": "DELETED",
                    "baseline_name": baseline_name,
                }
            ),
        )


async def mount(coordinator, config: dict[str, Any] | None = None):
    """Mount the visual comparison tool."""
    tool = VisualCompareTool(config)
    await coordinator.mount("tools", tool, name=tool.name)
