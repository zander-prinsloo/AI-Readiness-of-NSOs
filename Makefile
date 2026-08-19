# Created: 2026-08-11

FRAMEWORK_VERSION ?= v0.1.0
FRAMEWORK_DIR := framework
SOURCE_DIR := $(FRAMEWORK_DIR)/versions/$(FRAMEWORK_VERSION)/source
VERSION_FILE := $(FRAMEWORK_DIR)/versions/$(FRAMEWORK_VERSION)/VERSION.yaml
BUILD_DIR := $(FRAMEWORK_DIR)/build-output/$(FRAMEWORK_VERSION)
ASSEMBLED_FILE := $(BUILD_DIR)/reference-guide-$(FRAMEWORK_VERSION).assembled.md
ASSEMBLY_METADATA := $(BUILD_DIR)/reference-guide-$(FRAMEWORK_VERSION).assembly.json
PRESENTATION_DIR := presentation
PRESENTATION_SOURCE := $(PRESENTATION_DIR)/spi-ai-readiness-partner-deck.qmd

.PHONY: framework-test framework-validate framework-assemble framework-render presentation-render

framework-test:
	python3 -m pytest $(FRAMEWORK_DIR)/build/tests -q

framework-validate:
	python3 $(FRAMEWORK_DIR)/build/validate_reference_guide.py \
		$(SOURCE_DIR) $(VERSION_FILE) --release-tag framework-$(FRAMEWORK_VERSION)

framework-assemble: framework-validate
	python3 $(FRAMEWORK_DIR)/build/assemble_reference_guide.py \
		$(SOURCE_DIR) $(VERSION_FILE) $(ASSEMBLED_FILE) $(ASSEMBLY_METADATA)

framework-render:
	./$(FRAMEWORK_DIR)/build/render_reference_guide.sh $(FRAMEWORK_VERSION)

presentation-render:
	quarto render $(PRESENTATION_SOURCE)