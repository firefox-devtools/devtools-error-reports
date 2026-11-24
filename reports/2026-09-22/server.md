# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-09-03 15:14 to 2026-09-21 23:54
**Total Errors**: 4650

## Overview

The analysis reveals 4650 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (19.2%). **97.6% occur on release**. Windows users account for 85.7% of all errors.

## Platform Distribution

- **Windows**: 3983 errors (85.7%)
- **Linux**: 340 errors (7.3%)
- **Darwin**: 327 errors (7.0%)

## Channel Distribution

- **release**: 4539 errors (97.6%)
- **aurora**: 84 errors (1.8%)
- **nightly**: 13 errors (0.3%)
- **beta**: 8 errors (0.2%)
- ****: 5 errors (0.1%)
- **unknown**: 1 errors (0.0%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 895 errors (19.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (858), aurora (28), nightly (7), beta (2)
- Platforms: Windows (724), Darwin (97), Linux (74)
- Targets: server0.conn0.watcher3 (735), server0.conn1.watcher3 (52), server0.conn2.watcher3 (27)

### 2. Error @ Front.js: Error: (undefined) - 891 errors (19.2%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:119:23
```

**Affected:**
- Channels: release (885), aurora (6)
- Platforms: Windows (781), Linux (78), Darwin (32)
- Targets: undefined (891)

### 3. TypeError @ WeakMapMap.js: TypeError: (undefined) - 670 errors (14.4%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (655), aurora (8),  (5), beta (1), unknown (1)
- Platforms: Windows (584), Darwin (56), Linux (30)
- Targets: undefined (670)

### 4. InternalError @ DevToolsUtils.js: Error: (watchTargets) - 382 errors (8.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (382)
- Platforms: Windows (382)
- Targets: server0.conn0.watcher3 (382)

### 5. out of memory @ unknown: Error: (watchTargets) - 365 errors (7.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (354), aurora (9), beta (2)
- Platforms: Windows (318), Darwin (26), Linux (21)
- Targets: server0.conn0.watcher3 (337), server0.conn2.watcher3 (5), server0.conn6.watcher3 (4)

### 6. TypeError @ inspector.js: TypeError: (undefined) - 334 errors (7.2%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (329), aurora (4), beta (1)
- Platforms: Windows (258), Linux (41), Darwin (35)
- Targets: undefined (334)

### 7. TypeError @ node.js: Error: (documentElement) - 216 errors (4.6%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (210), aurora (4), beta (1), nightly (1)
- Platforms: Windows (166), Linux (37), Darwin (13)
- Targets: server0.conn0.watcher2.process9//domwalker21 (9), server0.conn0.watcher2.process7//domwalker22 (7), server0.conn0.watcher2.process7//domwalker21 (6)

### 8. TypeError @ console-messages.js: Error: (watchResources) - 212 errors (4.6%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (207), aurora (4), nightly (1)
- Platforms: Windows (183), Darwin (16), Linux (13)
- Targets: server0.conn0.watcher3 (207), server0.conn1.watcher3 (3), server0.conn2.watcher3 (1)

### 9. InternalError @ devtools-server.js: Error: (watchTargets) - 133 errors (2.9%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (130), aurora (2), nightly (1)
- Platforms: Windows (131), Linux (2)
- Targets: server0.conn0.watcher3 (132), server0.conn1.watcher3 (1)

### 10. SecurityError @ event-collector.js: Error: (querySelector) - 98 errors (2.1%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:283:21
```

**Affected:**
- Channels: release (98)
- Platforms: Windows (98)
- Targets: server0.conn0.watcher2.process14//domwalker71 (4), server0.conn0.watcher2.process13//domwalker77 (4), server0.conn0.watcher2.process13//domwalker95 (4)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 895 occurrences (19.2%)
2. **Error @ Front.js: baseFrontClassDestroy** - 891 occurrences (19.2%)
3. **TypeError @ WeakMapMap.js: set** - 670 occurrences (14.4%)
4. **InternalError @ DevToolsUtils.js: sendQuery/<** - 382 occurrences (8.2%)
5. **out of memory @ unknown: sendQuery/<** - 365 occurrences (7.8%)
6. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 334 occurrences (7.2%)
7. **TypeError @ node.js: get isScrollable** - 216 occurrences (4.6%)
8. **TypeError @ console-messages.js: sendQuery/<** - 212 occurrences (4.6%)
9. **InternalError @ devtools-server.js: sendQuery/<** - 133 occurrences (2.9%)
10. **SecurityError @ event-collector.js: getDOMListeners** - 98 occurrences (2.1%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 19.2% of all errors (895 occurrences)
- 2. **release channel dominance**: 97.6% of errors are from release
- 3. **Platform-specific**: SecurityError @ document-events.js: sendQuery/< is predominantly on Windows (724/895 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 19.2% of all errors

**Priority 2: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:119:23`
  - Impact: 19.2% of all errors

**Priority 3: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 14.4% of all errors

**Priority 4: InternalError @ DevToolsUtils.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 8.2% of all errors

**Priority 5: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 7.8% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

4650 errors recorded from 2026-09-03 15:14 to 2026-09-21 23:54. Top issues: SecurityError @ document-events.js: sendQuery/< (895 errors), Error @ Front.js: baseFrontClassDestroy (891 errors), TypeError @ WeakMapMap.js: set (670 errors). release channel represents 97.6% of errors. Windows accounts for 85.7% of errors.
