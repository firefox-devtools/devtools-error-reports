# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-09-07 04:37 to 2026-10-19 04:41
**Total Errors**: 2527

## Overview

The analysis reveals 2527 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (46.7%). **95.9% occur on release**. Windows users account for 77.3% of all errors.

## Platform Distribution

- **Windows**: 1953 errors (77.3%)
- **Linux**: 315 errors (12.5%)
- **Darwin**: 259 errors (10.2%)

## Channel Distribution

- **release**: 2423 errors (95.9%)
- **aurora**: 67 errors (2.7%)
- **beta**: 18 errors (0.7%)
- **nightly**: 15 errors (0.6%)
- **default**: 4 errors (0.2%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 1180 errors (46.7%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (1152), aurora (25), nightly (2), beta (1)
- Platforms: Windows (974), Linux (117), Darwin (89)
- Targets: server0.conn0.watcher3 (1048), server0.conn1.watcher3 (33), server0.conn2.watcher3 (24)

### 2. TypeError @ node.js: Error: (documentElement) - 247 errors (9.8%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (231), aurora (10), beta (3), nightly (3)
- Platforms: Windows (179), Linux (42), Darwin (26)
- Targets: server0.conn0.watcher2.process7//domwalker22 (11), server0.conn0.watcher2.process8//domwalker21 (6), server0.conn0.watcher2.process10//domwalker22 (5)

### 3. TypeError @ console-messages.js: Error: (watchResources) - 163 errors (6.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (161), aurora (2)
- Platforms: Windows (138), Linux (15), Darwin (10)
- Targets: server0.conn0.watcher3 (156), server0.conn1.watcher3 (4), server0.conn2.watcher3 (2)

### 4. out of memory @ unknown: Error: (watchTargets) - 162 errors (6.4%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (151), aurora (11)
- Platforms: Windows (92), Darwin (51), Linux (19)
- Targets: server0.conn0.watcher3 (95), server0.conn1.watcher3 (13), server0.conn2.watcher3 (12)

### 5. InvalidStateError @ unknown: Error: (watchTargets) - 95 errors (3.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (84), aurora (11)
- Platforms: Windows (69), Darwin (15), Linux (11)
- Targets: server0.conn0.watcher3 (94), server0.conn7.watcher3 (1)

### 6. TypeError @ WeakMapMap.js: TypeError: (undefined) - 83 errors (3.3%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (80), default (3)
- Platforms: Windows (57), Linux (17), Darwin (9)
- Targets: undefined (83)

### 7. TypeError @ document-events.js: Error: (watchResources) - 82 errors (3.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (81), nightly (1)
- Platforms: Windows (68), Linux (8), Darwin (6)
- Targets: server0.conn0.watcher3 (75), server0.conn1.watcher3 (5), server0.conn2.watcher3 (1)

### 8. Error @ Front.js: Error: (undefined) - 73 errors (2.9%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:119:23
```

**Affected:**
- Channels: release (73)
- Platforms: Windows (44), Linux (27), Darwin (2)
- Targets: undefined (73)

### 9. NS_ERROR_NOT_INITIALIZED @ toolbox.js: NS_ERROR_NOT_INITIALIZED: (undefined) - 61 errors (2.4%)

**Error location:**
```
showLocalModeNotice@resource://devtools/client/framework/LocalModeMappings.sys.mjs:415:17
```

**Affected:**
- Channels: release (61)
- Platforms: Windows (61)
- Targets: undefined (61)

### 10. out of memory @ unknown: Error: (watchTargets) - 45 errors (1.8%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:420:31
```

**Affected:**
- Channels: release (43), nightly (1), aurora (1)
- Platforms: Windows (21), Darwin (17), Linux (7)
- Targets: server0.conn0.watcher3 (21), server0.conn1.watcher3 (6), server0.conn4.watcher3 (2)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 1180 occurrences (46.7%)
2. **TypeError @ node.js: get isScrollable** - 247 occurrences (9.8%)
3. **TypeError @ console-messages.js: sendQuery/<** - 163 occurrences (6.5%)
4. **out of memory @ unknown: sendQuery/<** - 162 occurrences (6.4%)
5. **InvalidStateError @ unknown: sendQuery/<** - 95 occurrences (3.8%)
6. **TypeError @ WeakMapMap.js: set** - 83 occurrences (3.3%)
7. **TypeError @ document-events.js: sendQuery/<** - 82 occurrences (3.2%)
8. **Error @ Front.js: baseFrontClassDestroy** - 73 occurrences (2.9%)
9. **NS_ERROR_NOT_INITIALIZED @ toolbox.js: showLocalModeNotice** - 61 occurrences (2.4%)
10. **out of memory @ unknown: onPacket/<** - 45 occurrences (1.8%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 46.7% of all errors (1180 occurrences)
- 2. **release channel dominance**: 95.9% of errors are from release
- 3. **Platform-specific**: SecurityError @ document-events.js: sendQuery/< is predominantly on Windows (974/1180 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 46.7% of all errors

**Priority 2: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 9.8% of all errors

**Priority 3: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.5% of all errors

**Priority 4: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.4% of all errors

**Priority 5: InvalidStateError @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 3.8% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

2527 errors recorded from 2026-09-07 04:37 to 2026-10-19 04:41. Top issues: SecurityError @ document-events.js: sendQuery/< (1180 errors), TypeError @ node.js: get isScrollable (247 errors), TypeError @ console-messages.js: sendQuery/< (163 errors). release channel represents 95.9% of errors. Windows accounts for 77.3% of errors.
