# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-08-01 21:03 to 2026-09-06 23:35
**Total Errors**: 391

## Overview

The analysis reveals 391 component (React) errors, with the most common error being 'TypeError' (74.7%). **95.4% occur on release**. Windows users account for 75.7% of all errors.

## Platform Distribution

- **Windows**: 296 errors (75.7%)
- **Linux**: 50 errors (12.8%)
- **Darwin**: 44 errors (11.3%)
- **OpenBSD**: 1 errors (0.3%)

## Channel Distribution

- **release**: 373 errors (95.4%)
- **aurora**: 13 errors (3.3%)
- **default**: 2 errors (0.5%)
- **esr**: 2 errors (0.5%)
- **nightly**: 1 errors (0.3%)

## Error Breakdown by Category

### 1. TypeError in HTMLPreview - 95 errors (24.3%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (94), aurora (1)
- Platforms: Windows (80), Darwin (14), Linux (1)

### 2. TypeError in ConsoleSettings - 95 errors (24.3%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (93), default (1), aurora (1)
- Platforms: Windows (74), Linux (17), Darwin (3), OpenBSD (1)

### 3. TypeError in ConsoleSettings - 23 errors (5.9%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:620:5
```

**Affected:**
- Channels: release (23)
- Platforms: Linux (13), Windows (8), Darwin (2)

### 4. InternalError in ResponsePanel - 17 errors (4.3%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (17)
- Platforms: Windows (10), Linux (6), Darwin (1)

### 5. TypeError in HTMLPreview - 16 errors (4.1%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (14), esr (2)
- Platforms: Windows (16)

### 6. undefined in RequestListContentComponent - 13 errors (3.3%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (13)
- Platforms: Windows (9), Linux (3), Darwin (1)

### 7. TypeError in MenuButton - 11 errors (2.8%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (8), aurora (3)
- Platforms: Windows (7), Darwin (4)

### 8. Invariant Violation in Connect(ObjectInspector) - 9 errors (2.3%)

**Component:**
- Primary: `Connect(ObjectInspector)`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: release (8), aurora (1)
- Platforms: Darwin (7), Windows (2)

### 9. TypeError in RequestListColumnWaterfall - 7 errors (1.8%)

**Component:**
- Primary: `RequestListColumnWaterfall`

**Error location:**
```
requestData@resource://devtools/client/netmonitor/src/connector/index.js:531:5
```

**Affected:**
- Channels: release (7)
- Platforms: Windows (7)

### 10. TypeError in MenuButton - 7 errors (1.8%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
MenuButton@resource://devtools/client/shared/components/menu/MenuButton.js:106:7
```

**Affected:**
- Channels: release (5), aurora (2)
- Platforms: Windows (6), Darwin (1)

## Top Error Types Summary

1. **TypeError in HTMLPreview** - 95 occurrences (24.3%)
2. **TypeError in ConsoleSettings** - 95 occurrences (24.3%)
3. **TypeError in ConsoleSettings** - 23 occurrences (5.9%)
4. **InternalError in ResponsePanel** - 17 occurrences (4.3%)
5. **TypeError in HTMLPreview** - 16 occurrences (4.1%)
6. **undefined in RequestListContentComponent** - 13 occurrences (3.3%)
7. **TypeError in MenuButton** - 11 occurrences (2.8%)
8. **Invariant Violation in Connect(ObjectInspector)** - 9 occurrences (2.3%)
9. **TypeError in RequestListColumnWaterfall** - 7 occurrences (1.8%)
10. **TypeError in MenuButton** - 7 occurrences (1.8%)

## Actionable Insights

- 1. **TypeError in HTMLPreview** accounts for 24.3% of all errors (95 occurrences)
- 2. **release channel dominance**: 95.4% of errors are from release
- 3. **Platform-specific**: TypeError in HTMLPreview is predominantly on Windows (80/95 errors)

## Recommendations

**Priority 1: TypeError in HTMLPreview**
  - Impact: 24.3% of all errors

**Priority 2: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 24.3% of all errors

**Priority 3: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:620:5`
  - Impact: 5.9% of all errors

**Priority 4: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:719:51`
  - Impact: 4.3% of all errors

**Priority 5: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 4.1% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

391 errors recorded from 2026-08-01 21:03 to 2026-09-06 23:35. Top issues: TypeError in HTMLPreview (95 errors), TypeError in ConsoleSettings (95 errors), TypeError in ConsoleSettings (23 errors). release channel represents 95.4% of errors. Windows accounts for 75.7% of errors.
