# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-06-20 04:59 to 2026-08-16 07:49
**Total Errors**: 4232

## Overview

The analysis reveals 4232 server protocol errors, with the most common error type being 'TypeError @ event-collector.js' (28.9%). **89.2% occur on release**. Windows users account for 74.6% of all errors.

## Platform Distribution

- **Windows**: 3156 errors (74.6%)
- **Darwin**: 677 errors (16.0%)
- **Linux**: 399 errors (9.4%)

## Channel Distribution

- **release**: 3773 errors (89.2%)
- **aurora**: 408 errors (9.6%)
- **beta**: 25 errors (0.6%)
- **default**: 13 errors (0.3%)
- **nightly**: 12 errors (0.3%)
- **esr**: 1 errors (0.0%)

## Error Breakdown by Category

### 1. TypeError @ event-collector.js: Error: (querySelector) - 1221 errors (28.9%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:278:21
```

**Affected:**
- Channels: release (916), aurora (293), beta (8), default (3), esr (1)
- Platforms: Windows (754), Darwin (349), Linux (118)
- Targets: server0.conn0.watcher2.process8//domwalker21 (12), server0.conn0.watcher2.process6885//domwalker55 (6), server0.conn0.watcher2.process2707//domwalker55 (6)

### 2. TypeError @ WeakMapMap.js: TypeError: (undefined) - 843 errors (19.9%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (801), aurora (31), nightly (6), beta (3), default (2)
- Platforms: Windows (763), Darwin (41), Linux (39)
- Targets: undefined (843)

### 3. SecurityError @ document-events.js: Error: (watchResources) - 560 errors (13.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (560)
- Platforms: Windows (382), Linux (120), Darwin (58)
- Targets: server0.conn0.watcher3 (445), server0.conn1.watcher3 (37), server0.conn2.watcher3 (21)

### 4. Error @ Front.js: Error: (undefined) - 297 errors (7.0%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:105:23
```

**Affected:**
- Channels: release (286), aurora (10), beta (1)
- Platforms: Windows (261), Linux (24), Darwin (12)
- Targets: undefined (297)

### 5. SecurityError @ document-events.js: Error: (watchResources) - 252 errors (6.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (238), aurora (14)
- Platforms: Windows (231), Darwin (13), Linux (8)
- Targets: server0.conn0.watcher3 (200), server0.conn2.watcher3 (10), server0.conn1.watcher3 (10)

### 6. out of memory @ unknown: Error: (watchTargets) - 163 errors (3.9%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (163)
- Platforms: Windows (101), Darwin (45), Linux (17)
- Targets: server0.conn0.watcher3 (116), server0.conn1.watcher3 (7), server0.conn3.watcher3 (5)

### 7. TypeError @ inspector.js: TypeError: (undefined) - 99 errors (2.3%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (84), aurora (14), beta (1)
- Platforms: Windows (79), Darwin (14), Linux (6)
- Targets: undefined (99)

### 8. TypeError @ console-messages.js: Error: (watchResources) - 93 errors (2.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (93)
- Platforms: Windows (75), Linux (12), Darwin (6)
- Targets: server0.conn0.watcher3 (81), server0.conn3.watcher3 (3), server0.conn2.watcher3 (3)

### 9. TypeError @ node.js: Error: (documentElement) - 76 errors (1.8%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (70), aurora (5), beta (1)
- Platforms: Windows (68), Darwin (5), Linux (3)
- Targets: server0.conn0.watcher2.process8//domwalker21 (4), server0.conn0.watcher2.process7//domwalker21 (4), server0.conn0.watcher2.process9//domwalker21 (3)

### 10. out of memory @ unknown: Error: (watchTargets) - 45 errors (1.1%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:404:31
```

**Affected:**
- Channels: release (45)
- Platforms: Darwin (22), Windows (21), Linux (2)
- Targets: server0.conn0.watcher3 (35), server0.conn2.watcher3 (3), server0.conn77.watcher3 (1)

## Top Error Types Summary

1. **TypeError @ event-collector.js: getDOMListeners** - 1221 occurrences (28.9%)
2. **TypeError @ WeakMapMap.js: set** - 843 occurrences (19.9%)
3. **SecurityError @ document-events.js: sendQuery/<** - 560 occurrences (13.2%)
4. **Error @ Front.js: baseFrontClassDestroy** - 297 occurrences (7.0%)
5. **SecurityError @ document-events.js: sendQuery/<** - 252 occurrences (6.0%)
6. **out of memory @ unknown: sendQuery/<** - 163 occurrences (3.9%)
7. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 99 occurrences (2.3%)
8. **TypeError @ console-messages.js: sendQuery/<** - 93 occurrences (2.2%)
9. **TypeError @ node.js: get isScrollable** - 76 occurrences (1.8%)
10. **out of memory @ unknown: onPacket/<** - 45 occurrences (1.1%)

## Actionable Insights

- 1. **TypeError @ event-collector.js: getDOMListeners** accounts for 28.9% of all errors (1221 occurrences)
- 2. **release channel dominance**: 89.2% of errors are from release
- 3. **Platform-specific**: TypeError @ WeakMapMap.js: set is predominantly on Windows (763/843 errors)

## Recommendations

**Priority 1: TypeError @ event-collector.js: getDOMListeners**
  - File location: `devtools/server/actors/inspector/event-collector.js:278:21`
  - Impact: 28.9% of all errors

**Priority 2: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 19.9% of all errors

**Priority 3: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18`
  - Impact: 13.2% of all errors

**Priority 4: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:105:23`
  - Impact: 7.0% of all errors

**Priority 5: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18`
  - Impact: 6.0% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

4232 errors recorded from 2026-06-20 04:59 to 2026-08-16 07:49. Top issues: TypeError @ event-collector.js: getDOMListeners (1221 errors), TypeError @ WeakMapMap.js: set (843 errors), SecurityError @ document-events.js: sendQuery/< (560 errors). release channel represents 89.2% of errors. Windows accounts for 74.6% of errors.
