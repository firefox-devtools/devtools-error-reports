# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-08-03 19:09 to 2026-11-22 23:01
**Total Errors**: 1700

## Overview

The analysis reveals 1700 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (44.5%). **96.7% occur on release**. Windows users account for 75.1% of all errors.

## Platform Distribution

- **Windows**: 1277 errors (75.1%)
- **Linux**: 275 errors (16.2%)
- **Darwin**: 148 errors (8.7%)

## Channel Distribution

- **release**: 1644 errors (96.7%)
- **aurora**: 37 errors (2.2%)
- **default**: 8 errors (0.5%)
- **nightly**: 4 errors (0.2%)
- **unknown**: 3 errors (0.2%)
- **beta**: 2 errors (0.1%)
- ****: 2 errors (0.1%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 754 errors (44.4%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (728), aurora (21), default (2), beta (1), nightly (1), unknown (1)
- Platforms: Windows (567), Linux (117), Darwin (70)
- Targets: server0.conn0.watcher3 (629), server0.conn1.watcher3 (37), server0.conn2.watcher3 (32)

### 2. TypeError @ console-messages.js: Error: (watchResources) - 128 errors (7.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (127), aurora (1)
- Platforms: Windows (114), Linux (10), Darwin (4)
- Targets: server0.conn0.watcher3 (118), server0.conn2.watcher3 (5), server0.conn144.watcher3 (1)

### 3. ReferenceError @ devtools-server.js: Error: (watchTargets) - 114 errors (6.7%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (114)
- Platforms: Windows (104), Linux (10)
- Targets: server0.conn0.watcher3 (104), server0.conn12.watcher3 (1), server0.conn11.watcher3 (1)

### 4. out of memory @ unknown: Error: (watchTargets) - 92 errors (5.4%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (87), aurora (5)
- Platforms: Windows (60), Linux (19), Darwin (13)
- Targets: server0.conn0.watcher3 (56), server0.conn1.watcher3 (6), server0.conn2.watcher3 (5)

### 5. InvalidStateError @ unknown: Error: (watchTargets) - 66 errors (3.9%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (65), aurora (1)
- Platforms: Windows (42), Linux (14), Darwin (10)
- Targets: server0.conn0.watcher3 (63), server0.conn1.watcher3 (3)

### 6. TypeError @ node.js: Error: (documentElement) - 65 errors (3.8%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (59), aurora (3), default (2), nightly (1)
- Platforms: Linux (37), Windows (24), Darwin (4)
- Targets: server0.conn0.watcher2.process17//domwalker21 (3), server0.conn0.watcher2.process9//domwalker22 (3), server0.conn0.watcher2.process20//domwalker22 (2)

### 7. TypeError @ window-global.js: Error: (watchTargets) - 65 errors (3.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (64), aurora (1)
- Platforms: Windows (64), Linux (1)
- Targets: server0.conn0.watcher3 (65)

### 8. TypeError @ document-events.js: Error: (watchResources) - 52 errors (3.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (50), aurora (2)
- Platforms: Windows (43), Darwin (5), Linux (4)
- Targets: server0.conn0.watcher3 (50), server0.conn4.watcher3 (1), server0.conn2.watcher3 (1)

### 9. TypeError @ WeakMapMap.js: TypeError: (undefined) - 43 errors (2.5%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (42), aurora (1)
- Platforms: Windows (36), Linux (6), Darwin (1)
- Targets: undefined (43)

### 10. out of memory @ unknown: Error: (watchTargets) - 35 errors (2.1%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:420:31
```

**Affected:**
- Channels: release (35)
- Platforms: Darwin (22), Windows (8), Linux (5)
- Targets: server0.conn0.watcher3 (10), server0.conn2.watcher3 (4), server0.conn1.watcher3 (3)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 754 occurrences (44.4%)
2. **TypeError @ console-messages.js: sendQuery/<** - 128 occurrences (7.5%)
3. **ReferenceError @ devtools-server.js: sendQuery/<** - 114 occurrences (6.7%)
4. **out of memory @ unknown: sendQuery/<** - 92 occurrences (5.4%)
5. **InvalidStateError @ unknown: sendQuery/<** - 66 occurrences (3.9%)
6. **TypeError @ node.js: get isScrollable** - 65 occurrences (3.8%)
7. **TypeError @ window-global.js: sendQuery/<** - 65 occurrences (3.8%)
8. **TypeError @ document-events.js: sendQuery/<** - 52 occurrences (3.1%)
9. **TypeError @ WeakMapMap.js: set** - 43 occurrences (2.5%)
10. **out of memory @ unknown: onPacket/<** - 35 occurrences (2.1%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 44.4% of all errors (754 occurrences)
- 2. **release channel dominance**: 96.7% of errors are from release
- 3. **Platform-specific**: TypeError @ console-messages.js: sendQuery/< is predominantly on Windows (114/128 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 44.4% of all errors

**Priority 2: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 7.5% of all errors

**Priority 3: ReferenceError @ devtools-server.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.7% of all errors

**Priority 4: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 5.4% of all errors

**Priority 5: InvalidStateError @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 3.9% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

1700 errors recorded from 2026-08-03 19:09 to 2026-11-22 23:01. Top issues: SecurityError @ document-events.js: sendQuery/< (754 errors), TypeError @ console-messages.js: sendQuery/< (128 errors), ReferenceError @ devtools-server.js: sendQuery/< (114 errors). release channel represents 96.7% of errors. Windows accounts for 75.1% of errors.
