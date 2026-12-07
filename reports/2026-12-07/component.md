# DevTools Toolbox Error Analysis - Component (React) Errors
**Total Errors**: 430

## Overview

The analysis reveals 430 component (React) errors, with the most common error being 'TypeError' (45.1%). **91.9% occur on release**. Windows users account for 78.1% of all errors.

## Platform Distribution

- **Windows**: 336 errors (78.1%)
- **Linux**: 64 errors (14.9%)
- **Darwin**: 30 errors (7.0%)

## Channel Distribution

- **release**: 395 errors (91.9%)
- **aurora**: 20 errors (4.7%)
- **beta**: 10 errors (2.3%)
- **default**: 3 errors (0.7%)
- **nightly**: 1 errors (0.2%)
- **unknown**: 1 errors (0.2%)

## Error Breakdown by Category

### 1. Invariant Violation in AnimationListContainer - 128 errors (29.8%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: release (107), aurora (11), beta (10)
- Platforms: Windows (102), Darwin (13), Linux (13)

### 2. TypeError in ConsoleSettings - 115 errors (26.7%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (111), aurora (4)
- Platforms: Windows (95), Linux (18), Darwin (2)

### 3. undefined in RequestListContentComponent - 19 errors (4.4%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (17), aurora (2)
- Platforms: Windows (17), Linux (2)

### 4. undefined in Connect(MonitorPanel) - 13 errors (3.0%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (13)
- Platforms: Windows (13)

### 5. TypeError in HTMLPreview - 12 errors (2.8%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (12)
- Platforms: Darwin (6), Windows (6)

### 6. TypeError in MenuButton - 12 errors (2.8%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (10), default (2)
- Platforms: Windows (6), Darwin (3), Linux (3)

### 7. TypeError in ToolboxToolbar - 12 errors (2.8%)

**Component:**
- Primary: `ToolboxToolbar`

**Error location:**
```
render@resource://devtools/client/framework/components/ToolboxToolbar.js:548:32
```

**Affected:**
- Channels: release (12)
- Platforms: Linux (9), Windows (3)

### 8. InternalError in Connect(MonitorPanel) - 10 errors (2.3%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Error location:**
```
parseFilters@resource://devtools/client/netmonitor/src/utils/filter-text-utils.js:59:23
```

**Affected:**
- Channels: release (10)
- Platforms: Windows (8), Linux (2)

### 9. TypeError in ResponsePanel - 9 errors (2.1%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
renderJsonHtmlAndSource@resource://devtools/client/netmonitor/src/components/request-details/ResponsePanel.js:364:19
```

**Affected:**
- Channels: release (9)
- Platforms: Windows (6), Linux (2), Darwin (1)

### 10. TypeError in RequestListColumnWaterfall - 5 errors (1.2%)

**Component:**
- Primary: `RequestListColumnWaterfall`

**Error location:**
```
requestData@resource://devtools/client/netmonitor/src/connector/index.js:531:5
```

**Affected:**
- Channels: release (5)
- Platforms: Windows (3), Darwin (1), Linux (1)

## Top Error Types Summary

1. **Invariant Violation in AnimationListContainer** - 128 occurrences (29.8%)
2. **TypeError in ConsoleSettings** - 115 occurrences (26.7%)
3. **undefined in RequestListContentComponent** - 19 occurrences (4.4%)
4. **undefined in Connect(MonitorPanel)** - 13 occurrences (3.0%)
5. **TypeError in HTMLPreview** - 12 occurrences (2.8%)
6. **TypeError in MenuButton** - 12 occurrences (2.8%)
7. **TypeError in ToolboxToolbar** - 12 occurrences (2.8%)
8. **InternalError in Connect(MonitorPanel)** - 10 occurrences (2.3%)
9. **TypeError in ResponsePanel** - 9 occurrences (2.1%)
10. **TypeError in RequestListColumnWaterfall** - 5 occurrences (1.2%)

## Actionable Insights

- 1. **Invariant Violation in AnimationListContainer** accounts for 29.8% of all errors (128 occurrences)
- 2. **release channel dominance**: 91.9% of errors are from release
- 3. **Platform-specific**: TypeError in ConsoleSettings is predominantly on Windows (95/115 errors)

## Recommendations

**Priority 1: Invariant Violation in AnimationListContainer**
  - File location: `devtools/client/shared/vendor/react-dom.mjs:30:15`
  - Impact: 29.8% of all errors

**Priority 2: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 26.7% of all errors

**Priority 3: undefined in RequestListContentComponent**
  - Impact: 4.4% of all errors

**Priority 4: undefined in Connect(MonitorPanel)**
  - Impact: 3.0% of all errors

**Priority 5: TypeError in HTMLPreview**
  - Impact: 2.8% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

430 errors recorded in the last 7 days. Top issues: Invariant Violation in AnimationListContainer (128 errors), TypeError in ConsoleSettings (115 errors), undefined in RequestListContentComponent (19 errors). release channel represents 91.9% of errors. Windows accounts for 78.1% of errors.
