# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-10-14 13:39 to 2026-11-17 00:32
**Total Errors**: 438

## Overview

The analysis reveals 438 component (React) errors, with the most common error being 'TypeError' (46.3%). **93.6% occur on release**. Windows users account for 78.8% of all errors.

## Platform Distribution

- **Windows**: 345 errors (78.8%)
- **Linux**: 49 errors (11.2%)
- **Darwin**: 44 errors (10.0%)

## Channel Distribution

- **release**: 410 errors (93.6%)
- **aurora**: 14 errors (3.2%)
- **beta**: 12 errors (2.7%)
- **nightly**: 2 errors (0.5%)

## Error Breakdown by Category

### 1. Invariant Violation in AnimationListContainer - 148 errors (33.8%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: release (132), beta (10), aurora (6)
- Platforms: Windows (137), Darwin (6), Linux (5)

### 2. TypeError in ConsoleSettings - 109 errors (24.9%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (108), aurora (1)
- Platforms: Windows (77), Linux (26), Darwin (6)

### 3. TypeError in HTMLPreview - 48 errors (11.0%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (48)
- Platforms: Windows (29), Darwin (19)

### 4. undefined in RequestListContentComponent - 16 errors (3.7%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (14), nightly (1), aurora (1)
- Platforms: Windows (10), Linux (3), Darwin (3)

### 5. TypeError in MenuButton - 9 errors (2.1%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (8), aurora (1)
- Platforms: Windows (5), Darwin (3), Linux (1)

### 6. TypeError in ResponsePanel - 8 errors (1.8%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
renderJsonHtmlAndSource@resource://devtools/client/netmonitor/src/components/request-details/ResponsePanel.js:364:19
```

**Affected:**
- Channels: release (8)
- Platforms: Windows (6), Linux (2)

### 7. undefined in ResponsePanel - 5 errors (1.1%)

**Component:**
- Primary: `ResponsePanel`

**Affected:**
- Channels: release (4), aurora (1)
- Platforms: Windows (5)

### 8. undefined in LazyMessageList - 5 errors (1.1%)

**Component:**
- Primary: `LazyMessageList`

**Affected:**
- Channels: release (5)
- Platforms: Windows (4), Linux (1)

### 9. InternalError in EvaluationContextSelector - 5 errors (1.1%)

**Component:**
- Primary: `EvaluationContextSelector`

**Error location:**
```
get isContentProcess@resource://devtools/client/fronts/targets/target-mixin.js:353:31
```

**Affected:**
- Channels: release (5)
- Platforms: Windows (5)

### 10. undefined in Connect(MonitorPanel) - 5 errors (1.1%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (5)
- Platforms: Windows (5)

## Top Error Types Summary

1. **Invariant Violation in AnimationListContainer** - 148 occurrences (33.8%)
2. **TypeError in ConsoleSettings** - 109 occurrences (24.9%)
3. **TypeError in HTMLPreview** - 48 occurrences (11.0%)
4. **undefined in RequestListContentComponent** - 16 occurrences (3.7%)
5. **TypeError in MenuButton** - 9 occurrences (2.1%)
6. **TypeError in ResponsePanel** - 8 occurrences (1.8%)
7. **undefined in ResponsePanel** - 5 occurrences (1.1%)
8. **undefined in LazyMessageList** - 5 occurrences (1.1%)
9. **InternalError in EvaluationContextSelector** - 5 occurrences (1.1%)
10. **undefined in Connect(MonitorPanel)** - 5 occurrences (1.1%)

## Actionable Insights

- 1. **Invariant Violation in AnimationListContainer** accounts for 33.8% of all errors (148 occurrences)
- 2. **release channel dominance**: 93.6% of errors are from release
- 3. **Platform-specific**: Invariant Violation in AnimationListContainer is predominantly on Windows (137/148 errors)

## Recommendations

**Priority 1: Invariant Violation in AnimationListContainer**
  - File location: `devtools/client/shared/vendor/react-dom.mjs:30:15`
  - Impact: 33.8% of all errors

**Priority 2: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 24.9% of all errors

**Priority 3: TypeError in HTMLPreview**
  - Impact: 11.0% of all errors

**Priority 4: undefined in RequestListContentComponent**
  - Impact: 3.7% of all errors

**Priority 5: TypeError in MenuButton**
  - File location: `devtools/client/shared/components/menu/MenuButton.js:135:17`
  - Impact: 2.1% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

438 errors recorded from 2026-10-14 13:39 to 2026-11-17 00:32. Top issues: Invariant Violation in AnimationListContainer (148 errors), TypeError in ConsoleSettings (109 errors), TypeError in HTMLPreview (48 errors). release channel represents 93.6% of errors. Windows accounts for 78.8% of errors.
