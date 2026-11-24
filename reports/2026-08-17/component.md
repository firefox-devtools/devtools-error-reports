# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-07-12 02:38 to 2026-08-16 22:51
**Total Errors**: 370

## Overview

The analysis reveals 370 component (React) errors, with the most common error being 'TypeError' (68.6%). **96.2% occur on release**. Windows users account for 79.2% of all errors.

## Platform Distribution

- **Windows**: 293 errors (79.2%)
- **Linux**: 47 errors (12.7%)
- **Darwin**: 30 errors (8.1%)

## Channel Distribution

- **release**: 356 errors (96.2%)
- **aurora**: 13 errors (3.5%)
- **beta**: 1 errors (0.3%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 174 errors (47.0%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:620:5
```

**Affected:**
- Channels: release (173), beta (1)
- Platforms: Windows (151), Linux (21), Darwin (2)

### 2. TypeError in HTMLPreview - 17 errors (4.6%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (17)
- Platforms: Darwin (9), Windows (8)

### 3. undefined in RequestListContentComponent - 16 errors (4.3%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (16)
- Platforms: Windows (12), Linux (4)

### 4. InternalError in ResponsePanel - 13 errors (3.5%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (13)
- Platforms: Windows (7), Linux (4), Darwin (2)

### 5. TypeError in ConsoleSettings - 10 errors (2.7%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:616:5
```

**Affected:**
- Channels: release (10)
- Platforms: Windows (7), Linux (3)

### 6. TypeError in MenuButton - 9 errors (2.4%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (9)
- Platforms: Windows (8), Darwin (1)

### 7. undefined in ToolboxTab - 8 errors (2.2%)

**Component:**
- Primary: `ToolboxTab`

**Affected:**
- Channels: release (8)
- Platforms: Windows (8)

### 8. undefined in JSTerm - 7 errors (1.9%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (7)
- Platforms: Windows (7)

### 9. TypeError in ToolboxToolbar - 5 errors (1.4%)

**Component:**
- Primary: `ToolboxToolbar`

**Error location:**
```
render@resource://devtools/client/framework/components/ToolboxToolbar.js:548:32
```

**Affected:**
- Channels: release (4), aurora (1)
- Platforms: Windows (2), Darwin (2), Linux (1)

### 10. NS_ERROR_MALFORMED_URI in HTMLPreview - 5 errors (1.4%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
#updatePreview@resource://devtools/client/netmonitor/src/components/previews/HtmlPreview.js:61:29
```

**Affected:**
- Channels: release (3), aurora (2)
- Platforms: Windows (3), Darwin (2)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 174 occurrences (47.0%)
2. **TypeError in HTMLPreview** - 17 occurrences (4.6%)
3. **undefined in RequestListContentComponent** - 16 occurrences (4.3%)
4. **InternalError in ResponsePanel** - 13 occurrences (3.5%)
5. **TypeError in ConsoleSettings** - 10 occurrences (2.7%)
6. **TypeError in MenuButton** - 9 occurrences (2.4%)
7. **undefined in ToolboxTab** - 8 occurrences (2.2%)
8. **undefined in JSTerm** - 7 occurrences (1.9%)
9. **TypeError in ToolboxToolbar** - 5 occurrences (1.4%)
10. **NS_ERROR_MALFORMED_URI in HTMLPreview** - 5 occurrences (1.4%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 47.0% of all errors (174 occurrences)
- 2. **release channel dominance**: 96.2% of errors are from release
- 3. **Platform-specific**: TypeError in ConsoleSettings is predominantly on Windows (151/174 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:620:5`
  - Impact: 47.0% of all errors

**Priority 2: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 4.6% of all errors

**Priority 3: undefined in RequestListContentComponent**
  - Impact: 4.3% of all errors

**Priority 4: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:719:51`
  - Impact: 3.5% of all errors

**Priority 5: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:616:5`
  - Impact: 2.7% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

370 errors recorded from 2026-07-12 02:38 to 2026-08-16 22:51. Top issues: TypeError in ConsoleSettings (174 errors), TypeError in HTMLPreview (17 errors), undefined in RequestListContentComponent (16 errors). release channel represents 96.2% of errors. Windows accounts for 79.2% of errors.
