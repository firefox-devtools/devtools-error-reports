# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-06-30 19:15 to 2026-07-19 22:11
**Total Errors**: 335

## Overview

The analysis reveals 335 component (React) errors, with the most common error being 'TypeError' (63.9%). **95.2% occur on release**. Windows users account for 71.9% of all errors.

## Platform Distribution

- **Windows**: 241 errors (71.9%)
- **Linux**: 52 errors (15.5%)
- **Darwin**: 42 errors (12.5%)

## Channel Distribution

- **release**: 319 errors (95.2%)
- **aurora**: 15 errors (4.5%)
- **default**: 1 errors (0.3%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 109 errors (32.5%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:616:5
```

**Affected:**
- Channels: release (109)
- Platforms: Windows (78), Linux (28), Darwin (3)

### 2. TypeError in HTMLPreview - 35 errors (10.4%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (33), aurora (2)
- Platforms: Windows (18), Darwin (17)

### 3. InternalError in ResponsePanel - 18 errors (5.4%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (16), aurora (2)
- Platforms: Windows (11), Darwin (4), Linux (3)

### 4. TypeError in MenuButton - 16 errors (4.8%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (16)
- Platforms: Windows (11), Darwin (4), Linux (1)

### 5. TypeError in ResponsePanel - 12 errors (3.6%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
renderJsonHtmlAndSource@resource://devtools/client/netmonitor/src/components/request-details/ResponsePanel.js:346:9
```

**Affected:**
- Channels: release (12)
- Platforms: Windows (9), Linux (2), Darwin (1)

### 6. undefined in JSTerm - 11 errors (3.3%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (9), aurora (2)
- Platforms: Windows (11)

### 7. undefined in Connect(MonitorPanel) - 11 errors (3.3%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (11)
- Platforms: Windows (11)

### 8. TypeError in WelcomeBox - 7 errors (2.1%)

**Component:**
- Primary: `WelcomeBox`

**Error location:**
```
stringifyFromElectronKey@resource://devtools/client/shared/key-shortcuts.js:228:5
```

**Affected:**
- Channels: release (7)
- Platforms: Windows (6), Linux (1)

### 9. undefined in RequestListContentComponent - 7 errors (2.1%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (7)
- Platforms: Windows (5), Darwin (1), Linux (1)

### 10. InternalError in HTMLPreview - 6 errors (1.8%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
#updatePreview@resource://devtools/client/netmonitor/src/components/previews/HtmlPreview.js:62:41
```

**Affected:**
- Channels: release (6)
- Platforms: Linux (3), Windows (2), Darwin (1)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 109 occurrences (32.5%)
2. **TypeError in HTMLPreview** - 35 occurrences (10.4%)
3. **InternalError in ResponsePanel** - 18 occurrences (5.4%)
4. **TypeError in MenuButton** - 16 occurrences (4.8%)
5. **TypeError in ResponsePanel** - 12 occurrences (3.6%)
6. **undefined in JSTerm** - 11 occurrences (3.3%)
7. **undefined in Connect(MonitorPanel)** - 11 occurrences (3.3%)
8. **TypeError in WelcomeBox** - 7 occurrences (2.1%)
9. **undefined in RequestListContentComponent** - 7 occurrences (2.1%)
10. **InternalError in HTMLPreview** - 6 occurrences (1.8%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 32.5% of all errors (109 occurrences)
- 2. **release channel dominance**: 95.2% of errors are from release

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:616:5`
  - Impact: 32.5% of all errors

**Priority 2: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 10.4% of all errors

**Priority 3: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:719:51`
  - Impact: 5.4% of all errors

**Priority 4: TypeError in MenuButton**
  - File location: `devtools/client/shared/components/menu/MenuButton.js:135:17`
  - Impact: 4.8% of all errors

**Priority 5: TypeError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/components/request-details/ResponsePanel.js:346:9`
  - Impact: 3.6% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

335 errors recorded from 2026-06-30 19:15 to 2026-07-19 22:11. Top issues: TypeError in ConsoleSettings (109 errors), TypeError in HTMLPreview (35 errors), InternalError in ResponsePanel (18 errors). release channel represents 95.2% of errors. Windows accounts for 71.9% of errors.
