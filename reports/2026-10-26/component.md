# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-09-29 06:13 to 2026-10-25 23:17
**Total Errors**: 437

## Overview

The analysis reveals 437 component (React) errors, with the most common error being 'TypeError' (60.4%). **91.5% occur on release**. Windows users account for 81.0% of all errors.

## Platform Distribution

- **Windows**: 354 errors (81.0%)
- **Linux**: 47 errors (10.8%)
- **Darwin**: 36 errors (8.2%)

## Channel Distribution

- **release**: 400 errors (91.5%)
- **aurora**: 19 errors (4.3%)
- **beta**: 10 errors (2.3%)
- **nightly**: 6 errors (1.4%)
- **default**: 2 errors (0.5%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 129 errors (29.5%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (126), aurora (3)
- Platforms: Windows (98), Linux (27), Darwin (4)

### 2. TypeError in HTMLPreview - 96 errors (22.0%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (95), aurora (1)
- Platforms: Windows (82), Darwin (14)

### 3. Invariant Violation in AnimationListContainer - 20 errors (4.6%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: aurora (11), beta (9)
- Platforms: Windows (18), Darwin (2)

### 4. InternalError in EvaluationContextSelector - 18 errors (4.1%)

**Component:**
- Primary: `EvaluationContextSelector`

**Error location:**
```
get isContentProcess@resource://devtools/client/fronts/targets/target-mixin.js:353:31
```

**Affected:**
- Channels: release (18)
- Platforms: Windows (16), Darwin (1), Linux (1)

### 5. undefined in RequestListContentComponent - 14 errors (3.2%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (13), aurora (1)
- Platforms: Windows (7), Linux (5), Darwin (2)

### 6. InternalError in Connect(MonitorPanel) - 13 errors (3.0%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Error location:**
```
parseFilters@resource://devtools/client/netmonitor/src/utils/filter-text-utils.js:59:23
```

**Affected:**
- Channels: release (11), default (1), aurora (1)
- Platforms: Windows (11), Linux (2)

### 7. TypeError in ToolboxToolbar - 11 errors (2.5%)

**Component:**
- Primary: `ToolboxToolbar`

**Error location:**
```
render@resource://devtools/client/framework/components/ToolboxToolbar.js:548:32
```

**Affected:**
- Channels: release (11)
- Platforms: Windows (10), Darwin (1)

### 8. undefined in Connect(MonitorPanel) - 10 errors (2.3%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (10)
- Platforms: Windows (10)

### 9. ReferenceError in Breakpoint - 9 errors (2.1%)

**Component:**
- Primary: `Breakpoint`

**Error location:**
```
componentDidMount@resource://devtools/client/debugger/src/components/SecondaryPanes/Breakpoints/Breakpoint.js:136:23
```

**Affected:**
- Channels: release (9)
- Platforms: Windows (9)

### 10. undefined in JSTerm - 8 errors (1.8%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (8)
- Platforms: Windows (8)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 129 occurrences (29.5%)
2. **TypeError in HTMLPreview** - 96 occurrences (22.0%)
3. **Invariant Violation in AnimationListContainer** - 20 occurrences (4.6%)
4. **InternalError in EvaluationContextSelector** - 18 occurrences (4.1%)
5. **undefined in RequestListContentComponent** - 14 occurrences (3.2%)
6. **InternalError in Connect(MonitorPanel)** - 13 occurrences (3.0%)
7. **TypeError in ToolboxToolbar** - 11 occurrences (2.5%)
8. **undefined in Connect(MonitorPanel)** - 10 occurrences (2.3%)
9. **ReferenceError in Breakpoint** - 9 occurrences (2.1%)
10. **undefined in JSTerm** - 8 occurrences (1.8%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 29.5% of all errors (129 occurrences)
- 2. **release channel dominance**: 91.5% of errors are from release
- 3. **Platform-specific**: TypeError in HTMLPreview is predominantly on Windows (82/96 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 29.5% of all errors

**Priority 2: TypeError in HTMLPreview**
  - Impact: 22.0% of all errors

**Priority 3: Invariant Violation in AnimationListContainer**
  - File location: `devtools/client/shared/vendor/react-dom.mjs:30:15`
  - Impact: 4.6% of all errors

**Priority 4: InternalError in EvaluationContextSelector**
  - File location: `devtools/client/fronts/targets/target-mixin.js:353:31`
  - Impact: 4.1% of all errors

**Priority 5: undefined in RequestListContentComponent**
  - Impact: 3.2% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

437 errors recorded from 2026-09-29 06:13 to 2026-10-25 23:17. Top issues: TypeError in ConsoleSettings (129 errors), TypeError in HTMLPreview (96 errors), Invariant Violation in AnimationListContainer (20 errors). release channel represents 91.5% of errors. Windows accounts for 81.0% of errors.
