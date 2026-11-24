# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-07-14 13:15 to 2026-09-06 23:53
**Total Errors**: 4358

## Overview

The analysis reveals 4358 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (21.7%). **96.1% occur on release**. Windows users account for 79.8% of all errors.

## Platform Distribution

- **Windows**: 3477 errors (79.8%)
- **Linux**: 487 errors (11.2%)
- **Darwin**: 394 errors (9.0%)

## Channel Distribution

- **release**: 4189 errors (96.1%)
- **aurora**: 122 errors (2.8%)
- **default**: 14 errors (0.3%)
- **beta**: 14 errors (0.3%)
- **esr**: 9 errors (0.2%)
- **nightly**: 7 errors (0.2%)
- ****: 2 errors (0.0%)
- **unknown**: 1 errors (0.0%)

## Error Breakdown by Category

### 1. Error @ Front.js: Error: (undefined) - 868 errors (19.9%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:119:23
```

**Affected:**
- Channels: release (839), aurora (20), beta (5), default (3),  (1)
- Platforms: Windows (762), Linux (61), Darwin (45)
- Targets: undefined (868)

### 2. TypeError @ WeakMapMap.js: TypeError: (undefined) - 820 errors (18.8%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (791), aurora (24), nightly (3), default (1),  (1)
- Platforms: Windows (706), Linux (71), Darwin (43)
- Targets: undefined (820)

### 3. SecurityError @ document-events.js: Error: (watchResources) - 562 errors (12.9%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (561), default (1)
- Platforms: Windows (423), Linux (76), Darwin (63)
- Targets: server0.conn0.watcher3 (461), server0.conn1.watcher3 (32), server0.conn2.watcher3 (16)

### 4. TypeError @ inspector.js: TypeError: (undefined) - 332 errors (7.6%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (309), aurora (18), beta (4), default (1)
- Platforms: Windows (242), Darwin (47), Linux (43)
- Targets: undefined (332)

### 5. SecurityError @ document-events.js: Error: (watchResources) - 319 errors (7.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (298), aurora (20), beta (1)
- Platforms: Windows (273), Darwin (26), Linux (20)
- Targets: server0.conn0.watcher3 (270), server0.conn1.watcher3 (18), server0.conn2.watcher3 (10)

### 6. TypeError @ node.js: Error: (documentElement) - 230 errors (5.3%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (224), aurora (4), beta (2)
- Platforms: Windows (194), Linux (25), Darwin (11)
- Targets: server0.conn0.watcher2.process9//domwalker21 (31), server0.conn0.watcher2.process10//domwalker21 (10), server0.conn0.watcher2.process3//domwalker21 (6)

### 7. out of memory @ unknown: Error: (watchTargets) - 137 errors (3.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (134), nightly (2), aurora (1)
- Platforms: Windows (87), Darwin (31), Linux (19)
- Targets: server0.conn0.watcher3 (101), server0.conn1.watcher3 (9), server0.conn2.watcher3 (5)

### 8. TypeError @ console-messages.js: Error: (watchResources) - 136 errors (3.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (136)
- Platforms: Windows (115), Darwin (16), Linux (5)
- Targets: server0.conn0.watcher3 (127), server0.conn1.watcher3 (4), server0.conn4.watcher3 (2)

### 9. TypeError @ event-collector.js: Error: (querySelector) - 110 errors (2.5%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:278:21
```

**Affected:**
- Channels: release (99), aurora (7), default (3), esr (1)
- Platforms: Windows (58), Linux (36), Darwin (16)
- Targets: server0.conn0.watcher2.process3//domwalker21 (8), server0.conn0.watcher2.process7//domwalker41 (4), server0.conn0.watcher2.process3//domwalker24 (3)

### 10. InvalidStateError @ unknown: Error: (watchTargets) - 68 errors (1.6%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (68)
- Platforms: Windows (50), Darwin (13), Linux (5)
- Targets: server0.conn0.watcher3 (63), server0.conn13.watcher3 (1), server0.conn10.watcher3 (1)

## Top Error Types Summary

1. **Error @ Front.js: baseFrontClassDestroy** - 868 occurrences (19.9%)
2. **TypeError @ WeakMapMap.js: set** - 820 occurrences (18.8%)
3. **SecurityError @ document-events.js: sendQuery/<** - 562 occurrences (12.9%)
4. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 332 occurrences (7.6%)
5. **SecurityError @ document-events.js: sendQuery/<** - 319 occurrences (7.3%)
6. **TypeError @ node.js: get isScrollable** - 230 occurrences (5.3%)
7. **out of memory @ unknown: sendQuery/<** - 137 occurrences (3.1%)
8. **TypeError @ console-messages.js: sendQuery/<** - 136 occurrences (3.1%)
9. **TypeError @ event-collector.js: getDOMListeners** - 110 occurrences (2.5%)
10. **InvalidStateError @ unknown: sendQuery/<** - 68 occurrences (1.6%)

## Actionable Insights

- 1. **Error @ Front.js: baseFrontClassDestroy** accounts for 19.9% of all errors (868 occurrences)
- 2. **release channel dominance**: 96.1% of errors are from release
- 3. **Platform-specific**: Error @ Front.js: baseFrontClassDestroy is predominantly on Windows (762/868 errors)

## Recommendations

**Priority 1: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:119:23`
  - Impact: 19.9% of all errors

**Priority 2: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 18.8% of all errors

**Priority 3: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18`
  - Impact: 12.9% of all errors

**Priority 4: TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<**
  - File location: `devtools/client/inspector/inspector.js:729:13`
  - Impact: 7.6% of all errors

**Priority 5: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 7.3% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

4358 errors recorded from 2026-07-14 13:15 to 2026-09-06 23:53. Top issues: Error @ Front.js: baseFrontClassDestroy (868 errors), TypeError @ WeakMapMap.js: set (820 errors), SecurityError @ document-events.js: sendQuery/< (562 errors). release channel represents 96.1% of errors. Windows accounts for 79.8% of errors.
