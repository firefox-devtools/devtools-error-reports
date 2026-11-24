# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-10-02 06:35 to 2026-11-22 23:44
**Total Errors**: 405

## Overview

The analysis reveals 405 component (React) errors, with the most common error being 'TypeError' (45.4%). **93.3% occur on release**. Windows users account for 75.3% of all errors.

## Platform Distribution

- **Windows**: 305 errors (75.3%)
- **Darwin**: 50 errors (12.3%)
- **Linux**: 50 errors (12.3%)

## Channel Distribution

- **release**: 378 errors (93.3%)
- **beta**: 14 errors (3.5%)
- **aurora**: 12 errors (3.0%)
- **nightly**: 1 errors (0.2%)

## Error Breakdown by Category

### 1. Invariant Violation in AnimationListContainer - 137 errors (33.8%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: release (116), beta (14), aurora (6), nightly (1)
- Platforms: Windows (105), Linux (18), Darwin (14)

### 2. TypeError in ConsoleSettings - 120 errors (29.6%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (120)
- Platforms: Windows (97), Linux (18), Darwin (5)

### 3. TypeError in HTMLPreview - 20 errors (4.9%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (20)
- Platforms: Darwin (11), Windows (9)

### 4. TypeError in MenuButton - 12 errors (3.0%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (12)
- Platforms: Darwin (7), Windows (4), Linux (1)

### 5. undefined in RequestListContentComponent - 12 errors (3.0%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (11), aurora (1)
- Platforms: Windows (9), Linux (2), Darwin (1)

### 6. NS_ERROR_MALFORMED_URI in HTMLPreview - 10 errors (2.5%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
#updatePreview@resource://devtools/client/netmonitor/src/components/previews/HtmlPreview.js:61:29
```

**Affected:**
- Channels: release (10)
- Platforms: Windows (8), Darwin (2)

### 7. TypeError in KeyframesProgressBar - 9 errors (2.2%)

**Component:**
- Primary: `KeyframesProgressBar`

**Error location:**
```
simulateAnimationForKeyframesProgressBar@resource://devtools/client/inspector/animation/animation.js:725:7
```

**Affected:**
- Channels: release (8), aurora (1)
- Platforms: Darwin (7), Windows (2)

### 8. InternalError in Connect(MonitorPanel) - 7 errors (1.7%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Error location:**
```
parseFilters@resource://devtools/client/netmonitor/src/utils/filter-text-utils.js:59:23
```

**Affected:**
- Channels: release (7)
- Platforms: Windows (4), Linux (3)

### 9. TypeError in RequestListColumnWaterfall - 5 errors (1.2%)

**Component:**
- Primary: `RequestListColumnWaterfall`

**Error location:**
```
requestData@resource://devtools/client/netmonitor/src/connector/index.js:531:5
```

**Affected:**
- Channels: release (5)
- Platforms: Windows (5)

### 10. InternalError in EvaluationContextSelector - 5 errors (1.2%)

**Component:**
- Primary: `EvaluationContextSelector`

**Error location:**
```
get isContentProcess@resource://devtools/client/fronts/targets/target-mixin.js:372:31
```

**Affected:**
- Channels: release (3), aurora (2)
- Platforms: Windows (5)

## Top Error Types Summary

1. **Invariant Violation in AnimationListContainer** - 137 occurrences (33.8%)
2. **TypeError in ConsoleSettings** - 120 occurrences (29.6%)
3. **TypeError in HTMLPreview** - 20 occurrences (4.9%)
4. **TypeError in MenuButton** - 12 occurrences (3.0%)
5. **undefined in RequestListContentComponent** - 12 occurrences (3.0%)
6. **NS_ERROR_MALFORMED_URI in HTMLPreview** - 10 occurrences (2.5%)
7. **TypeError in KeyframesProgressBar** - 9 occurrences (2.2%)
8. **InternalError in Connect(MonitorPanel)** - 7 occurrences (1.7%)
9. **TypeError in RequestListColumnWaterfall** - 5 occurrences (1.2%)
10. **InternalError in EvaluationContextSelector** - 5 occurrences (1.2%)

## Actionable Insights

- 1. **Invariant Violation in AnimationListContainer** accounts for 33.8% of all errors (137 occurrences)
- 2. **release channel dominance**: 93.3% of errors are from release
- 3. **Platform-specific**: TypeError in ConsoleSettings is predominantly on Windows (97/120 errors)

## Recommendations

**Priority 1: Invariant Violation in AnimationListContainer**
  - File location: `devtools/client/shared/vendor/react-dom.mjs:30:15`
  - Impact: 33.8% of all errors

**Priority 2: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 29.6% of all errors

**Priority 3: TypeError in HTMLPreview**
  - Impact: 4.9% of all errors

**Priority 4: TypeError in MenuButton**
  - File location: `devtools/client/shared/components/menu/MenuButton.js:135:17`
  - Impact: 3.0% of all errors

**Priority 5: undefined in RequestListContentComponent**
  - Impact: 3.0% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

405 errors recorded from 2026-10-02 06:35 to 2026-11-22 23:44. Top issues: Invariant Violation in AnimationListContainer (137 errors), TypeError in ConsoleSettings (120 errors), TypeError in HTMLPreview (20 errors). release channel represents 93.3% of errors. Windows accounts for 75.3% of errors.
