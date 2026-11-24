# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-10-04 16:01 to 2026-11-08 23:13
**Total Errors**: 411

## Overview

The analysis reveals 411 component (React) errors, with the most common error being 'TypeError' (49.1%). **93.4% occur on release**. Windows users account for 78.1% of all errors.

## Platform Distribution

- **Windows**: 321 errors (78.1%)
- **Linux**: 50 errors (12.2%)
- **Darwin**: 40 errors (9.7%)

## Channel Distribution

- **release**: 384 errors (93.4%)
- **aurora**: 15 errors (3.6%)
- **beta**: 8 errors (1.9%)
- **nightly**: 3 errors (0.7%)
- **default**: 1 errors (0.2%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 123 errors (29.9%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (115), aurora (4), nightly (3), beta (1)
- Platforms: Windows (98), Linux (21), Darwin (4)

### 2. Invariant Violation in AnimationListContainer - 106 errors (25.8%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: release (90), aurora (9), beta (7)
- Platforms: Windows (95), Linux (6), Darwin (5)

### 3. TypeError in HTMLPreview - 32 errors (7.8%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (32)
- Platforms: Darwin (21), Windows (11)

### 4. InternalError in EvaluationContextSelector - 15 errors (3.6%)

**Component:**
- Primary: `EvaluationContextSelector`

**Error location:**
```
get isContentProcess@resource://devtools/client/fronts/targets/target-mixin.js:353:31
```

**Affected:**
- Channels: release (15)
- Platforms: Windows (15)

### 5. undefined in RequestListContentComponent - 14 errors (3.4%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (14)
- Platforms: Windows (12), Linux (2)

### 6. TypeError in MenuButton - 13 errors (3.2%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (13)
- Platforms: Windows (8), Darwin (3), Linux (2)

### 7. InternalError in Connect(MonitorPanel) - 10 errors (2.4%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Error location:**
```
parseFilters@resource://devtools/client/netmonitor/src/utils/filter-text-utils.js:59:23
```

**Affected:**
- Channels: release (10)
- Platforms: Windows (7), Linux (3)

### 8. TypeError in RequestListColumnWaterfall - 6 errors (1.5%)

**Component:**
- Primary: `RequestListColumnWaterfall`

**Error location:**
```
requestData@resource://devtools/client/netmonitor/src/connector/index.js:531:5
```

**Affected:**
- Channels: release (6)
- Platforms: Windows (4), Linux (2)

### 9. undefined in JSTerm - 6 errors (1.5%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (6)
- Platforms: Windows (6)

### 10. TypeError in Editor - 5 errors (1.2%)

**Component:**
- Primary: `Editor`

**Error location:**
```
zr@resource://devtools/client/shared/sourceeditor/codemirror6/codemirror6.bundle.mjs:1:157386
```

**Affected:**
- Channels: release (5)
- Platforms: Windows (4), Linux (1)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 123 occurrences (29.9%)
2. **Invariant Violation in AnimationListContainer** - 106 occurrences (25.8%)
3. **TypeError in HTMLPreview** - 32 occurrences (7.8%)
4. **InternalError in EvaluationContextSelector** - 15 occurrences (3.6%)
5. **undefined in RequestListContentComponent** - 14 occurrences (3.4%)
6. **TypeError in MenuButton** - 13 occurrences (3.2%)
7. **InternalError in Connect(MonitorPanel)** - 10 occurrences (2.4%)
8. **TypeError in RequestListColumnWaterfall** - 6 occurrences (1.5%)
9. **undefined in JSTerm** - 6 occurrences (1.5%)
10. **TypeError in Editor** - 5 occurrences (1.2%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 29.9% of all errors (123 occurrences)
- 2. **release channel dominance**: 93.4% of errors are from release
- 3. **Platform-specific**: Invariant Violation in AnimationListContainer is predominantly on Windows (95/106 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 29.9% of all errors

**Priority 2: Invariant Violation in AnimationListContainer**
  - File location: `devtools/client/shared/vendor/react-dom.mjs:30:15`
  - Impact: 25.8% of all errors

**Priority 3: TypeError in HTMLPreview**
  - Impact: 7.8% of all errors

**Priority 4: InternalError in EvaluationContextSelector**
  - File location: `devtools/client/fronts/targets/target-mixin.js:353:31`
  - Impact: 3.6% of all errors

**Priority 5: undefined in RequestListContentComponent**
  - Impact: 3.4% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

411 errors recorded from 2026-10-04 16:01 to 2026-11-08 23:13. Top issues: TypeError in ConsoleSettings (123 errors), Invariant Violation in AnimationListContainer (106 errors), TypeError in HTMLPreview (32 errors). release channel represents 93.4% of errors. Windows accounts for 78.1% of errors.
