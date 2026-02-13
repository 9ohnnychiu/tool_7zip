#!/usr/bin/env python
"""
extract.py - A reusable tool to extract .7z archives using py7zr.

Usage:
    python extract.py <archive> [--output <dir>] [--list] [--password <pw>]

Examples:
    python extract.py myfile.7z
    python extract.py myfile.7z --output ./extracted
    python extract.py myfile.7z --list
    python extract.py myfile.7z --password secret
    python extract.py *.7z                          # extract all .7z files
"""

import argparse
import glob
import os
import sys

try:
    import py7zr
except ImportError:
    print("Error: py7zr is not installed.")
    print("Install it with:  pip install py7zr")
    sys.exit(1)


def list_archive(archive_path, password=None):
    """List the contents of a .7z archive without extracting."""
    kwargs = {"mode": "r"}
    if password:
        kwargs["password"] = password
    with py7zr.SevenZipFile(archive_path, **kwargs) as z:
        entries = z.list()
        total_size = 0
        print(f"{'Size':>12}  {'Compressed':>12}  {'Name'}")
        print(f"{'----':>12}  {'----------':>12}  {'----'}")
        for entry in entries:
            size = entry.uncompressed if hasattr(entry, "uncompressed") else 0
            compressed = entry.compressed if hasattr(entry, "compressed") else 0
            total_size += size
            print(f"{size:>12,}  {compressed:>12,}  {entry.filename}")
        print(f"\n  {len(entries)} file(s), {total_size:,} bytes uncompressed")


def extract_archive(archive_path, output_dir=None, password=None):
    """Extract a .7z archive to the specified directory."""
    if output_dir is None:
        # Default: extract to a folder named after the archive (without extension)
        output_dir = os.path.splitext(os.path.basename(archive_path))[0]

    os.makedirs(output_dir, exist_ok=True)

    kwargs = {"mode": "r"}
    if password:
        kwargs["password"] = password

    with py7zr.SevenZipFile(archive_path, **kwargs) as z:
        z.extractall(output_dir)

    return output_dir


def resolve_archives(patterns):
    """Resolve glob patterns to a list of .7z file paths."""
    files = []
    for pattern in patterns:
        matched = glob.glob(pattern)
        if matched:
            files.extend(matched)
        else:
            # Treat as a literal path
            if os.path.isfile(pattern):
                files.append(pattern)
            else:
                print(f"Warning: '{pattern}' not found, skipping.")
    return files


def main():
    parser = argparse.ArgumentParser(
        description="Extract .7z archives using py7zr.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""\
examples:
  %(prog)s myfile.7z
  %(prog)s myfile.7z --output ./extracted
  %(prog)s myfile.7z --list
  %(prog)s *.7z
  %(prog)s myfile.7z --password secret
""",
    )
    parser.add_argument(
        "archives",
        nargs="+",
        help="One or more .7z files (glob patterns supported)",
    )
    parser.add_argument(
        "-o", "--output",
        default=None,
        help="Output directory (default: folder named after the archive)",
    )
    parser.add_argument(
        "-l", "--list",
        action="store_true",
        dest="list_only",
        help="List archive contents without extracting",
    )
    parser.add_argument(
        "-p", "--password",
        default=None,
        help="Password for encrypted archives",
    )

    args = parser.parse_args()
    archives = resolve_archives(args.archives)

    if not archives:
        print("Error: No .7z files found.")
        sys.exit(1)

    for archive in archives:
        print(f"\n{'='*60}")
        print(f"  Archive: {os.path.basename(archive)}")
        print(f"  Size:    {os.path.getsize(archive):,} bytes")
        print(f"{'='*60}")

        try:
            if args.list_only:
                list_archive(archive, password=args.password)
            else:
                out = extract_archive(archive, args.output, password=args.password)
                print(f"  Extracted to: {os.path.abspath(out)}")
                # Show summary of extracted items
                count = sum(len(files) for _, _, files in os.walk(out))
                print(f"  Files extracted: {count}")
        except py7zr.Bad7zFile as e:
            print(f"  Error: Invalid or corrupted archive - {e}")
        except py7zr.PasswordRequired:
            print(f"  Error: Archive is password-protected. Use --password <pw>")
        except Exception as e:
            print(f"  Error: {e}")

    print("\nDone.")


if __name__ == "__main__":
    main()
