# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-09-13 06:20 to 2026-09-21 23:15
**Total Errors**: 238

## Overview

The analysis reveals 238 component (React) errors, with the most common error being 'TypeError' (64.3%). **94.5% occur on release**. Windows users account for 80.3% of all errors.

## Platform Distribution

- **Windows**: 191 errors (80.3%)
- **Linux**: 24 errors (10.1%)
- **Darwin**: 23 errors (9.7%)

## Channel Distribution

- **release**: 225 errors (94.5%)
- **aurora**: 9 errors (3.8%)
- **default**: 4 errors (1.7%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 99 errors (41.6%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (98), aurora (1)
- Platforms: Windows (79), Linux (16), Darwin (4)

### 2. TypeError in HTMLPreview - 24 errors (10.1%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (23), aurora (1)
- Platforms: Windows (17), Darwin (6), Linux (1)

### 3. undefined in RequestListContentComponent - 11 errors (4.6%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (11)
- Platforms: Windows (10), Linux (1)

### 4. undefined in Connect(MonitorPanel) - 10 errors (4.2%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (10)
- Platforms: Windows (10)

### 5. InternalError in ResponsePanel - 8 errors (3.4%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (8)
- Platforms: Windows (6), Darwin (2)

### 6. NS_ERROR_MALFORMED_URI in HTMLPreview - 7 errors (2.9%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
#updatePreview@resource://devtools/client/netmonitor/src/components/previews/HtmlPreview.js:61:29
```

**Affected:**
- Channels: release (7)
- Platforms: Windows (7)

### 7. TypeError in MenuButton - 6 errors (2.5%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
createFrameList/<@resource://devtools/client/framework/components/ToolboxToolbar.js:376:9
```

**Affected:**
- Channels: release (6)
- Platforms: Windows (6)

### 8. InternalError in EvaluationContextSelector - 5 errors (2.1%)

**Component:**
- Primary: `EvaluationContextSelector`

**Error location:**
```
get isContentProcess@resource://devtools/client/fronts/targets/target-mixin.js:353:31
```

**Affected:**
- Channels: release (5)
- Platforms: Windows (5)

### 9. TypeError in MenuButton - 5 errors (2.1%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (5)
- Platforms: Windows (4), Darwin (1)

### 10. undefined in button - 4 errors (1.7%)

**Component:**
- Primary: `button`

**Affected:**
- Channels: release (4)
- Platforms: Windows (4)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 99 occurrences (41.6%)
2. **TypeError in HTMLPreview** - 24 occurrences (10.1%)
3. **undefined in RequestListContentComponent** - 11 occurrences (4.6%)
4. **undefined in Connect(MonitorPanel)** - 10 occurrences (4.2%)
5. **InternalError in ResponsePanel** - 8 occurrences (3.4%)
6. **NS_ERROR_MALFORMED_URI in HTMLPreview** - 7 occurrences (2.9%)
7. **TypeError in MenuButton** - 6 occurrences (2.5%)
8. **InternalError in EvaluationContextSelector** - 5 occurrences (2.1%)
9. **TypeError in MenuButton** - 5 occurrences (2.1%)
10. **undefined in button** - 4 occurrences (1.7%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 41.6% of all errors (99 occurrences)
- 2. **release channel dominance**: 94.5% of errors are from release
- 3. **Platform-specific**: undefined in RequestListContentComponent is predominantly on Windows (10/11 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 41.6% of all errors

**Priority 2: TypeError in HTMLPreview**
  - Impact: 10.1% of all errors

**Priority 3: undefined in RequestListContentComponent**
  - Impact: 4.6% of all errors

**Priority 4: undefined in Connect(MonitorPanel)**
  - Impact: 4.2% of all errors

**Priority 5: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:719:51`
  - Impact: 3.4% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

238 errors recorded from 2026-09-13 06:20 to 2026-09-21 23:15. Top issues: TypeError in ConsoleSettings (99 errors), TypeError in HTMLPreview (24 errors), undefined in RequestListContentComponent (11 errors). release channel represents 94.5% of errors. Windows accounts for 80.3% of errors.
