# DevTools Toolbox Error Analysis - Component (React) Errors
**Total Errors**: 457

## Overview

The analysis reveals 457 component (React) errors, with the most common error being 'TypeError' (55.4%). **92.1% occur on release**. Windows users account for 77.7% of all errors.

## Platform Distribution

- **Windows**: 355 errors (77.7%)
- **Linux**: 56 errors (12.3%)
- **Darwin**: 46 errors (10.1%)

## Channel Distribution

- **release**: 421 errors (92.1%)
- **beta**: 16 errors (3.5%)
- **aurora**: 12 errors (2.6%)
- **default**: 8 errors (1.8%)

## Error Breakdown by Category

### 1. Invariant Violation in AnimationListContainer - 126 errors (27.6%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: release (120), aurora (3), default (2), beta (1)
- Platforms: Windows (98), Linux (18), Darwin (10)

### 2. TypeError in ConsoleSettings - 124 errors (27.1%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (121), aurora (3)
- Platforms: Windows (99), Linux (21), Darwin (4)

### 3. TypeError in HTMLPreview - 72 errors (15.8%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (71), aurora (1)
- Platforms: Windows (56), Darwin (16)

### 4. undefined in RequestListContentComponent - 13 errors (2.8%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (11), aurora (1), beta (1)
- Platforms: Windows (11), Linux (2)

### 5. undefined in Connect(MonitorPanel) - 11 errors (2.4%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (11)
- Platforms: Windows (11)

### 6. TypeError in ResponsePanel - 10 errors (2.2%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
renderJsonHtmlAndSource@resource://devtools/client/netmonitor/src/components/request-details/ResponsePanel.js:364:19
```

**Affected:**
- Channels: release (10)
- Platforms: Windows (5), Darwin (3), Linux (2)

### 7. TypeError in AnimationListContainer - 8 errors (1.8%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
getStr@resource://devtools/client/inspector/animation/utils/l10n.js:49:15
```

**Affected:**
- Channels: beta (7), aurora (1)
- Platforms: Windows (8)

### 8. TypeError in ColorPath - 7 errors (1.5%)

**Component:**
- Primary: `ColorPath`

**Error location:**
```
CssColor@resource://devtools/shared/css/color.js:60:5
```

**Affected:**
- Channels: beta (7)
- Platforms: Windows (7)

### 9. TypeError in RequestListColumnWaterfall - 5 errors (1.1%)

**Component:**
- Primary: `RequestListColumnWaterfall`

**Error location:**
```
requestData@resource://devtools/client/netmonitor/src/connector/index.js:531:5
```

**Affected:**
- Channels: release (5)
- Platforms: Windows (3), Darwin (1), Linux (1)

### 10. InternalError in Connect(MonitorPanel) - 4 errors (0.9%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Error location:**
```
parseFilters@resource://devtools/client/netmonitor/src/utils/filter-text-utils.js:59:23
```

**Affected:**
- Channels: release (4)
- Platforms: Windows (2), Linux (2)

## Top Error Types Summary

1. **Invariant Violation in AnimationListContainer** - 126 occurrences (27.6%)
2. **TypeError in ConsoleSettings** - 124 occurrences (27.1%)
3. **TypeError in HTMLPreview** - 72 occurrences (15.8%)
4. **undefined in RequestListContentComponent** - 13 occurrences (2.8%)
5. **undefined in Connect(MonitorPanel)** - 11 occurrences (2.4%)
6. **TypeError in ResponsePanel** - 10 occurrences (2.2%)
7. **TypeError in AnimationListContainer** - 8 occurrences (1.8%)
8. **TypeError in ColorPath** - 7 occurrences (1.5%)
9. **TypeError in RequestListColumnWaterfall** - 5 occurrences (1.1%)
10. **InternalError in Connect(MonitorPanel)** - 4 occurrences (0.9%)

## Actionable Insights

- 1. **Invariant Violation in AnimationListContainer** accounts for 27.6% of all errors (126 occurrences)
- 2. **release channel dominance**: 92.1% of errors are from release
- 3. **Platform-specific**: undefined in RequestListContentComponent is predominantly on Windows (11/13 errors)

## Recommendations

**Priority 1: Invariant Violation in AnimationListContainer**
  - File location: `devtools/client/shared/vendor/react-dom.mjs:30:15`
  - Impact: 27.6% of all errors

**Priority 2: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 27.1% of all errors

**Priority 3: TypeError in HTMLPreview**
  - Impact: 15.8% of all errors

**Priority 4: undefined in RequestListContentComponent**
  - Impact: 2.8% of all errors

**Priority 5: undefined in Connect(MonitorPanel)**
  - Impact: 2.4% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

457 errors recorded in the last 7 days. Top issues: Invariant Violation in AnimationListContainer (126 errors), TypeError in ConsoleSettings (124 errors), TypeError in HTMLPreview (72 errors). release channel represents 92.1% of errors. Windows accounts for 77.7% of errors.
