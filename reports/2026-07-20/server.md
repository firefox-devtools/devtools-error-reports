# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-06-18 14:15 to 2026-07-19 23:56
**Total Errors**: 2958

## Overview

The analysis reveals 2958 server protocol errors, with the most common error type being 'TypeError @ WeakMapMap.js' (33.8%). **85.6% occur on release**. Windows users account for 74.8% of all errors.

## Platform Distribution

- **Windows**: 2213 errors (74.8%)
- **Darwin**: 381 errors (12.9%)
- **Linux**: 364 errors (12.3%)

## Channel Distribution

- **release**: 2532 errors (85.6%)
- **aurora**: 376 errors (12.7%)
- **beta**: 26 errors (0.9%)
- **nightly**: 19 errors (0.6%)
- **default**: 5 errors (0.2%)

## Error Breakdown by Category

### 1. TypeError @ WeakMapMap.js: TypeError: (undefined) - 999 errors (33.8%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (952), aurora (40), nightly (4), beta (2), default (1)
- Platforms: Windows (865), Linux (76), Darwin (58)
- Targets: undefined (999)

### 2. SecurityError @ document-events.js: Error: (watchResources) - 852 errors (28.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (851), aurora (1)
- Platforms: Windows (656), Linux (117), Darwin (79)
- Targets: server0.conn0.watcher3 (679), server0.conn1.watcher3 (49), server0.conn2.watcher3 (38)

### 3. TypeError @ event-collector.js: Error: (querySelector) - 296 errors (10.0%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:278:21
```

**Affected:**
- Channels: aurora (273), beta (19), nightly (2), release (1), default (1)
- Platforms: Darwin (118), Windows (113), Linux (65)
- Targets: server0.conn0.watcher2.process1473//domwalker91 (8), server0.conn0.watcher2.process16//domwalker38 (8), server0.conn0.watcher2.process305//domwalker23 (6)

### 4. TypeError @ console-messages.js: Error: (watchResources) - 152 errors (5.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (152)
- Platforms: Windows (139), Linux (9), Darwin (4)
- Targets: server0.conn0.watcher3 (145), server0.conn2.watcher3 (2), server0.conn1.watcher3 (2)

### 5. out of memory @ unknown: Error: (watchTargets) - 134 errors (4.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (134)
- Platforms: Windows (87), Darwin (25), Linux (22)
- Targets: server0.conn0.watcher3 (109), server0.conn1.watcher3 (8), server0.conn2.watcher3 (8)

### 6. InvalidStateError @ unknown: Error: (watchTargets) - 77 errors (2.6%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (77)
- Platforms: Windows (56), Linux (11), Darwin (10)
- Targets: server0.conn0.watcher3 (76), server0.conn1.watcher3 (1)

### 7. TypeError @ document-events.js: Error: (watchResources) - 58 errors (2.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (58)
- Platforms: Windows (38), Linux (12), Darwin (8)
- Targets: server0.conn0.watcher3 (51), server0.conn3.watcher3 (2), server0.conn1.watcher3 (2)

### 8. Error @ FrontClassWithSpec.js: Error: (undefined) - 40 errors (1.4%)

**Error location:**
```
generateRequestMethods/</frontProto[name]@resource://devtools/shared/protocol/Front/FrontClassWithSpec.js:32:15
```

**Affected:**
- Channels: release (39), default (1)
- Platforms: Windows (33), Linux (5), Darwin (2)
- Targets: undefined (40)

### 9. out of memory @ unknown: Error: (watchTargets) - 33 errors (1.1%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:404:31
```

**Affected:**
- Channels: release (33)
- Platforms: Windows (18), Linux (8), Darwin (7)
- Targets: server0.conn0.watcher3 (22), server0.conn3.watcher3 (4), server0.conn32.watcher3 (1)

### 10. Error @ Front.js: Error: (undefined) - 30 errors (1.0%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:105:23
```

**Affected:**
- Channels: release (16), aurora (12), beta (2)
- Platforms: Windows (18), Linux (8), Darwin (4)
- Targets: undefined (30)

## Top Error Types Summary

1. **TypeError @ WeakMapMap.js: set** - 999 occurrences (33.8%)
2. **SecurityError @ document-events.js: sendQuery/<** - 852 occurrences (28.8%)
3. **TypeError @ event-collector.js: getDOMListeners** - 296 occurrences (10.0%)
4. **TypeError @ console-messages.js: sendQuery/<** - 152 occurrences (5.1%)
5. **out of memory @ unknown: sendQuery/<** - 134 occurrences (4.5%)
6. **InvalidStateError @ unknown: sendQuery/<** - 77 occurrences (2.6%)
7. **TypeError @ document-events.js: sendQuery/<** - 58 occurrences (2.0%)
8. **Error @ FrontClassWithSpec.js: generateRequestMethods/</frontProto[name]** - 40 occurrences (1.4%)
9. **out of memory @ unknown: onPacket/<** - 33 occurrences (1.1%)
10. **Error @ Front.js: baseFrontClassDestroy** - 30 occurrences (1.0%)

## Actionable Insights

- 1. **TypeError @ WeakMapMap.js: set** accounts for 33.8% of all errors (999 occurrences)
- 2. **release channel dominance**: 85.6% of errors are from release
- 3. **Platform-specific**: TypeError @ WeakMapMap.js: set is predominantly on Windows (865/999 errors)

## Recommendations

**Priority 1: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 33.8% of all errors

**Priority 2: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18`
  - Impact: 28.8% of all errors

**Priority 3: TypeError @ event-collector.js: getDOMListeners**
  - File location: `devtools/server/actors/inspector/event-collector.js:278:21`
  - Impact: 10.0% of all errors

**Priority 4: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18`
  - Impact: 5.1% of all errors

**Priority 5: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18`
  - Impact: 4.5% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

2958 errors recorded from 2026-06-18 14:15 to 2026-07-19 23:56. Top issues: TypeError @ WeakMapMap.js: set (999 errors), SecurityError @ document-events.js: sendQuery/< (852 errors), TypeError @ event-collector.js: getDOMListeners (296 errors). release channel represents 85.6% of errors. Windows accounts for 74.8% of errors.
