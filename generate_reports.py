#!/usr/bin/env python3
"""
HIV Sustainability Report Generator - COMPLETE VERSION
Generates 15+ charts per country with ML predictions
"""

import sys
import argparse
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from report_builder import ReportBuilder


def main():
    """Main execution function"""
    
    home_dir = str(Path.home())
    
    parser = argparse.ArgumentParser(
        description='Generate HIV Sustainability Reports with ML Predictions',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python generate_reports.py --country KEN
  python generate_reports.py --country KEN UGA TZA
  python generate_reports.py --all
        """
    )
    
    parser.add_argument('--country', '-c', nargs='+',
                       help='Country code(s) (e.g., KEN ZAF UGA)')
    parser.add_argument('--all', '-a', action='store_true',
                       help='Generate for all countries')
    parser.add_argument('--data', '-d', default=None,
                       help='Data directory')
    parser.add_argument('--output', '-o', default=None,
                       help=f'Output directory (default: {home_dir}/hiv_reports_output)')
    parser.add_argument('--list', '-l', action='store_true',
                       help='List all countries')
    
    args = parser.parse_args()
    
    # Set defaults
    if args.data is None:
        possible_dirs = ['.', './data', '../data', '/mnt/user-data/uploads']
        for d in possible_dirs:
            if os.path.exists(d) and any(Path(d).glob('*.xlsx')):
                args.data = d
                break
        if args.data is None:
            args.data = '.'
    
    if args.output is None:
        args.output = os.path.join(home_dir, 'hiv_reports_output')
    
    if not args.all and not args.country and not args.list:
        parser.print_help()
        print("\n❌ Error: Specify --country, --all, or --list")
        sys.exit(1)
    
    print("\n" + "="*80)
    print("🚀 HIV SUSTAINABILITY REPORT GENERATOR - ML ENHANCED")
    print("="*80)
    print(f"📂 Data directory: {args.data}")
    print(f"📁 Output directory: {args.output}")
    print("="*80)
    
    try:
        builder = ReportBuilder(args.data, args.output)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Troubleshooting:")
        print(f"  1. Check data files in: {args.data}")
        print(f"  2. Check write permissions: {args.output}")
        print("  3. Use --data to specify data directory")
        sys.exit(1)
    
    if args.list:
        print("\n📋 Available countries:")
        print("-" * 80)
        countries = builder.loader.get_all_countries()
        
        from collections import defaultdict
        by_region = defaultdict(list)
        for country in countries:
            by_region[country['region']].append(country)
        
        for region in sorted(by_region.keys()):
            print(f"\n🌍 {region}:")
            for country in sorted(by_region[region], key=lambda x: x['name']):
                print(f"   {country['code']:4s} - {country['name']}")
        
        print(f"\n📊 Total: {len(countries)} countries")
        print("="*80)
        sys.exit(0)
    
    try:
        if args.all:
            builder.build_all_reports()
        else:
            builder.build_all_reports(country_list=args.country)
    except KeyboardInterrupt:
        print("\n\n⚠️  Generation interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    print("\n" + "="*80)
    print("✅ GENERATION COMPLETE!")
    print("="*80 + "\n")


if __name__ == '__main__':
    main()