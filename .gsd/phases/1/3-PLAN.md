---
phase: 1
plan: 3
wave: 2
---

# Plan 1.3: Floor Map Asset

## Objective
Create a visual SVG representation of the AIIMS Delhi Campus layout covering the 7 distinct blocks for the staff map.

## Context
- .gsd/SPEC.md
- .gsd/ROADMAP.md

## Tasks

<task type="auto">
  <name>Generate SVG Floor Map</name>
  <files>
    frontend/src/assets/campus_map.svg
  </files>
  <action>
    - Hand-code / auto-generate a sleek SVG showing 7 campus blocks: RAK OPD, Main Hospital, JPNA Trauma, Cancer Hospital, CN Centre, Mother & Child, RP Eye.
    - Define clear `id` attributes for each block to allow interactive styling and point-plotting later.
  </action>
  <verify>Test if SVG opens in browser without broken paths.</verify>
  <done>SVG properly represents 7 distinct zones visually.</done>
</task>

## Success Criteria
- [x] Map file exists and clearly delineates the required AIIMS blocks.
