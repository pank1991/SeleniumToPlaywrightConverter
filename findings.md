# Findings

## Research
- Initial goal: Develop a robust converter from Selenium Java code to Playwright JavaScript/TypeScript.
- Key Conversion Differences:
  - Selenium is based on the WebDriver protocol; Playwright uses CDP/WebSockets.
  - Selenium relies on implicit and explicit waits; Playwright features built-in auto-waiting.
  - Test runners differ (e.g., JUnit/TestNG vs. Playwright Test runner).

## Discoveries
- **North Star:** Develop a Selenium Java to Playwright JS/TS converter.
- **Integrations:** Convert TestNG Selenium Java tests into Playwright.
- **Source of Truth:** Users will input Selenium Java code via a UI.
- **Delivery Payload:** Results must be saved into a new directory and displayed in the UI.
- **Behavioral Rules:** Convert everything unconditionally.

## Constraints
- The UI must accept code input and be able to display output while writing generated files to the local system.
- The system must capture TestNG annotations and correctly migrate them to Playwright constructs.
