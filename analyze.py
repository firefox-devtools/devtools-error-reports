#!/usr/bin/env python3
"""
DevTools Telemetry Error Analysis Script

Analyzes Firefox DevTools toolbox error telemetry CSV exports.
Supports both server errors and component (React) errors.
Automatically detects error patterns and generates detailed analysis reports.

Usage:
    python3 analyze.py <csv_file> [options]
    python3 analyze.py --help
"""

import csv
import json
import argparse
import sys
from collections import defaultdict, Counter
from datetime import datetime
from typing import Dict, List, Any


class TelemetryAnalyzer:
    def __init__(self, csv_path: str, top_n: int = 10, min_occurrences: int = 1):
        self.csv_path = csv_path
        self.top_n = top_n
        self.min_occurrences = min_occurrences
        self.errors = []
        self.total = 0
        self.csv_type = None  # 'server' or 'component'

    def detect_csv_type(self, header_row):
        """Detect whether this is a server error or component error CSV."""
        if 'error' in header_row:
            return 'server'
        elif 'component_stack' in header_row:
            return 'component'
        else:
            raise ValueError(f"Unknown CSV format. Headers: {header_row}")

    def load_data(self):
        """Load and parse CSV data, auto-detecting the type."""
        with open(self.csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            # Detect CSV type from first row
            first_row = next(reader, None)
            if first_row is None:
                raise ValueError("Empty CSV file")

            self.csv_type = self.detect_csv_type(first_row.keys())

            # Process first row
            if self.csv_type == 'server':
                self._parse_server_error(first_row)
            else:
                self._parse_component_error(first_row)

            # Process remaining rows
            for row in reader:
                try:
                    if self.csv_type == 'server':
                        self._parse_server_error(row)
                    else:
                        self._parse_component_error(row)
                except (json.JSONDecodeError, KeyError) as e:
                    print(f"Warning: Skipping malformed row: {e}", file=sys.stderr)

        self.total = len(self.errors)
        if self.total == 0:
            raise ValueError("No valid error data found in CSV")

    def _parse_server_error(self, row):
        """Parse a server error CSV row."""
        event_extra = json.loads(row['event_extra'])
        self.errors.append({
            'timestamp': row['event_timestamp'],
            'channel': row['app_channel'],
            'os': row['os'],
            'error_type': 'server',
            'packet_error': row['error'],
            'error_name': event_extra.get('error_name', ''),
            'packet_target': event_extra.get('packet_target', ''),
            'packet_type': event_extra.get('packet_type', ''),
            'stack': event_extra.get('stack', ''),
            'server_stack': event_extra.get('server_stack', ''),
            'component_stack': ''
        })

    def _parse_component_error(self, row):
        """Parse a component error CSV row."""
        event_extra = json.loads(row['event_extra'])
        self.errors.append({
            'timestamp': row['event_timestamp'],
            'channel': row['app_channel'],
            'os': row['os'],
            'error_type': 'component',
            'error_name': row['error_name'],
            'component_stack': row['component_stack'],
            'stack': event_extra.get('stack', ''),
            'packet_error': '',
            'packet_target': '',
            'packet_type': '',
            'server_stack': ''
        })

    def categorize_errors(self):
        """Automatically categorize errors by multiple dimensions."""
        categories = {
            'by_error_name': Counter(),
            'by_channel': Counter(),
            'by_platform': Counter(),
        }

        if self.csv_type == 'server':
            categories['by_packet_error'] = Counter()
            categories['by_packet_type'] = Counter()

        for error in self.errors:
            categories['by_error_name'][error['error_name']] += 1
            categories['by_channel'][error['channel']] += 1
            categories['by_platform'][error['os']] += 1

            if self.csv_type == 'server':
                categories['by_packet_error'][error['packet_error']] += 1
                if error['packet_type']:
                    categories['by_packet_type'][error['packet_type']] += 1

        return categories

    def detect_error_patterns(self):
        """Detect unique error patterns by combining multiple attributes."""
        patterns = defaultdict(list)

        for error in self.errors:
            if self.csv_type == 'server':
                # Server errors: group by packet_error, error_name, and stack signatures
                stack_signature = self._extract_stack_signature(error['stack'])
                server_stack_signature = self._extract_stack_signature(error['server_stack'])

                pattern_key = (
                    error['packet_error'],
                    error['error_name'],
                    stack_signature,
                    server_stack_signature,
                    error['packet_type']
                )
            else:
                # Component errors: group by error_name, component, and stack signature
                stack_signature = self._extract_stack_signature(error['stack'])
                component_signature = self._extract_component_signature(error['component_stack'])

                pattern_key = (
                    error['error_name'],
                    component_signature,
                    stack_signature
                )

            patterns[pattern_key].append(error)

        # Sort by frequency
        sorted_patterns = sorted(patterns.items(), key=lambda x: len(x[1]), reverse=True)
        return sorted_patterns

    def _extract_stack_signature(self, stack: str, max_length: int = 150) -> str:
        """Extract a signature from a stack trace (first meaningful frame)."""
        if not stack:
            return ""

        # Get first line or first N characters
        first_line = stack.split('\n')[0] if '\n' in stack else stack
        return first_line[:max_length]

    def _extract_component_signature(self, component_stack: str) -> str:
        """Extract signature from React component stack (first component)."""
        if not component_stack:
            return ""

        # Component stack looks like "    in ComponentName"
        lines = component_stack.strip().split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith('in '):
                # Extract component name
                component = line[3:].strip()
                return component

        return ""

    def analyze_error_group(self, errors: List[Dict]) -> Dict[str, Any]:
        """Analyze a group of similar errors."""
        channels = Counter(e['channel'] for e in errors)
        platforms = Counter(e['os'] for e in errors)

        additional = {}
        if self.csv_type == 'server':
            targets = Counter(e['packet_target'] for e in errors if e['packet_target'])
            if targets:
                additional['targets'] = dict(targets)
        else:
            # For component errors, count affected components
            components = []
            for e in errors:
                comp = self._extract_component_signature(e['component_stack'])
                if comp:
                    components.append(comp)
            if components:
                additional['components'] = dict(Counter(components))

        # Get representative example
        example = errors[0]

        return {
            'count': len(errors),
            'percentage': len(errors) / self.total * 100,
            'channels': dict(channels),
            'platforms': dict(platforms),
            'example': example,
            **additional
        }

    def generate_detailed_report(self) -> str:
        """Generate comprehensive markdown report."""
        categories = self.categorize_errors()
        patterns = self.detect_error_patterns()

        error_type_name = "Server Protocol" if self.csv_type == 'server' else "Component (React)"

        lines = []
        lines.append(f"# DevTools Toolbox Error Analysis - {error_type_name} Errors")
        lines.append(f"**Total Errors**: {self.total}")
        lines.append("")

        # Overview
        lines.append("## Overview")
        lines.append("")
        lines.append(self._generate_overview(categories))
        lines.append("")

        # Platform Distribution
        lines.append("## Platform Distribution")
        lines.append("")
        for platform, count in categories['by_platform'].most_common():
            pct = count / self.total * 100
            lines.append(f"- **{platform}**: {count} errors ({pct:.1f}%)")
        lines.append("")

        # Channel Distribution
        lines.append("## Channel Distribution")
        lines.append("")
        for channel, count in categories['by_channel'].most_common():
            pct = count / self.total * 100
            lines.append(f"- **{channel}**: {count} errors ({pct:.1f}%)")
        lines.append("")

        # Error Breakdown by Category
        lines.append("## Error Breakdown by Category")
        lines.append("")

        # Analyze top N patterns
        for i, (pattern_key, error_group) in enumerate(patterns[:self.top_n], 1):
            if len(error_group) < self.min_occurrences:
                continue

            analysis = self.analyze_error_group(error_group)
            lines.append(self._format_error_category(i, pattern_key, analysis))
            lines.append("")

        # Top Error Types Summary
        lines.append("## Top Error Types Summary")
        lines.append("")
        for i, (pattern_key, error_group) in enumerate(patterns[:self.top_n], 1):
            if len(error_group) < self.min_occurrences:
                continue

            count = len(error_group)
            pct = count / self.total * 100

            # Create short description
            desc = self._create_short_description(pattern_key)
            lines.append(f"{i}. **{desc}** - {count} occurrences ({pct:.1f}%)")
        lines.append("")

        # Actionable Insights
        lines.append("## Actionable Insights")
        lines.append("")
        lines.append(self._generate_insights(patterns, categories))
        lines.append("")

        # Recommendations
        lines.append("## Recommendations")
        lines.append("")
        lines.append(self._generate_recommendations(patterns[:5]))

        return '\n'.join(lines)

    def top_issues(self, n: int):
        """Return [(short description, count)] for the n most frequent patterns."""
        return [(self._create_short_description(key), len(group))
                for key, group in self.detect_error_patterns()[:n]]

    def generate_short_summary(self) -> str:
        """Generate concise summary for status documents."""
        categories = self.categorize_errors()

        error_type_name = "server protocol" if self.csv_type == 'server' else "component (React)"

        top_issues = [f"{desc} ({count} errors)" for desc, count in self.top_issues(3)]

        # Key stats
        primary_channel = categories['by_channel'].most_common(1)[0]
        primary_platform = categories['by_platform'].most_common(1)[0]

        summary = f"""## DevTools Toolbox {error_type_name.title()} Errors (7-day analysis)

{self.total} errors recorded in the last 7 days. Top issues: {', '.join(top_issues)}. {primary_channel[0]} channel represents {primary_channel[1]/self.total*100:.1f}% of errors. {primary_platform[0]} accounts for {primary_platform[1]/self.total*100:.1f}% of errors."""

        return summary

    def _generate_overview(self, categories) -> str:
        """Generate overview paragraph."""
        error_type_name = "server protocol" if self.csv_type == 'server' else "component (React)"

        if self.csv_type == 'server':
            top_error = categories['by_packet_error'].most_common(1)[0]
            overview = f"The analysis reveals {self.total} {error_type_name} errors, "
            overview += f"with the most common error type being '{top_error[0]}' ({top_error[1]/self.total*100:.1f}%). "
        else:
            top_error = categories['by_error_name'].most_common(1)[0]
            overview = f"The analysis reveals {self.total} {error_type_name} errors, "
            overview += f"with the most common error being '{top_error[0]}' ({top_error[1]/self.total*100:.1f}%). "

        top_channel = categories['by_channel'].most_common(1)[0]
        top_platform = categories['by_platform'].most_common(1)[0]

        overview += f"**{top_channel[1]/self.total*100:.1f}% occur on {top_channel[0]}**. "
        overview += f"{top_platform[0]} users account for {top_platform[1]/self.total*100:.1f}% of all errors."

        return overview

    def _format_error_category(self, index: int, pattern_key, analysis: Dict) -> str:
        """Format a single error category section."""
        lines = []

        if self.csv_type == 'server':
            packet_error, error_name, stack_sig, server_stack_sig, packet_type = pattern_key

            # Build title
            title_parts = []
            if packet_error and packet_error != 'undefined':
                title_parts.append(packet_error)
            if error_name:
                title_parts.append(error_name)
            if packet_type:
                title_parts.append(f"({packet_type})")

            title = ': '.join(title_parts) if title_parts else "Unclassified Error"

            lines.append(f"### {index}. {title} - {analysis['count']} errors ({analysis['percentage']:.1f}%)")
            lines.append("")

            # Description based on stack
            if stack_sig or server_stack_sig:
                lines.append("**Error location:**")
                lines.append("```")
                if server_stack_sig:
                    lines.append(server_stack_sig)
                elif stack_sig:
                    lines.append(stack_sig)
                lines.append("```")
                lines.append("")

            # Affected systems
            lines.append("**Affected:**")
            lines.append(f"- Channels: {self._format_counter(analysis['channels'])}")
            lines.append(f"- Platforms: {self._format_counter(analysis['platforms'])}")
            if 'targets' in analysis:
                lines.append(f"- Targets: {self._format_counter(analysis['targets'], max_items=3)}")

        else:  # component errors
            error_name, component_sig, stack_sig = pattern_key

            title = f"{error_name} in {component_sig}" if component_sig else error_name

            lines.append(f"### {index}. {title} - {analysis['count']} errors ({analysis['percentage']:.1f}%)")
            lines.append("")

            # Component stack
            if component_sig:
                lines.append("**Component:**")
                lines.append(f"- Primary: `{component_sig}`")
                lines.append("")

            # JS stack location
            if stack_sig:
                lines.append("**Error location:**")
                lines.append("```")
                lines.append(stack_sig)
                lines.append("```")
                lines.append("")

            # Affected systems
            lines.append("**Affected:**")
            lines.append(f"- Channels: {self._format_counter(analysis['channels'])}")
            lines.append(f"- Platforms: {self._format_counter(analysis['platforms'])}")

        return '\n'.join(lines)

    def _format_counter(self, counter_dict: Dict, max_items: int = None) -> str:
        """Format a counter dictionary for display."""
        items = sorted(counter_dict.items(), key=lambda x: x[1], reverse=True)
        if max_items:
            items = items[:max_items]
        return ', '.join(f"{k} ({v})" for k, v in items)

    def _create_short_description(self, pattern_key) -> str:
        """Create a short description of an error pattern."""
        if self.csv_type == 'server':
            packet_error, error_name, stack_sig, server_stack_sig, packet_type = pattern_key

            # Try to extract meaningful function name from stack
            sig = server_stack_sig or stack_sig
            if sig and '@' in sig:
                func_part = sig.split('@')[0].strip()
                if func_part:
                    return f"{packet_error}: {func_part}"

            if packet_error and packet_error != 'undefined':
                if packet_type:
                    return f"{packet_error} in {packet_type}"
                return packet_error

            if error_name:
                if packet_type:
                    return f"{error_name} in {packet_type}"
                return error_name

            return "Unclassified error"

        else:  # component errors
            error_name, component_sig, stack_sig = pattern_key

            if component_sig:
                return f"{error_name} in {component_sig}"

            if stack_sig and '@' in stack_sig:
                func_part = stack_sig.split('@')[0].strip()
                if func_part:
                    return f"{error_name}: {func_part}"

            return error_name

    def _generate_insights(self, patterns, categories) -> str:
        """Generate actionable insights."""
        lines = []

        # Insight 1: Top error dominance
        if patterns:
            top_pattern = patterns[0]
            top_count = len(top_pattern[1])
            top_pct = top_count / self.total * 100
            desc = self._create_short_description(top_pattern[0])
            lines.append(f"1. **{desc}** accounts for {top_pct:.1f}% of all errors ({top_count} occurrences)")

        # Insight 2: Channel concentration
        top_channel = categories['by_channel'].most_common(1)[0]
        if top_channel[1] / self.total > 0.7:
            lines.append(f"2. **{top_channel[0]} channel dominance**: {top_channel[1]/self.total*100:.1f}% of errors are from {top_channel[0]}")

        # Insight 3: Platform-specific issues
        for pattern_key, error_group in patterns[:5]:
            platforms = Counter(e['os'] for e in error_group)
            if platforms and platforms.most_common(1)[0][1] / len(error_group) > 0.8:
                dominant_platform = platforms.most_common(1)[0][0]
                desc = self._create_short_description(pattern_key)
                lines.append(f"3. **Platform-specific**: {desc} is predominantly on {dominant_platform} ({platforms.most_common(1)[0][1]}/{len(error_group)} errors)")
                break

        return '\n'.join(f"- {line}" for line in lines)

    def _generate_recommendations(self, top_patterns) -> str:
        """Generate recommendations based on top patterns."""
        lines = []

        for i, (pattern_key, error_group) in enumerate(top_patterns[:5], 1):
            analysis = self.analyze_error_group(error_group)
            desc = self._create_short_description(pattern_key)

            priority = f"Priority {i}"
            impact = f"{analysis['percentage']:.1f}% of all errors"

            # Try to extract file location
            example = analysis['example']
            location = ""
            if example['server_stack']:
                location = self._extract_file_location(example['server_stack'])
            elif example['stack']:
                location = self._extract_file_location(example['stack'])

            rec = f"**{priority}: {desc}**"
            if location:
                rec += f"\n  - File location: `{location}`"
            rec += f"\n  - Impact: {impact}"

            lines.append(rec)

        return '\n\n'.join(lines)

    def _extract_file_location(self, stack: str) -> str:
        """Extract file location from stack trace."""
        if not stack:
            return ""

        first_line = stack.split('\n')[0]
        if '@resource://' in first_line:
            parts = first_line.split('@resource://')
            if len(parts) > 1:
                return parts[1].split('?')[0]  # Remove query params

        return ""


def main():
    parser = argparse.ArgumentParser(
        description="Analyze Firefox DevTools toolbox error telemetry (server and component errors)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s data.csv
  %(prog)s data.csv --top 15 --min-occurrences 2
  %(prog)s data.csv --summary-only
        """
    )

    parser.add_argument('csv_file', help='Path to CSV telemetry file')
    parser.add_argument('--top', type=int, default=10,
                        help='Number of top error patterns to analyze (default: 10)')
    parser.add_argument('--min-occurrences', type=int, default=1,
                        help='Minimum occurrences to include in report (default: 1)')
    parser.add_argument('--summary-only', action='store_true',
                        help='Generate only the short summary')
    parser.add_argument('--output', '-o', help='Output file (default: stdout)')

    args = parser.parse_args()

    analyzer = TelemetryAnalyzer(args.csv_file, top_n=args.top, min_occurrences=args.min_occurrences)
    analyzer.load_data()

    # Generate report
    if args.summary_only:
        output = analyzer.generate_short_summary()
    else:
        output = analyzer.generate_detailed_report()
        output += "\n\n---\n\n"
        output += analyzer.generate_short_summary()

    # Write output
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"Report written to: {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == '__main__':
    main()
