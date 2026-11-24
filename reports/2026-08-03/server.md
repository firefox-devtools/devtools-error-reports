# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-07-03 19:03 to 2026-10-30 15:57
**Total Errors**: 6263

## Overview

The analysis reveals 6263 server protocol errors, with the most common error type being 'TypeError @ event-collector.js' (33.9%). **96.0% occur on release**. Windows users account for 76.9% of all errors.

## Platform Distribution

- **Windows**: 4819 errors (76.9%)
- **Linux**: 770 errors (12.3%)
- **Darwin**: 674 errors (10.8%)

## Channel Distribution

- **release**: 6012 errors (96.0%)
- **aurora**: 187 errors (3.0%)
- **nightly**: 23 errors (0.4%)
- **default**: 14 errors (0.2%)
- **beta**: 13 errors (0.2%)
- **esr**: 11 errors (0.2%)
- **nightly1**: 1 errors (0.0%)
- **unknown**: 1 errors (0.0%)
- ****: 1 errors (0.0%)

## Error Breakdown by Category

### 1. TypeError @ event-collector.js: Error: (querySelector) - 2115 errors (33.8%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:278:21
```

**Affected:**
- Channels: release (2054), aurora (47), esr (6), default (5), nightly (3)
- Platforms: Windows (1442), Linux (354), Darwin (319)
- Targets: server0.conn0.watcher2.process6//domwalker21 (21), server0.conn0.watcher2.process7//domwalker21 (18), server0.conn0.watcher2.process8//domwalker21 (12)

### 2. TypeError @ WeakMapMap.js: TypeError: (undefined) - 813 errors (13.0%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (765), aurora (37), default (4), nightly (3), esr (2), beta (1), unknown (1)
- Platforms: Windows (690), Darwin (64), Linux (59)
- Targets: undefined (813)

### 3. Error @ Front.js: Error: (undefined) - 740 errors (11.8%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:105:23
```

**Affected:**
- Channels: release (736), aurora (3),  (1)
- Platforms: Windows (656), Linux (46), Darwin (38)
- Targets: undefined (740)

### 4. SecurityError @ document-events.js: Error: (watchResources) - 710 errors (11.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (704), aurora (3), esr (1), default (1), nightly (1)
- Platforms: Windows (554), Linux (90), Darwin (66)
- Targets: server0.conn0.watcher3 (584), server0.conn2.watcher3 (27), server0.conn1.watcher3 (26)

### 5. TypeError @ node.js: Error: (documentElement) - 416 errors (6.6%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (415), aurora (1)
- Platforms: Windows (393), Linux (13), Darwin (10)
- Targets: server0.conn0.watcher2.process42//domwalker21 (275), server0.conn0.watcher2.process7//domwalker21 (9), server0.conn0.watcher2.process6//domwalker21 (4)

### 6. TypeError @ inspector.js: TypeError: (undefined) - 265 errors (4.2%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (251), aurora (12), nightly (2)
- Platforms: Windows (204), Darwin (34), Linux (27)
- Targets: undefined (265)

### 7. SecurityError @ document-events.js: Error: (watchResources) - 201 errors (3.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (201)
- Platforms: Windows (95), Linux (79), Darwin (27)
- Targets: server0.conn0.watcher3 (165), server0.conn2.watcher3 (11), server0.conn1.watcher3 (9)

### 8. TypeError @ console-messages.js: Error: (watchResources) - 126 errors (2.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (125), esr (1)
- Platforms: Windows (113), Linux (7), Darwin (6)
- Targets: server0.conn0.watcher3 (115), server0.conn1.watcher3 (5), server0.conn2.watcher3 (3)

### 9. out of memory @ unknown: Error: (watchTargets) - 93 errors (1.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (92), aurora (1)
- Platforms: Windows (69), Darwin (14), Linux (10)
- Targets: server0.conn0.watcher3 (74), server0.conn2.watcher3 (5), server0.conn1.watcher3 (3)

### 10. InvalidStateError @ unknown: Error: (watchTargets) - 63 errors (1.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (63)
- Platforms: Windows (53), Darwin (7), Linux (3)
- Targets: server0.conn0.watcher3 (63)

## Top Error Types Summary

1. **TypeError @ event-collector.js: getDOMListeners** - 2115 occurrences (33.8%)
2. **TypeError @ WeakMapMap.js: set** - 813 occurrences (13.0%)
3. **Error @ Front.js: baseFrontClassDestroy** - 740 occurrences (11.8%)
4. **SecurityError @ document-events.js: sendQuery/<** - 710 occurrences (11.3%)
5. **TypeError @ node.js: get isScrollable** - 416 occurrences (6.6%)
6. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 265 occurrences (4.2%)
7. **SecurityError @ document-events.js: sendQuery/<** - 201 occurrences (3.2%)
8. **TypeError @ console-messages.js: sendQuery/<** - 126 occurrences (2.0%)
9. **out of memory @ unknown: sendQuery/<** - 93 occurrences (1.5%)
10. **InvalidStateError @ unknown: sendQuery/<** - 63 occurrences (1.0%)

## Actionable Insights

- 1. **TypeError @ event-collector.js: getDOMListeners** accounts for 33.8% of all errors (2115 occurrences)
- 2. **release channel dominance**: 96.0% of errors are from release
- 3. **Platform-specific**: TypeError @ WeakMapMap.js: set is predominantly on Windows (690/813 errors)

## Recommendations

**Priority 1: TypeError @ event-collector.js: getDOMListeners**
  - File location: `devtools/server/actors/inspector/event-collector.js:278:21`
  - Impact: 33.8% of all errors

**Priority 2: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 13.0% of all errors

**Priority 3: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:105:23`
  - Impact: 11.8% of all errors

**Priority 4: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18`
  - Impact: 11.3% of all errors

**Priority 5: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 6.6% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

6263 errors recorded from 2026-07-03 19:03 to 2026-10-30 15:57. Top issues: TypeError @ event-collector.js: getDOMListeners (2115 errors), TypeError @ WeakMapMap.js: set (813 errors), Error @ Front.js: baseFrontClassDestroy (740 errors). release channel represents 96.0% of errors. Windows accounts for 76.9% of errors.
