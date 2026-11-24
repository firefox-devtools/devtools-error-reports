# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-06-25 11:06 to 2026-08-09 21:46
**Total Errors**: 394

## Overview

The analysis reveals 394 component (React) errors, with the most common error being 'TypeError' (67.0%). **95.7% occur on release**. Windows users account for 70.6% of all errors.

## Platform Distribution

- **Windows**: 278 errors (70.6%)
- **Linux**: 82 errors (20.8%)
- **Darwin**: 34 errors (8.6%)

## Channel Distribution

- **release**: 377 errors (95.7%)
- **aurora**: 13 errors (3.3%)
- **beta**: 3 errors (0.8%)
- **default**: 1 errors (0.3%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 176 errors (44.7%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:620:5
```

**Affected:**
- Channels: release (176)
- Platforms: Windows (131), Linux (40), Darwin (5)

### 2. InternalError in ResponsePanel - 27 errors (6.9%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (19), aurora (8)
- Platforms: Windows (18), Linux (7), Darwin (2)

### 3. TypeError in HTMLPreview - 20 errors (5.1%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (20)
- Platforms: Darwin (10), Windows (10)

### 4. TypeError in ConsoleSettings - 19 errors (4.8%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:616:5
```

**Affected:**
- Channels: release (19)
- Platforms: Linux (11), Windows (7), Darwin (1)

### 5. undefined in RequestListContentComponent - 15 errors (3.8%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (15)
- Platforms: Windows (7), Linux (6), Darwin (2)

### 6. undefined in JSTerm - 12 errors (3.0%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (12)
- Platforms: Windows (12)

### 7. TypeError in MenuButton - 10 errors (2.5%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (10)
- Platforms: Windows (9), Linux (1)

### 8. undefined in Connect(MonitorPanel) - 10 errors (2.5%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (10)
- Platforms: Windows (10)

### 9. TypeError in ToolboxToolbar - 8 errors (2.0%)

**Component:**
- Primary: `ToolboxToolbar`

**Error location:**
```
render@resource://devtools/client/framework/components/ToolboxToolbar.js:548:32
```

**Affected:**
- Channels: release (8)
- Platforms: Windows (7), Darwin (1)

### 10. undefined in UrlPreview - 8 errors (2.0%)

**Component:**
- Primary: `UrlPreview`

**Affected:**
- Channels: release (8)
- Platforms: Windows (8)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 176 occurrences (44.7%)
2. **InternalError in ResponsePanel** - 27 occurrences (6.9%)
3. **TypeError in HTMLPreview** - 20 occurrences (5.1%)
4. **TypeError in ConsoleSettings** - 19 occurrences (4.8%)
5. **undefined in RequestListContentComponent** - 15 occurrences (3.8%)
6. **undefined in JSTerm** - 12 occurrences (3.0%)
7. **TypeError in MenuButton** - 10 occurrences (2.5%)
8. **undefined in Connect(MonitorPanel)** - 10 occurrences (2.5%)
9. **TypeError in ToolboxToolbar** - 8 occurrences (2.0%)
10. **undefined in UrlPreview** - 8 occurrences (2.0%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 44.7% of all errors (176 occurrences)
- 2. **release channel dominance**: 95.7% of errors are from release

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:620:5`
  - Impact: 44.7% of all errors

**Priority 2: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:719:51`
  - Impact: 6.9% of all errors

**Priority 3: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 5.1% of all errors

**Priority 4: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:616:5`
  - Impact: 4.8% of all errors

**Priority 5: undefined in RequestListContentComponent**
  - Impact: 3.8% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

394 errors recorded from 2026-06-25 11:06 to 2026-08-09 21:46. Top issues: TypeError in ConsoleSettings (176 errors), InternalError in ResponsePanel (27 errors), TypeError in HTMLPreview (20 errors). release channel represents 95.7% of errors. Windows accounts for 70.6% of errors.
