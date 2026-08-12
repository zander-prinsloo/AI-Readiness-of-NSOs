# v0.0.8 Provenance Archive

Created: 2026-08-11

This directory contains historical Word artifacts from the pilot reference guide. These files are retained for provenance and comparison only. They are not authoritative source and must never be used as build inputs.

## Canonical Pilot Artifact

The manifest-referenced source document is `Reference_Guide_AI_readiness_assessment_framework_Draft_v0.0.8_20260615.docx`.

- Original pilot path: `/Users/zprinsloo/Library/CloudStorage/OneDrive-WBG/spi/EU Snapshot Tool/AI Readiness Pilot/Rwanda pilot/Reference_Guide_AI_readiness_assessment_framework_Draft_v0.0.8_20260615.docx`
- Retrieved: 2026-08-11
- SHA-256: `f524853359124ea3b8c0f77bce4175d2d0edd92363340d1322e0ed0253940320`

## Alternate Pilot Artifact

The pilot directory also contains `QOnly_Reference_Guide_AI_readiness_assessment_framework_Draft_v0.0.8_20260615.docx`. It is retained as an alternate historical artifact because it is a distinct pilot DOCX with a different checksum; it is not the manifest-referenced source document.

- Original pilot path: `/Users/zprinsloo/Library/CloudStorage/OneDrive-WBG/spi/EU Snapshot Tool/AI Readiness Pilot/Rwanda pilot/QOnly_Reference_Guide_AI_readiness_assessment_framework_Draft_v0.0.8_20260615.docx`
- Retrieved: 2026-08-11
- SHA-256: `5416cd14ba56a58abf6b65752fbe0189b4321bd61478ea60c4d481a8462d8b77`

## Build Exclusion

Build scripts must read only `versions/<version>/source/`. Nothing under this archive directory is a build input.
