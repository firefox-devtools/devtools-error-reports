# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-09-06 12:39 to 2026-10-05 00:19
**Total Errors**: 3664

## Overview

The analysis reveals 3664 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (26.6%). **98.1% occur on release**. Windows users account for 81.0% of all errors.

## Platform Distribution

- **Windows**: 2969 errors (81.0%)
- **Linux**: 390 errors (10.6%)
- **Darwin**: 305 errors (8.3%)

## Channel Distribution

- **release**: 3594 errors (98.1%)
- **aurora**: 61 errors (1.7%)
- **default**: 6 errors (0.2%)
- **nightly**: 1 errors (0.0%)
- **beta**: 1 errors (0.0%)
- ****: 1 errors (0.0%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 972 errors (26.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (942), aurora (29), nightly (1)
- Platforms: Windows (763), Linux (106), Darwin (103)
- Targets: server0.conn0.watcher3 (785), server0.conn1.watcher3 (53), server0.conn2.watcher3 (39)

### 2. Error @ Front.js: Error: (undefined) - 631 errors (17.2%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:119:23
```

**Affected:**
- Channels: release (630), aurora (1)
- Platforms: Windows (524), Linux (74), Darwin (33)
- Targets: undefined (631)

### 3. TypeError @ WeakMapMap.js: TypeError: (undefined) - 542 errors (14.8%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (536), aurora (4), default (1),  (1)
- Platforms: Windows (466), Darwin (43), Linux (33)
- Targets: undefined (542)

### 4. TypeError @ node.js: Error: (documentElement) - 320 errors (8.7%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (315), aurora (4), beta (1)
- Platforms: Windows (270), Linux (34), Darwin (16)
- Targets: server0.conn0.watcher2.process8//domwalker21 (82), server0.conn0.watcher2.process3//domwalker21 (9), server0.conn0.watcher2.process7//domwalker22 (9)

### 5. TypeError @ inspector.js: TypeError: (undefined) - 250 errors (6.8%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (250)
- Platforms: Windows (174), Linux (54), Darwin (22)
- Targets: undefined (250)

### 6. TypeError @ console-messages.js: Error: (watchResources) - 224 errors (6.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (223), aurora (1)
- Platforms: Windows (195), Linux (17), Darwin (12)
- Targets: server0.conn0.watcher3 (206), server0.conn1.watcher3 (7), server0.conn3.watcher3 (3)

### 7. out of memory @ unknown: Error: (watchTargets) - 173 errors (4.7%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (161), aurora (9), default (3)
- Platforms: Windows (120), Darwin (31), Linux (22)
- Targets: server0.conn0.watcher3 (123), server0.conn3.watcher3 (9), server0.conn1.watcher3 (8)

### 8. InvalidStateError @ unknown: Error: (watchTargets) - 74 errors (2.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (72), aurora (1), default (1)
- Platforms: Windows (60), Darwin (9), Linux (5)
- Targets: server0.conn0.watcher3 (73), server0.conn1.watcher3 (1)

### 9. TypeError @ document-events.js: Error: (watchResources) - 65 errors (1.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (63), aurora (2)
- Platforms: Windows (56), Linux (6), Darwin (3)
- Targets: server0.conn0.watcher3 (59), server0.conn1.watcher3 (2), server0.conn2.watcher3 (1)

### 10. TypeError @ window-global.js: Error: (watchTargets) - 55 errors (1.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (55)
- Platforms: Windows (55)
- Targets: server0.conn0.watcher3 (55)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 972 occurrences (26.5%)
2. **Error @ Front.js: baseFrontClassDestroy** - 631 occurrences (17.2%)
3. **TypeError @ WeakMapMap.js: set** - 542 occurrences (14.8%)
4. **TypeError @ node.js: get isScrollable** - 320 occurrences (8.7%)
5. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 250 occurrences (6.8%)
6. **TypeError @ console-messages.js: sendQuery/<** - 224 occurrences (6.1%)
7. **out of memory @ unknown: sendQuery/<** - 173 occurrences (4.7%)
8. **InvalidStateError @ unknown: sendQuery/<** - 74 occurrences (2.0%)
9. **TypeError @ document-events.js: sendQuery/<** - 65 occurrences (1.8%)
10. **TypeError @ window-global.js: sendQuery/<** - 55 occurrences (1.5%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 26.5% of all errors (972 occurrences)
- 2. **release channel dominance**: 98.1% of errors are from release
- 3. **Platform-specific**: Error @ Front.js: baseFrontClassDestroy is predominantly on Windows (524/631 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 26.5% of all errors

**Priority 2: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:119:23`
  - Impact: 17.2% of all errors

**Priority 3: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 14.8% of all errors

**Priority 4: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 8.7% of all errors

**Priority 5: TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<**
  - File location: `devtools/client/inspector/inspector.js:729:13`
  - Impact: 6.8% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

3664 errors recorded from 2026-09-06 12:39 to 2026-10-05 00:19. Top issues: SecurityError @ document-events.js: sendQuery/< (972 errors), Error @ Front.js: baseFrontClassDestroy (631 errors), TypeError @ WeakMapMap.js: set (542 errors). release channel represents 98.1% of errors. Windows accounts for 81.0% of errors.
