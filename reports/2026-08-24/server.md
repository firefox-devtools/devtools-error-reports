# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-06-26 07:36 to 2026-08-23 23:43
**Total Errors**: 4677

## Overview

The analysis reveals 4677 server protocol errors, with the most common error type being 'Error @ Front.js' (19.2%). **96.6% occur on release**. Windows users account for 79.5% of all errors.

## Platform Distribution

- **Windows**: 3717 errors (79.5%)
- **Linux**: 551 errors (11.8%)
- **Darwin**: 409 errors (8.7%)

## Channel Distribution

- **release**: 4518 errors (96.6%)
- **aurora**: 122 errors (2.6%)
- **default**: 12 errors (0.3%)
- **nightly**: 10 errors (0.2%)
- **beta**: 7 errors (0.1%)
- **esr**: 7 errors (0.1%)
- **unknown**: 1 errors (0.0%)

## Error Breakdown by Category

### 1. TypeError @ WeakMapMap.js: TypeError: (undefined) - 854 errors (18.3%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (820), aurora (27), nightly (6), unknown (1)
- Platforms: Windows (742), Linux (59), Darwin (53)
- Targets: undefined (854)

### 2. Error @ Front.js: Error: (undefined) - 552 errors (11.8%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:105:23
```

**Affected:**
- Channels: release (551), esr (1)
- Platforms: Windows (442), Linux (74), Darwin (36)
- Targets: undefined (552)

### 3. SecurityError @ document-events.js: Error: (watchResources) - 502 errors (10.7%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (496), default (3), esr (2), aurora (1)
- Platforms: Windows (373), Linux (79), Darwin (50)
- Targets: server0.conn0.watcher3 (415), server0.conn1.watcher3 (23), server0.conn2.watcher3 (15)

### 4. Error @ Front.js: Error: (undefined) - 345 errors (7.4%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:119:23
```

**Affected:**
- Channels: release (323), aurora (19), beta (3)
- Platforms: Windows (314), Darwin (17), Linux (14)
- Targets: undefined (345)

### 5. InternalError @ devtools-server.js: Error: (watchTargets) - 343 errors (7.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (343)
- Platforms: Windows (343)
- Targets: server0.conn0.watcher3 (343)

### 6. TypeError @ inspector.js: TypeError: (undefined) - 322 errors (6.9%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (307), aurora (14), beta (1)
- Platforms: Windows (230), Linux (51), Darwin (41)
- Targets: undefined (322)

### 7. SecurityError @ document-events.js: Error: (watchResources) - 286 errors (6.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (274), aurora (12)
- Platforms: Windows (242), Darwin (30), Linux (14)
- Targets: server0.conn0.watcher3 (232), server0.conn2.watcher3 (15), server0.conn1.watcher3 (11)

### 8. TypeError @ event-collector.js: Error: (querySelector) - 232 errors (5.0%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:278:21
```

**Affected:**
- Channels: release (215), aurora (9), default (4), esr (4)
- Platforms: Linux (111), Windows (83), Darwin (38)
- Targets: server0.conn0.watcher2.process7//domwalker21 (5), server0.conn0.watcher2.process77//domwalker23 (4), server0.conn0.watcher2.process9//domwalker47 (4)

### 9. TypeError @ node.js: Error: (documentElement) - 208 errors (4.4%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (207), aurora (1)
- Platforms: Windows (170), Linux (27), Darwin (11)
- Targets: server0.conn0.watcher2.process7//domwalker21 (82), server0.conn0.watcher2.process8//domwalker21 (5), server0.conn0.watcher2.process20//domwalker21 (4)

### 10. out of memory @ unknown: Error: (watchTargets) - 149 errors (3.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (148), aurora (1)
- Platforms: Windows (75), Darwin (45), Linux (29)
- Targets: server0.conn0.watcher3 (111), server0.conn2.watcher3 (11), server0.conn1.watcher3 (8)

## Top Error Types Summary

1. **TypeError @ WeakMapMap.js: set** - 854 occurrences (18.3%)
2. **Error @ Front.js: baseFrontClassDestroy** - 552 occurrences (11.8%)
3. **SecurityError @ document-events.js: sendQuery/<** - 502 occurrences (10.7%)
4. **Error @ Front.js: baseFrontClassDestroy** - 345 occurrences (7.4%)
5. **InternalError @ devtools-server.js: sendQuery/<** - 343 occurrences (7.3%)
6. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 322 occurrences (6.9%)
7. **SecurityError @ document-events.js: sendQuery/<** - 286 occurrences (6.1%)
8. **TypeError @ event-collector.js: getDOMListeners** - 232 occurrences (5.0%)
9. **TypeError @ node.js: get isScrollable** - 208 occurrences (4.4%)
10. **out of memory @ unknown: sendQuery/<** - 149 occurrences (3.2%)

## Actionable Insights

- 1. **TypeError @ WeakMapMap.js: set** accounts for 18.3% of all errors (854 occurrences)
- 2. **release channel dominance**: 96.6% of errors are from release
- 3. **Platform-specific**: TypeError @ WeakMapMap.js: set is predominantly on Windows (742/854 errors)

## Recommendations

**Priority 1: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 18.3% of all errors

**Priority 2: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:105:23`
  - Impact: 11.8% of all errors

**Priority 3: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18`
  - Impact: 10.7% of all errors

**Priority 4: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:119:23`
  - Impact: 7.4% of all errors

**Priority 5: InternalError @ devtools-server.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18`
  - Impact: 7.3% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

4677 errors recorded from 2026-06-26 07:36 to 2026-08-23 23:43. Top issues: TypeError @ WeakMapMap.js: set (854 errors), Error @ Front.js: baseFrontClassDestroy (552 errors), SecurityError @ document-events.js: sendQuery/< (502 errors). release channel represents 96.6% of errors. Windows accounts for 79.5% of errors.
