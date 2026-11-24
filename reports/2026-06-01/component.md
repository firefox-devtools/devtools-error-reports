# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-04-28 18:58 to 2026-05-31 23:52
**Total Errors**: 568

## Overview

The analysis reveals 568 component (React) errors, with the most common error being 'TypeError' (75.9%). **96.1% occur on release**. Windows users account for 81.2% of all errors.

## Platform Distribution

- **Windows**: 461 errors (81.2%)
- **Darwin**: 54 errors (9.5%)
- **Linux**: 53 errors (9.3%)

## Channel Distribution

- **release**: 546 errors (96.1%)
- **aurora**: 17 errors (3.0%)
- **default**: 5 errors (0.9%)

## Error Breakdown by Category

### 1. TypeError in EvaluationContextSelector - 228 errors (40.1%)

**Component:**
- Primary: `EvaluationContextSelector`

**Error location:**
```
get name@resource://devtools/client/fronts/targets/worker.js:35:5
```

**Affected:**
- Channels: release (228)
- Platforms: Windows (206), Darwin (17), Linux (5)

### 2. TypeError in ConsoleSettings - 113 errors (19.9%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:616:5
```

**Affected:**
- Channels: release (112), aurora (1)
- Platforms: Windows (83), Linux (29), Darwin (1)

### 3. undefined in RequestListContentComponent - 22 errors (3.9%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (19), aurora (3)
- Platforms: Windows (19), Linux (2), Darwin (1)

### 4. TypeError in HTMLPreview - 22 errors (3.9%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (21), aurora (1)
- Platforms: Darwin (11), Windows (11)

### 5. TypeError in MenuButton - 17 errors (3.0%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (14), default (2), aurora (1)
- Platforms: Windows (9), Linux (4), Darwin (4)

### 6. undefined in JSTerm - 17 errors (3.0%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (17)
- Platforms: Windows (17)

### 7. InternalError in ResponsePanel - 16 errors (2.8%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (16)
- Platforms: Windows (15), Linux (1)

### 8. TypeError in HTMLPreview - 16 errors (2.8%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:42:5
```

**Affected:**
- Channels: release (16)
- Platforms: Darwin (9), Windows (6), Linux (1)

### 9. undefined in Connect(MonitorPanel) - 8 errors (1.4%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (7), aurora (1)
- Platforms: Windows (8)

### 10. TypeError in ConsoleOutput - 6 errors (1.1%)

**Component:**
- Primary: `ConsoleOutput`

**Error location:**
```
componentDidUpdate@resource://devtools/client/webconsole/components/Output/ConsoleOutput.js:222:48
```

**Affected:**
- Channels: release (4), aurora (2)
- Platforms: Darwin (3), Windows (2), Linux (1)

## Top Error Types Summary

1. **TypeError in EvaluationContextSelector** - 228 occurrences (40.1%)
2. **TypeError in ConsoleSettings** - 113 occurrences (19.9%)
3. **undefined in RequestListContentComponent** - 22 occurrences (3.9%)
4. **TypeError in HTMLPreview** - 22 occurrences (3.9%)
5. **TypeError in MenuButton** - 17 occurrences (3.0%)
6. **undefined in JSTerm** - 17 occurrences (3.0%)
7. **InternalError in ResponsePanel** - 16 occurrences (2.8%)
8. **TypeError in HTMLPreview** - 16 occurrences (2.8%)
9. **undefined in Connect(MonitorPanel)** - 8 occurrences (1.4%)
10. **TypeError in ConsoleOutput** - 6 occurrences (1.1%)

## Actionable Insights

- 1. **TypeError in EvaluationContextSelector** accounts for 40.1% of all errors (228 occurrences)
- 2. **release channel dominance**: 96.1% of errors are from release
- 3. **Platform-specific**: TypeError in EvaluationContextSelector is predominantly on Windows (206/228 errors)

## Recommendations

**Priority 1: TypeError in EvaluationContextSelector**
  - File location: `devtools/client/fronts/targets/worker.js:35:5`
  - Impact: 40.1% of all errors

**Priority 2: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:616:5`
  - Impact: 19.9% of all errors

**Priority 3: undefined in RequestListContentComponent**
  - Impact: 3.9% of all errors

**Priority 4: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 3.9% of all errors

**Priority 5: TypeError in MenuButton**
  - File location: `devtools/client/shared/components/menu/MenuButton.js:135:17`
  - Impact: 3.0% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

568 errors recorded from 2026-04-28 18:58 to 2026-05-31 23:52. Top issues: TypeError in EvaluationContextSelector (228 errors), TypeError in ConsoleSettings (113 errors), undefined in RequestListContentComponent (22 errors). release channel represents 96.1% of errors. Windows accounts for 81.2% of errors.
