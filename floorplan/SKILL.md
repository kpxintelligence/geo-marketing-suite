---
name: floorplan
description: Generate professional DXF floor plans for GMP facilities, hospitals, and cleanrooms. Use when user mentions floor plan, floorplan, DXF, AutoCAD, cleanroom layout, GMP facility, stem cell factory, or building layout.
---

# /floorplan

Generate professional DXF floor plans for GMP facilities, hospitals, and cleanrooms.

## Usage

```
/floorplan สร้าง floor plan โรงงาน stem cell 60x42m
/floorplan --boq BOQ_StemCell_Exosome_PN_MASTER.xlsx
/floorplan --type stemcell --width 60 --depth 42
/floorplan ออกแบบ cleanroom lab ISO 7 ขนาด 20x30m
```

## How it works

1. Parse input (prompt, parameters, or BOQ Excel file)
2. Select or create building template with rooms
3. Place rooms on grid following GMP cleanroom rules
4. Render DXF file with layers, dimensions, and title block
5. Generate PDF and PNG previews

## Instructions

When the user asks to generate a floor plan, run the appropriate command below.
The project is installed at `~/floorplan-ai`. Output files go to the current working directory.

### Generate from template (default: stem cell factory 60x42m)
```bash
cd ~/floorplan-ai && python3 -m src.cli generate --type stemcell --output "$ORIGINAL_CWD/floorplan" --project "Project Name"
```

Replace `$ORIGINAL_CWD` with the user's actual current working directory.

### Generate with custom dimensions
```bash
cd ~/floorplan-ai && python3 -m src.cli generate --type stemcell --width 48 --depth 36 --grid 6 --output "$ORIGINAL_CWD/floorplan"
```

### Generate from BOQ Excel
```bash
cd ~/floorplan-ai && python3 -m src.cli generate --boq "/path/to/BOQ.xlsx" --output "$ORIGINAL_CWD/floorplan"
```

### Available options
- `--type` — Building type (currently: `stemcell`)
- `--width` — Building width in meters (default: 60)
- `--depth` — Building depth in meters (default: 42)
- `--grid` — Column grid spacing in meters (default: 6)
- `--output` — Output path without extension
- `--project` — Project name for title block
- `--title` — Drawing title
- `--boq` — Path to BOQ Excel file

## Output
- `floorplan.dxf` — AutoCAD-compatible DXF file (editable)
- `floorplan.pdf` — PDF preview with color-coded cleanroom zones
- `floorplan.png` — PNG thumbnail for quick preview

After generating, show the PNG preview to the user using the Read tool.
