# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-07-06 14:47 to 2026-08-02 23:43
**Total Errors**: 386

## Overview

The analysis reveals 386 component (React) errors, with the most common error being 'TypeError' (67.1%). **95.3% occur on release**. Windows users account for 78.0% of all errors.

## Platform Distribution

- **Windows**: 301 errors (78.0%)
- **Linux**: 52 errors (13.5%)
- **Darwin**: 33 errors (8.5%)

## Channel Distribution

- **release**: 368 errors (95.3%)
- **aurora**: 13 errors (3.4%)
- **default**: 3 errors (0.8%)
- **beta**: 1 errors (0.3%)
- **nightly**: 1 errors (0.3%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 144 errors (37.3%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:620:5
```

**Affected:**
- Channels: release (143), beta (1)
- Platforms: Windows (125), Linux (17), Darwin (2)

### 2. TypeError in ConsoleSettings - 40 errors (10.4%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:616:5
```

**Affected:**
- Channels: release (39), default (1)
- Platforms: Windows (28), Linux (12)

### 3. TypeError in HTMLPreview - 25 errors (6.5%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (25)
- Platforms: Windows (13), Darwin (12)

### 4. undefined in RequestListContentComponent - 15 errors (3.9%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (15)
- Platforms: Windows (8), Darwin (4), Linux (3)

### 5. InternalError in ResponsePanel - 13 errors (3.4%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (12), aurora (1)
- Platforms: Linux (8), Windows (4), Darwin (1)

### 6. TypeError in MenuButton - 12 errors (3.1%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (12)
- Platforms: Windows (10), Linux (2)

### 7. undefined in ToolboxTab - 9 errors (2.3%)

**Component:**
- Primary: `ToolboxTab`

**Affected:**
- Channels: release (9)
- Platforms: Windows (9)

### 8. InternalError in RequestListColumnInitiator - 9 errors (2.3%)

**Component:**
- Primary: `RequestListColumnInitiator`

**Error location:**
```
getUrlBaseName@resource://devtools/client/netmonitor/src/utils/request-utils.js:252:37
```

**Affected:**
- Channels: release (9)
- Platforms: Windows (8), Linux (1)

### 9. InternalError in HTMLPreview - 8 errors (2.1%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
#updatePreview@resource://devtools/client/netmonitor/src/components/previews/HtmlPreview.js:62:41
```

**Affected:**
- Channels: release (7), aurora (1)
- Platforms: Windows (5), Linux (2), Darwin (1)

### 10. undefined in Connect(MonitorPanel) - 8 errors (2.1%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: aurora (5), release (3)
- Platforms: Windows (8)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 144 occurrences (37.3%)
2. **TypeError in ConsoleSettings** - 40 occurrences (10.4%)
3. **TypeError in HTMLPreview** - 25 occurrences (6.5%)
4. **undefined in RequestListContentComponent** - 15 occurrences (3.9%)
5. **InternalError in ResponsePanel** - 13 occurrences (3.4%)
6. **TypeError in MenuButton** - 12 occurrences (3.1%)
7. **undefined in ToolboxTab** - 9 occurrences (2.3%)
8. **InternalError in RequestListColumnInitiator** - 9 occurrences (2.3%)
9. **InternalError in HTMLPreview** - 8 occurrences (2.1%)
10. **undefined in Connect(MonitorPanel)** - 8 occurrences (2.1%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 37.3% of all errors (144 occurrences)
- 2. **release channel dominance**: 95.3% of errors are from release
- 3. **Platform-specific**: TypeError in ConsoleSettings is predominantly on Windows (125/144 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:620:5`
  - Impact: 37.3% of all errors

**Priority 2: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:616:5`
  - Impact: 10.4% of all errors

**Priority 3: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 6.5% of all errors

**Priority 4: undefined in RequestListContentComponent**
  - Impact: 3.9% of all errors

**Priority 5: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:719:51`
  - Impact: 3.4% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

386 errors recorded from 2026-07-06 14:47 to 2026-08-02 23:43. Top issues: TypeError in ConsoleSettings (144 errors), TypeError in ConsoleSettings (40 errors), TypeError in HTMLPreview (25 errors). release channel represents 95.3% of errors. Windows accounts for 78.0% of errors.
