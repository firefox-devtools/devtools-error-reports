# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2015-07-10 09:04 to 2026-11-08 22:47
**Total Errors**: 2016

## Overview

The analysis reveals 2016 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (44.5%). **97.8% occur on release**. Windows users account for 78.3% of all errors.

## Platform Distribution

- **Windows**: 1578 errors (78.3%)
- **Linux**: 251 errors (12.5%)
- **Darwin**: 187 errors (9.3%)

## Channel Distribution

- **release**: 1971 errors (97.8%)
- **aurora**: 31 errors (1.5%)
- **nightly**: 6 errors (0.3%)
- **default**: 4 errors (0.2%)
- **beta**: 3 errors (0.1%)
- **unknown**: 1 errors (0.0%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 897 errors (44.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (869), aurora (22), beta (3), nightly (2), unknown (1)
- Platforms: Windows (697), Linux (114), Darwin (86)
- Targets: server0.conn0.watcher3 (746), server0.conn1.watcher3 (39), server0.conn2.watcher3 (24)

### 2. TypeError @ node.js: Error: (documentElement) - 285 errors (14.1%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (284), aurora (1)
- Platforms: Windows (237), Linux (35), Darwin (13)
- Targets: server0.conn0.watcher2.process8//domwalker22 (13), server0.conn0.watcher2.process165//domwalker21 (12), server0.conn0.watcher2.process7//domwalker21 (7)

### 3. out of memory @ unknown: Error: (watchTargets) - 127 errors (6.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (125), aurora (2)
- Platforms: Windows (86), Darwin (23), Linux (18)
- Targets: server0.conn0.watcher3 (88), server0.conn1.watcher3 (7), server0.conn4.watcher3 (6)

### 4. TypeError @ console-messages.js: Error: (watchResources) - 115 errors (5.7%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (114), aurora (1)
- Platforms: Windows (94), Linux (16), Darwin (5)
- Targets: server0.conn0.watcher3 (109), server0.conn5.watcher3 (2), server0.conn2.watcher3 (1)

### 5. ReferenceError @ devtools-server.js: Error: (watchTargets) - 68 errors (3.4%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (66), default (2)
- Platforms: Windows (66), Linux (2)
- Targets: server0.conn0.watcher3 (68)

### 6. TypeError @ document-events.js: Error: (watchResources) - 67 errors (3.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (67)
- Platforms: Windows (50), Linux (9), Darwin (8)
- Targets: server0.conn0.watcher3 (58), server0.conn1.watcher3 (5), server0.conn13.watcher3 (1)

### 7. InvalidStateError @ unknown: Error: (watchTargets) - 60 errors (3.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (60)
- Platforms: Windows (45), Darwin (11), Linux (4)
- Targets: server0.conn0.watcher3 (58), server0.conn3.watcher3 (1), server0.conn1.watcher3 (1)

### 8. TypeError @ WeakMapMap.js: TypeError: (undefined) - 52 errors (2.6%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (52)
- Platforms: Windows (43), Linux (8), Darwin (1)
- Targets: undefined (52)

### 9. out of memory @ unknown: Error: (watchTargets) - 28 errors (1.4%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:420:31
```

**Affected:**
- Channels: release (27), aurora (1)
- Platforms: Windows (18), Darwin (7), Linux (3)
- Targets: server0.conn0.watcher3 (16), server0.conn6.watcher3 (2), server0.conn4.watcher3 (2)

### 10. Error @ FrontClassWithSpec.js: Error: (undefined) - 28 errors (1.4%)

**Error location:**
```
generateRequestMethods/</frontProto[name]@resource://devtools/shared/protocol/Front/FrontClassWithSpec.js:47:15
```

**Affected:**
- Channels: release (26), aurora (2)
- Platforms: Windows (20), Linux (6), Darwin (2)
- Targets: undefined (28)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 897 occurrences (44.5%)
2. **TypeError @ node.js: get isScrollable** - 285 occurrences (14.1%)
3. **out of memory @ unknown: sendQuery/<** - 127 occurrences (6.3%)
4. **TypeError @ console-messages.js: sendQuery/<** - 115 occurrences (5.7%)
5. **ReferenceError @ devtools-server.js: sendQuery/<** - 68 occurrences (3.4%)
6. **TypeError @ document-events.js: sendQuery/<** - 67 occurrences (3.3%)
7. **InvalidStateError @ unknown: sendQuery/<** - 60 occurrences (3.0%)
8. **TypeError @ WeakMapMap.js: set** - 52 occurrences (2.6%)
9. **out of memory @ unknown: onPacket/<** - 28 occurrences (1.4%)
10. **Error @ FrontClassWithSpec.js: generateRequestMethods/</frontProto[name]** - 28 occurrences (1.4%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 44.5% of all errors (897 occurrences)
- 2. **release channel dominance**: 97.8% of errors are from release
- 3. **Platform-specific**: TypeError @ node.js: get isScrollable is predominantly on Windows (237/285 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 44.5% of all errors

**Priority 2: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 14.1% of all errors

**Priority 3: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.3% of all errors

**Priority 4: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 5.7% of all errors

**Priority 5: ReferenceError @ devtools-server.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 3.4% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

2016 errors recorded from 2015-07-10 09:04 to 2026-11-08 22:47. Top issues: SecurityError @ document-events.js: sendQuery/< (897 errors), TypeError @ node.js: get isScrollable (285 errors), out of memory @ unknown: sendQuery/< (127 errors). release channel represents 97.8% of errors. Windows accounts for 78.3% of errors.
