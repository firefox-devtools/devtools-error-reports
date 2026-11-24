# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-09-28 18:12 to 2026-10-18 20:31
**Total Errors**: 310

## Overview

The analysis reveals 310 component (React) errors, with the most common error being 'TypeError' (61.6%). **95.5% occur on release**. Windows users account for 71.3% of all errors.

## Platform Distribution

- **Windows**: 221 errors (71.3%)
- **Darwin**: 46 errors (14.8%)
- **Linux**: 43 errors (13.9%)

## Channel Distribution

- **release**: 296 errors (95.5%)
- **aurora**: 8 errors (2.6%)
- **beta**: 6 errors (1.9%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 118 errors (38.1%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (116), beta (1), aurora (1)
- Platforms: Windows (99), Linux (15), Darwin (4)

### 2. TypeError in HTMLPreview - 28 errors (9.0%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (27), aurora (1)
- Platforms: Darwin (25), Windows (3)

### 3. InternalError in ResponsePanel - 18 errors (5.8%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:777:51
```

**Affected:**
- Channels: release (18)
- Platforms: Windows (10), Linux (5), Darwin (3)

### 4. undefined in RequestListContentComponent - 16 errors (5.2%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (15), aurora (1)
- Platforms: Windows (9), Linux (6), Darwin (1)

### 5. TypeError in MenuButton - 13 errors (4.2%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (13)
- Platforms: Windows (6), Linux (4), Darwin (3)

### 6. undefined in JSTerm - 12 errors (3.9%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (12)
- Platforms: Windows (12)

### 7. Invariant Violation in AnimationListContainer - 9 errors (2.9%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: aurora (5), beta (4)
- Platforms: Windows (9)

### 8. TypeError in Editor - 9 errors (2.9%)

**Component:**
- Primary: `Editor`

**Error location:**
```
lineInner@resource://devtools/client/shared/sourceeditor/codemirror6/codemirror6.bundle.mjs:1:5250
```

**Affected:**
- Channels: release (9)
- Platforms: Windows (9)

### 9. InternalError in Connect(MonitorPanel) - 8 errors (2.6%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Error location:**
```
parseFilters@resource://devtools/client/netmonitor/src/utils/filter-text-utils.js:59:23
```

**Affected:**
- Channels: release (8)
- Platforms: Windows (6), Linux (2)

### 10. InternalError in ResponsePanel - 7 errors (2.3%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (7)
- Platforms: Linux (6), Darwin (1)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 118 occurrences (38.1%)
2. **TypeError in HTMLPreview** - 28 occurrences (9.0%)
3. **InternalError in ResponsePanel** - 18 occurrences (5.8%)
4. **undefined in RequestListContentComponent** - 16 occurrences (5.2%)
5. **TypeError in MenuButton** - 13 occurrences (4.2%)
6. **undefined in JSTerm** - 12 occurrences (3.9%)
7. **Invariant Violation in AnimationListContainer** - 9 occurrences (2.9%)
8. **TypeError in Editor** - 9 occurrences (2.9%)
9. **InternalError in Connect(MonitorPanel)** - 8 occurrences (2.6%)
10. **InternalError in ResponsePanel** - 7 occurrences (2.3%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 38.1% of all errors (118 occurrences)
- 2. **release channel dominance**: 95.5% of errors are from release
- 3. **Platform-specific**: TypeError in ConsoleSettings is predominantly on Windows (99/118 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 38.1% of all errors

**Priority 2: TypeError in HTMLPreview**
  - Impact: 9.0% of all errors

**Priority 3: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:777:51`
  - Impact: 5.8% of all errors

**Priority 4: undefined in RequestListContentComponent**
  - Impact: 5.2% of all errors

**Priority 5: TypeError in MenuButton**
  - File location: `devtools/client/shared/components/menu/MenuButton.js:135:17`
  - Impact: 4.2% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

310 errors recorded from 2026-09-28 18:12 to 2026-10-18 20:31. Top issues: TypeError in ConsoleSettings (118 errors), TypeError in HTMLPreview (28 errors), InternalError in ResponsePanel (18 errors). release channel represents 95.5% of errors. Windows accounts for 71.3% of errors.
