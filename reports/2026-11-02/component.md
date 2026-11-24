# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-09-17 14:19 to 2026-11-04 11:10
**Total Errors**: 391

## Overview

The analysis reveals 391 component (React) errors, with the most common error being 'TypeError' (54.0%). **93.1% occur on release**. Windows users account for 81.1% of all errors.

## Platform Distribution

- **Windows**: 317 errors (81.1%)
- **Linux**: 41 errors (10.5%)
- **Darwin**: 33 errors (8.4%)

## Channel Distribution

- **release**: 364 errors (93.1%)
- **aurora**: 18 errors (4.6%)
- **beta**: 6 errors (1.5%)
- **nightly**: 3 errors (0.8%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 107 errors (27.4%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (101), aurora (5), nightly (1)
- Platforms: Windows (85), Linux (18), Darwin (4)

### 2. TypeError in HTMLPreview - 65 errors (16.6%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (62), aurora (3)
- Platforms: Windows (49), Darwin (16)

### 3. Invariant Violation in AnimationListContainer - 55 errors (14.1%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: release (45), beta (6), aurora (4)
- Platforms: Windows (46), Linux (6), Darwin (3)

### 4. InternalError in EvaluationContextSelector - 21 errors (5.4%)

**Component:**
- Primary: `EvaluationContextSelector`

**Error location:**
```
get isContentProcess@resource://devtools/client/fronts/targets/target-mixin.js:353:31
```

**Affected:**
- Channels: release (20), aurora (1)
- Platforms: Windows (21)

### 5. undefined in RequestListContentComponent - 15 errors (3.8%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (12), aurora (3)
- Platforms: Windows (9), Linux (6)

### 6. undefined in Connect(MonitorPanel) - 12 errors (3.1%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (12)
- Platforms: Windows (12)

### 7. InternalError in Connect(MonitorPanel) - 11 errors (2.8%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Error location:**
```
parseFilters@resource://devtools/client/netmonitor/src/utils/filter-text-utils.js:59:23
```

**Affected:**
- Channels: release (11)
- Platforms: Windows (9), Linux (2)

### 8. SyntaxError in MenuButton - 9 errors (2.3%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
load@resource://devtools/shared/loader/base-loader.sys.mjs:196:27
```

**Affected:**
- Channels: release (9)
- Platforms: Windows (9)

### 9. undefined in RequestListColumnFile - 6 errors (1.5%)

**Component:**
- Primary: `RequestListColumnFile`

**Affected:**
- Channels: release (6)
- Platforms: Windows (6)

### 10. TypeError in MenuButton - 6 errors (1.5%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (6)
- Platforms: Windows (4), Darwin (2)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 107 occurrences (27.4%)
2. **TypeError in HTMLPreview** - 65 occurrences (16.6%)
3. **Invariant Violation in AnimationListContainer** - 55 occurrences (14.1%)
4. **InternalError in EvaluationContextSelector** - 21 occurrences (5.4%)
5. **undefined in RequestListContentComponent** - 15 occurrences (3.8%)
6. **undefined in Connect(MonitorPanel)** - 12 occurrences (3.1%)
7. **InternalError in Connect(MonitorPanel)** - 11 occurrences (2.8%)
8. **SyntaxError in MenuButton** - 9 occurrences (2.3%)
9. **undefined in RequestListColumnFile** - 6 occurrences (1.5%)
10. **TypeError in MenuButton** - 6 occurrences (1.5%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 27.4% of all errors (107 occurrences)
- 2. **release channel dominance**: 93.1% of errors are from release
- 3. **Platform-specific**: Invariant Violation in AnimationListContainer is predominantly on Windows (46/55 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 27.4% of all errors

**Priority 2: TypeError in HTMLPreview**
  - Impact: 16.6% of all errors

**Priority 3: Invariant Violation in AnimationListContainer**
  - File location: `devtools/client/shared/vendor/react-dom.mjs:30:15`
  - Impact: 14.1% of all errors

**Priority 4: InternalError in EvaluationContextSelector**
  - File location: `devtools/client/fronts/targets/target-mixin.js:353:31`
  - Impact: 5.4% of all errors

**Priority 5: undefined in RequestListContentComponent**
  - Impact: 3.8% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

391 errors recorded from 2026-09-17 14:19 to 2026-11-04 11:10. Top issues: TypeError in ConsoleSettings (107 errors), TypeError in HTMLPreview (65 errors), Invariant Violation in AnimationListContainer (55 errors). release channel represents 93.1% of errors. Windows accounts for 81.1% of errors.
