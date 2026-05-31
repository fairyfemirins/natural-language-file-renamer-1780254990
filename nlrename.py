#!/usr/bin/env python3
"""
Natural Language File Renamer (nlrename)

A CLI tool to rename files using natural language transformations:
- Regex substitution: s/foo/bar/
- Date transformations: today, yesterday, YYYY-MM-DD
- Case transformations: upper, lower, title
- Sequential numbering: seq:start:step

Example:
  nlrename "s/foo/bar/" "today + original" "seq:1:1" --files file1.txt file2.txt
"""

import os
import re
import sys
from datetime import datetime, timedelta
import click
from dateutil.relativedelta import relativedelta


def apply_regex(filename: str, pattern: str) -> str:
    """Apply regex substitution to filename."""
    try:
        # Extract s/foo/bar/ pattern
        match = re.match(r's/(.*?)/(.*?)/', pattern)
        if not match:
            return filename
        old, new = match.groups()
        return re.sub(old, new, filename)
    except Exception:
        return filename


def apply_date(filename: str, date_expr: str) -> str:
    """Apply date transformation to filename."""
    today = datetime.now()
    date_map = {
        'today': today.strftime('%Y-%m-%d'),
        'yesterday': (today - timedelta(days=1)).strftime('%Y-%m-%d'),
        'tomorrow': (today + timedelta(days=1)).strftime('%Y-%m-%d'),
    }
    
    # Check for YYYY-MM-DD format
    if re.match(r'\d{4}-\d{2}-\d{2}', date_expr):
        return filename.replace('{date}', date_expr)
    
        # Check for relative dates (e.g., "1 week ago")
        try:
            if 'ago' in date_expr:
                parts = date_expr.split()
                value = int(parts[0])
                unit = parts[1].rstrip('s')  # Remove plural
                delta = relativedelta(**{unit: value})
                return filename.replace('{date}', (today - delta).strftime('%Y-%m-%d'))
        except Exception:
            pass
    
    return filename.replace('{date}', date_map.get(date_expr, date_expr))


def apply_case(filename: str, case_expr: str) -> str:
    """Apply case transformation to filename."""
    case_map = {
        'upper': filename.upper,
        'lower': filename.lower,
        'title': filename.title,
    }
    return case_map.get(case_expr, lambda: filename)()


def apply_sequential(filename: str, seq_expr: str, index: int) -> str:
    """Apply sequential numbering to filename."""
    try:
        parts = seq_expr.split(':')
        if len(parts) != 3:
            return filename
        start, step = map(int, parts[1:])
        seq_num = start + index * step
        return filename.replace('{seq}', str(seq_num).zfill(len(parts[2])))
    except Exception:
        return filename


def transform_filename(filename: str, transformations: list[str], index: int = 0) -> str:
    """Apply all transformations to filename."""
    name, ext = os.path.splitext(filename)
    for transform in transformations:
        if transform.startswith('s/'):
            name = apply_regex(name, transform)
        elif transform in ['upper', 'lower', 'title']:
            name = apply_case(name, transform)
        elif transform.startswith('seq:'):
            name = apply_sequential(name, transform, index)
        else:
            name = apply_date(name, transform)
    return name + ext


@click.command()
@click.argument('transformations', nargs=-1, type=str)
@click.option('--files', '-f', multiple=True, required=True, help='Files to rename')
@click.option('--dry-run', is_flag=True, help='Show what would be renamed')
def cli(transformations: tuple[str, ...], files: tuple[str, ...], dry_run: bool):
    """Rename files using natural language transformations."""
    if not transformations:
        raise click.UsageError('At least one transformation is required')
    
    for idx, filepath in enumerate(files):
        if not os.path.exists(filepath):
            click.echo(f"Error: File not found - {filepath}", err=True)
            continue
        
        dirname = os.path.dirname(filepath)
        filename = os.path.basename(filepath)
        new_name = transform_filename(filename, list(transformations), idx)
        new_path = os.path.join(dirname, new_name)
        
        if dry_run:
            click.echo(f"{filepath} -> {new_path}")
        else:
            try:
                os.rename(filepath, new_path)
                click.echo(f"Renamed: {filepath} -> {new_path}")
            except Exception as e:
                click.echo(f"Error renaming {filepath}: {e}", err=True)


if __name__ == '__main__':
    cli()