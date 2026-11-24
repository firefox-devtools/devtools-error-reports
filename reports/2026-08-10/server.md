# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-07-08 14:23 to 2026-08-10 13:03
**Total Errors**: 6465

## Overview

The analysis reveals 6465 server protocol errors, with the most common error type being 'TypeError @ event-collector.js' (34.3%). **96.6% occur on release**. Windows users account for 71.4% of all errors.

## Platform Distribution

- **Windows**: 4618 errors (71.4%)
- **Darwin**: 1060 errors (16.4%)
- **Linux**: 787 errors (12.2%)

## Channel Distribution

- **release**: 6242 errors (96.6%)
- **aurora**: 164 errors (2.5%)
- **default**: 20 errors (0.3%)
- **nightly**: 17 errors (0.3%)
- **beta**: 12 errors (0.2%)
- **esr**: 8 errors (0.1%)
- **unknown**: 2 errors (0.0%)

## Error Breakdown by Category

### 1. TypeError @ event-collector.js: Error: (querySelector) - 2209 errors (34.2%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:278:21
```

**Affected:**
- Channels: release (2139), aurora (53), default (14), esr (3)
- Platforms: Windows (1185), Darwin (657), Linux (367)
- Targets: server0.conn0.watcher2.process7//domwalker21 (18), server0.conn0.watcher2.process9//domwalker21 (12), server0.conn0.watcher2.process8//domwalker21 (11)

### 2. Error @ Front.js: Error: (undefined) - 876 errors (13.5%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:105:23
```

**Affected:**
- Channels: release (875), esr (1)
- Platforms: Windows (760), Linux (82), Darwin (34)
- Targets: undefined (876)

### 3. TypeError @ WeakMapMap.js: TypeError: (undefined) - 829 errors (12.8%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (786), aurora (28), nightly (7), beta (3), default (2), unknown (2), esr (1)
- Platforms: Windows (708), Linux (62), Darwin (59)
- Targets: undefined (829)

### 4. SecurityError @ document-events.js: Error: (watchResources) - 768 errors (11.9%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (767), aurora (1)
- Platforms: Windows (610), Linux (94), Darwin (64)
- Targets: server0.conn0.watcher3 (630), server0.conn1.watcher3 (38), server0.conn2.watcher3 (28)

### 5. TypeError @ inspector.js: TypeError: (undefined) - 291 errors (4.5%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (282), aurora (7), esr (1), nightly (1)
- Platforms: Windows (212), Linux (44), Darwin (35)
- Targets: undefined (291)

### 6. TypeError @ node.js: Error: (documentElement) - 267 errors (4.1%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (266), esr (1)
- Platforms: Windows (225), Linux (27), Darwin (15)
- Targets: server0.conn0.watcher2.process8//domwalker21 (59), server0.conn0.watcher2.process7//domwalker21 (9), server0.conn0.watcher2.process3//domwalker26 (7)

### 7. TypeError @ console-messages.js: Error: (watchResources) - 190 errors (2.9%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (190)
- Platforms: Windows (163), Darwin (15), Linux (12)
- Targets: server0.conn0.watcher3 (182), server0.conn1.watcher3 (3), server0.conn4.watcher3 (2)

### 8. out of memory @ unknown: Error: (watchTargets) - 142 errors (2.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (142)
- Platforms: Windows (86), Darwin (34), Linux (22)
- Targets: server0.conn0.watcher3 (103), server0.conn2.watcher3 (8), server0.conn1.watcher3 (7)

### 9. InternalError @ DevToolsUtils.js: Error: (watchTargets) - 87 errors (1.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (87)
- Platforms: Windows (87)
- Targets: server0.conn0.watcher3 (87)

### 10. InvalidStateError @ unknown: Error: (watchTargets) - 80 errors (1.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (80)
- Platforms: Windows (62), Darwin (12), Linux (6)
- Targets: server0.conn0.watcher3 (80)

## Top Error Types Summary

1. **TypeError @ event-collector.js: getDOMListeners** - 2209 occurrences (34.2%)
2. **Error @ Front.js: baseFrontClassDestroy** - 876 occurrences (13.5%)
3. **TypeError @ WeakMapMap.js: set** - 829 occurrences (12.8%)
4. **SecurityError @ document-events.js: sendQuery/<** - 768 occurrences (11.9%)
5. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 291 occurrences (4.5%)
6. **TypeError @ node.js: get isScrollable** - 267 occurrences (4.1%)
7. **TypeError @ console-messages.js: sendQuery/<** - 190 occurrences (2.9%)
8. **out of memory @ unknown: sendQuery/<** - 142 occurrences (2.2%)
9. **InternalError @ DevToolsUtils.js: sendQuery/<** - 87 occurrences (1.3%)
10. **InvalidStateError @ unknown: sendQuery/<** - 80 occurrences (1.2%)

## Actionable Insights

- 1. **TypeError @ event-collector.js: getDOMListeners** accounts for 34.2% of all errors (2209 occurrences)
- 2. **release channel dominance**: 96.6% of errors are from release
- 3. **Platform-specific**: Error @ Front.js: baseFrontClassDestroy is predominantly on Windows (760/876 errors)

## Recommendations

**Priority 1: TypeError @ event-collector.js: getDOMListeners**
  - File location: `devtools/server/actors/inspector/event-collector.js:278:21`
  - Impact: 34.2% of all errors

**Priority 2: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:105:23`
  - Impact: 13.5% of all errors

**Priority 3: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 12.8% of all errors

**Priority 4: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18`
  - Impact: 11.9% of all errors

**Priority 5: TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<**
  - File location: `devtools/client/inspector/inspector.js:729:13`
  - Impact: 4.5% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

6465 errors recorded from 2026-07-08 14:23 to 2026-08-10 13:03. Top issues: TypeError @ event-collector.js: getDOMListeners (2209 errors), Error @ Front.js: baseFrontClassDestroy (876 errors), TypeError @ WeakMapMap.js: set (829 errors). release channel represents 96.6% of errors. Windows accounts for 71.4% of errors.
