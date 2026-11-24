# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-04-26 08:24 to 2026-06-14 23:35
**Total Errors**: 504

## Overview

The analysis reveals 504 component (React) errors, with the most common error being 'TypeError' (74.4%). **89.5% occur on release**. Windows users account for 70.8% of all errors.

## Platform Distribution

- **Windows**: 357 errors (70.8%)
- **Linux**: 81 errors (16.1%)
- **Darwin**: 66 errors (13.1%)

## Channel Distribution

- **release**: 451 errors (89.5%)
- **default**: 31 errors (6.2%)
- **aurora**: 21 errors (4.2%)
- **nightly**: 1 errors (0.2%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 144 errors (28.6%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:616:5
```

**Affected:**
- Channels: release (140), aurora (4)
- Platforms: Windows (99), Linux (39), Darwin (6)

### 2. TypeError in EvaluationContextSelector - 137 errors (27.2%)

**Component:**
- Primary: `EvaluationContextSelector`

**Error location:**
```
get name@resource://devtools/client/fronts/targets/worker.js:35:5
```

**Affected:**
- Channels: release (136), aurora (1)
- Platforms: Windows (119), Darwin (12), Linux (6)

### 3. undefined in RequestListContentComponent - 20 errors (4.0%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (19), aurora (1)
- Platforms: Windows (17), Linux (2), Darwin (1)

### 4. TypeError in HTMLPreview - 20 errors (4.0%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (20)
- Platforms: Darwin (12), Windows (8)

### 5. undefined in Connect(MonitorPanel) - 13 errors (2.6%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (8), aurora (5)
- Platforms: Windows (13)

### 6. InternalError in ResponsePanel - 10 errors (2.0%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (10)
- Platforms: Windows (5), Linux (5)

### 7. undefined in JSTerm - 10 errors (2.0%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (10)
- Platforms: Windows (10)

### 8. TypeError in MenuButton - 10 errors (2.0%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (9), aurora (1)
- Platforms: Windows (8), Linux (1), Darwin (1)

### 9. TypeError in Outline - 7 errors (1.4%)

**Component:**
- Primary: `Outline`

**Error location:**
```
render@resource://devtools/client/debugger/src/components/PrimaryPanes/Outline.js:429:11
```

**Affected:**
- Channels: default (7)
- Platforms: Darwin (7)

### 10. undefined in button - 6 errors (1.2%)

**Component:**
- Primary: `button`

**Affected:**
- Channels: release (5), aurora (1)
- Platforms: Windows (6)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 144 occurrences (28.6%)
2. **TypeError in EvaluationContextSelector** - 137 occurrences (27.2%)
3. **undefined in RequestListContentComponent** - 20 occurrences (4.0%)
4. **TypeError in HTMLPreview** - 20 occurrences (4.0%)
5. **undefined in Connect(MonitorPanel)** - 13 occurrences (2.6%)
6. **InternalError in ResponsePanel** - 10 occurrences (2.0%)
7. **undefined in JSTerm** - 10 occurrences (2.0%)
8. **TypeError in MenuButton** - 10 occurrences (2.0%)
9. **TypeError in Outline** - 7 occurrences (1.4%)
10. **undefined in button** - 6 occurrences (1.2%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 28.6% of all errors (144 occurrences)
- 2. **release channel dominance**: 89.5% of errors are from release
- 3. **Platform-specific**: TypeError in EvaluationContextSelector is predominantly on Windows (119/137 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:616:5`
  - Impact: 28.6% of all errors

**Priority 2: TypeError in EvaluationContextSelector**
  - File location: `devtools/client/fronts/targets/worker.js:35:5`
  - Impact: 27.2% of all errors

**Priority 3: undefined in RequestListContentComponent**
  - Impact: 4.0% of all errors

**Priority 4: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 4.0% of all errors

**Priority 5: undefined in Connect(MonitorPanel)**
  - Impact: 2.6% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

504 errors recorded from 2026-04-26 08:24 to 2026-06-14 23:35. Top issues: TypeError in ConsoleSettings (144 errors), TypeError in EvaluationContextSelector (137 errors), undefined in RequestListContentComponent (20 errors). release channel represents 89.5% of errors. Windows accounts for 70.8% of errors.
