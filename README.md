# arnold 7.4.2.0 (Major v7)

VFX Platform 2025 compatible build package for arnold.

## Package Information

- **Package Name**: arnold
- **Version**: 7.4.2.0
- **Major Version**: 7
- **Repository**: vfxplatform-2025/arnold-7
- **Description**: Autodesk Arnold 7.4.2.0 DevKit packaging

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
arnold/
├── 7.4.2.0/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/arnold/7.4.2.0`

## Version Strategy

This repository contains **Major Version 7** of arnold. Different major versions are maintained in separate repositories:

- Major v7: `vfxplatform-2025/arnold-7`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
