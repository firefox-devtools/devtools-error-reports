# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-05-22 10:39 to 2026-06-08 22:51
**Total Errors**: 531

## Overview

The analysis reveals 531 component (React) errors, with the most common error being 'TypeError' (73.3%). **91.7% occur on release**. Windows users account for 74.2% of all errors.

## Platform Distribution

- **Windows**: 394 errors (74.2%)
- **Linux**: 77 errors (14.5%)
- **Darwin**: 60 errors (11.3%)

## Channel Distribution

- **release**: 487 errors (91.7%)
- **default**: 23 errors (4.3%)
- **aurora**: 20 errors (3.8%)
- **beta**: 1 errors (0.2%)

## Error Breakdown by Category

### 1. TypeError in EvaluationContextSelector - 159 errors (29.9%)

**Component:**
- Primary: `EvaluationContextSelector`

**Error location:**
```
get name@resource://devtools/client/fronts/targets/worker.js:35:5
```

**Affected:**
- Channels: release (157), aurora (2)
- Platforms: Windows (135), Darwin (20), Linux (4)

### 2. TypeError in ConsoleSettings - 148 errors (27.9%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:616:5
```

**Affected:**
- Channels: release (144), aurora (4)
- Platforms: Windows (100), Linux (40), Darwin (8)

### 3. undefined in RequestListContentComponent - 17 errors (3.2%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (16), aurora (1)
- Platforms: Windows (14), Linux (2), Darwin (1)

### 4. TypeError in HTMLPreview - 14 errors (2.6%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (13), aurora (1)
- Platforms: Windows (8), Darwin (6)

### 5. TypeError in MenuButton - 13 errors (2.4%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (10), aurora (2), default (1)
- Platforms: Windows (10), Linux (2), Darwin (1)

### 6. undefined in JSTerm - 12 errors (2.3%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (12)
- Platforms: Windows (12)

### 7. SyntaxError in SourcePreview - 10 errors (1.9%)

**Component:**
- Primary: `SourcePreview`

**Error location:**
```
#setupCm6@resource://devtools/client/shared/sourceeditor/editor.js:765:47
```

**Affected:**
- Channels: release (6), default (4)
- Platforms: Windows (6), Linux (4)

### 8. TypeError in HTMLPreview - 9 errors (1.7%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:42:5
```

**Affected:**
- Channels: release (9)
- Platforms: Darwin (5), Windows (4)

### 9. undefined in Connect(MonitorPanel) - 9 errors (1.7%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (7), aurora (2)
- Platforms: Windows (9)

### 10. Error in NetworkDetailsBar - 9 errors (1.7%)

**Component:**
- Primary: `NetworkDetailsBar`

**Error location:**
```
load@resource://devtools/shared/loader/base-loader.sys.mjs:206:15
```

**Affected:**
- Channels: release (9)
- Platforms: Windows (9)

## Top Error Types Summary

1. **TypeError in EvaluationContextSelector** - 159 occurrences (29.9%)
2. **TypeError in ConsoleSettings** - 148 occurrences (27.9%)
3. **undefined in RequestListContentComponent** - 17 occurrences (3.2%)
4. **TypeError in HTMLPreview** - 14 occurrences (2.6%)
5. **TypeError in MenuButton** - 13 occurrences (2.4%)
6. **undefined in JSTerm** - 12 occurrences (2.3%)
7. **SyntaxError in SourcePreview** - 10 occurrences (1.9%)
8. **TypeError in HTMLPreview** - 9 occurrences (1.7%)
9. **undefined in Connect(MonitorPanel)** - 9 occurrences (1.7%)
10. **Error in NetworkDetailsBar** - 9 occurrences (1.7%)

## Actionable Insights

- 1. **TypeError in EvaluationContextSelector** accounts for 29.9% of all errors (159 occurrences)
- 2. **release channel dominance**: 91.7% of errors are from release
- 3. **Platform-specific**: TypeError in EvaluationContextSelector is predominantly on Windows (135/159 errors)

## Recommendations

**Priority 1: TypeError in EvaluationContextSelector**
  - File location: `devtools/client/fronts/targets/worker.js:35:5`
  - Impact: 29.9% of all errors

**Priority 2: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:616:5`
  - Impact: 27.9% of all errors

**Priority 3: undefined in RequestListContentComponent**
  - Impact: 3.2% of all errors

**Priority 4: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 2.6% of all errors

**Priority 5: TypeError in MenuButton**
  - File location: `devtools/client/shared/components/menu/MenuButton.js:135:17`
  - Impact: 2.4% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

531 errors recorded from 2026-05-22 10:39 to 2026-06-08 22:51. Top issues: TypeError in EvaluationContextSelector (159 errors), TypeError in ConsoleSettings (148 errors), undefined in RequestListContentComponent (17 errors). release channel represents 91.7% of errors. Windows accounts for 74.2% of errors.
