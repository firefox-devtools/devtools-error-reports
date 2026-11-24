# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-09-10 18:38 to 2026-11-16 23:24
**Total Errors**: 1858

## Overview

The analysis reveals 1858 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (44.6%). **97.3% occur on release**. Windows users account for 74.9% of all errors.

## Platform Distribution

- **Windows**: 1391 errors (74.9%)
- **Linux**: 281 errors (15.1%)
- **Darwin**: 186 errors (10.0%)

## Channel Distribution

- **release**: 1808 errors (97.3%)
- **aurora**: 37 errors (2.0%)
- **default**: 8 errors (0.4%)
- **nightly**: 3 errors (0.2%)
- **unknown**: 1 errors (0.1%)
- **beta**: 1 errors (0.1%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 827 errors (44.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (799), aurora (22), nightly (2), default (2), unknown (1), beta (1)
- Platforms: Windows (633), Linux (112), Darwin (82)
- Targets: server0.conn0.watcher3 (687), server0.conn1.watcher3 (32), server0.conn2.watcher3 (26)

### 2. TypeError @ node.js: Error: (documentElement) - 146 errors (7.9%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (142), aurora (3), default (1)
- Platforms: Windows (88), Linux (38), Darwin (20)
- Targets: server0.conn0.watcher2.process7//domwalker22 (7), server0.conn0.watcher2.process92//domwalker21 (7), server0.conn0.watcher2.process8//domwalker22 (6)

### 3. out of memory @ unknown: Error: (watchTargets) - 143 errors (7.7%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (140), aurora (3)
- Platforms: Windows (82), Linux (33), Darwin (28)
- Targets: server0.conn0.watcher3 (112), server0.conn2.watcher3 (6), server0.conn1.watcher3 (5)

### 4. TypeError @ console-messages.js: Error: (watchResources) - 113 errors (6.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (112), nightly (1)
- Platforms: Windows (97), Linux (11), Darwin (5)
- Targets: server0.conn0.watcher3 (104), server0.conn4.watcher3 (2), server0.conn2.watcher3 (2)

### 5. ReferenceError @ devtools-server.js: Error: (watchTargets) - 99 errors (5.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (99)
- Platforms: Windows (99)
- Targets: server0.conn0.watcher3 (99)

### 6. TypeError @ WeakMapMap.js: TypeError: (undefined) - 59 errors (3.2%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (58), aurora (1)
- Platforms: Windows (53), Linux (5), Darwin (1)
- Targets: undefined (59)

### 7. InvalidStateError @ unknown: Error: (watchTargets) - 56 errors (3.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (54), aurora (2)
- Platforms: Windows (40), Darwin (10), Linux (6)
- Targets: server0.conn0.watcher3 (56)

### 8. TypeError @ document-events.js: Error: (watchResources) - 47 errors (2.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (47)
- Platforms: Windows (41), Darwin (3), Linux (3)
- Targets: server0.conn0.watcher3 (42), server0.conn2.watcher3 (2), server0.conn1.watcher3 (2)

### 9. out of memory @ unknown: Error: (watchTargets) - 37 errors (2.0%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:420:31
```

**Affected:**
- Channels: release (37)
- Platforms: Windows (17), Darwin (15), Linux (5)
- Targets: server0.conn0.watcher3 (25), server0.conn2.watcher3 (2), server0.conn1.watcher3 (1)

### 10. Error @ unknown: Error: (watchTargets) - 35 errors (1.9%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (34), default (1)
- Platforms: Linux (28), Windows (7)
- Targets: server0.conn0.watcher3 (30), server0.conn5.watcher3 (1), server0.conn682.watcher3 (1)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 827 occurrences (44.5%)
2. **TypeError @ node.js: get isScrollable** - 146 occurrences (7.9%)
3. **out of memory @ unknown: sendQuery/<** - 143 occurrences (7.7%)
4. **TypeError @ console-messages.js: sendQuery/<** - 113 occurrences (6.1%)
5. **ReferenceError @ devtools-server.js: sendQuery/<** - 99 occurrences (5.3%)
6. **TypeError @ WeakMapMap.js: set** - 59 occurrences (3.2%)
7. **InvalidStateError @ unknown: sendQuery/<** - 56 occurrences (3.0%)
8. **TypeError @ document-events.js: sendQuery/<** - 47 occurrences (2.5%)
9. **out of memory @ unknown: onPacket/<** - 37 occurrences (2.0%)
10. **Error @ unknown: sendQuery/<** - 35 occurrences (1.9%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 44.5% of all errors (827 occurrences)
- 2. **release channel dominance**: 97.3% of errors are from release
- 3. **Platform-specific**: TypeError @ console-messages.js: sendQuery/< is predominantly on Windows (97/113 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 44.5% of all errors

**Priority 2: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 7.9% of all errors

**Priority 3: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 7.7% of all errors

**Priority 4: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.1% of all errors

**Priority 5: ReferenceError @ devtools-server.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 5.3% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

1858 errors recorded from 2026-09-10 18:38 to 2026-11-16 23:24. Top issues: SecurityError @ document-events.js: sendQuery/< (827 errors), TypeError @ node.js: get isScrollable (146 errors), out of memory @ unknown: sendQuery/< (143 errors). release channel represents 97.3% of errors. Windows accounts for 74.9% of errors.
