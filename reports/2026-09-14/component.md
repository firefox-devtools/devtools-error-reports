# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-07-16 16:05 to 2026-09-13 22:59
**Total Errors**: 356

## Overview

The analysis reveals 356 component (React) errors, with the most common error being 'TypeError' (65.2%). **93.0% occur on release**. Windows users account for 73.0% of all errors.

## Platform Distribution

- **Windows**: 260 errors (73.0%)
- **Darwin**: 52 errors (14.6%)
- **Linux**: 44 errors (12.4%)

## Channel Distribution

- **release**: 331 errors (93.0%)
- **aurora**: 19 errors (5.3%)
- **default**: 3 errors (0.8%)
- **beta**: 2 errors (0.6%)
- **nightly**: 1 errors (0.3%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 105 errors (29.5%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (100), aurora (4), nightly (1)
- Platforms: Windows (86), Linux (13), Darwin (6)

### 2. TypeError in HTMLPreview - 63 errors (17.7%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (61), aurora (2)
- Platforms: Windows (45), Darwin (16), Linux (2)

### 3. InternalError in ResponsePanel - 17 errors (4.8%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (15), aurora (2)
- Platforms: Windows (10), Darwin (7)

### 4. undefined in RequestListContentComponent - 16 errors (4.5%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (16)
- Platforms: Windows (10), Linux (5), Darwin (1)

### 5. TypeError in WelcomeBox - 11 errors (3.1%)

**Component:**
- Primary: `WelcomeBox`

**Error location:**
```
stringifyFromElectronKey@resource://devtools/client/shared/key-shortcuts.js:228:5
```

**Affected:**
- Channels: release (11)
- Platforms: Windows (10), Linux (1)

### 6. undefined in ResponsePanel - 10 errors (2.8%)

**Component:**
- Primary: `ResponsePanel`

**Affected:**
- Channels: release (9), beta (1)
- Platforms: Windows (10)

### 7. TypeError in ConsoleSettings - 9 errors (2.5%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:620:5
```

**Affected:**
- Channels: release (9)
- Platforms: Linux (6), Windows (3)

### 8. undefined in Connect(MonitorPanel) - 9 errors (2.5%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (8), aurora (1)
- Platforms: Windows (8), Darwin (1)

### 9. InternalError in Connect(MonitorPanel) - 8 errors (2.2%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Error location:**
```
parseFilters@resource://devtools/client/netmonitor/src/utils/filter-text-utils.js:59:23
```

**Affected:**
- Channels: release (7), aurora (1)
- Platforms: Windows (8)

### 10. TypeError in HTMLPreview - 8 errors (2.2%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (8)
- Platforms: Darwin (5), Windows (3)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 105 occurrences (29.5%)
2. **TypeError in HTMLPreview** - 63 occurrences (17.7%)
3. **InternalError in ResponsePanel** - 17 occurrences (4.8%)
4. **undefined in RequestListContentComponent** - 16 occurrences (4.5%)
5. **TypeError in WelcomeBox** - 11 occurrences (3.1%)
6. **undefined in ResponsePanel** - 10 occurrences (2.8%)
7. **TypeError in ConsoleSettings** - 9 occurrences (2.5%)
8. **undefined in Connect(MonitorPanel)** - 9 occurrences (2.5%)
9. **InternalError in Connect(MonitorPanel)** - 8 occurrences (2.2%)
10. **TypeError in HTMLPreview** - 8 occurrences (2.2%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 29.5% of all errors (105 occurrences)
- 2. **release channel dominance**: 93.0% of errors are from release
- 3. **Platform-specific**: TypeError in ConsoleSettings is predominantly on Windows (86/105 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 29.5% of all errors

**Priority 2: TypeError in HTMLPreview**
  - Impact: 17.7% of all errors

**Priority 3: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:719:51`
  - Impact: 4.8% of all errors

**Priority 4: undefined in RequestListContentComponent**
  - Impact: 4.5% of all errors

**Priority 5: TypeError in WelcomeBox**
  - File location: `devtools/client/shared/key-shortcuts.js:228:5`
  - Impact: 3.1% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

356 errors recorded from 2026-07-16 16:05 to 2026-09-13 22:59. Top issues: TypeError in ConsoleSettings (105 errors), TypeError in HTMLPreview (63 errors), InternalError in ResponsePanel (17 errors). release channel represents 93.0% of errors. Windows accounts for 73.0% of errors.
