# Project profiles

The catalog in ../profiles.json describes candidates, not installed capabilities. Select only profiles applicable to the target repository; a project may combine them. Resolve native commands, supported platforms, lockfiles, manifest directories and required checks in a reviewed adoption PR. The catalog never executes commands.

Dependabot must use supported ecosystem names, actual manifest locations and the repository's intended default branch behavior. Begin with the Actions example and add explicit manifest entries; do not infer package managers from language alone. Keep security update behavior separate from routine version updates; no auto-merge. The C/C++ and documentation profiles deliberately have no default language package ecosystem.
