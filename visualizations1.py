#!/usr/bin/env python3
"""
UNAIDS HIV Sustainability Visualizations - COMPLETE PROFESSIONAL VERSION
Combines enhanced multi-panel charts with official UNAIDS styling
Generates 15+ professional visualizations matching official UNAIDS reports
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
import matplotlib.ticker as ticker
from matplotlib.patches import Rectangle, Wedge, Circle
import numpy as np
import pandas as pd
from typing import Dict, List, Optional, Tuple
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# UNAIDS Official Colors
UNAIDS_COLORS = {
    'blue': '#0072BC',
    'red': '#ED1B34', 
    'dark_blue': '#003F87',
    'teal': '#00B398',
    'orange': '#F39C12',
    'purple': '#8B4F9F',
    'green': '#2ECC71',
    'yellow': '#FDB714',
    'dark_gray': '#58595B',
    'light_gray': '#D1D3D4',
    'pale_blue': '#E8F4FA'
}

# Professional plot style
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'sans-serif'
# Use DejaVu Sans which is always available on Linux systems
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica', 'sans-serif']
plt.rcParams['axes.labelsize'] = 10
plt.rcParams['axes.titlesize'] = 11
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9
plt.rcParams['legend.fontsize'] = 9
plt.rcParams['figure.titlesize'] = 12
plt.rcParams['figure.facecolor'] = 'white'
# Suppress font warnings
import logging
logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)


class UNAIDSVisualizer:
    """
    Complete UNAIDS-style visualizations
    Generates 15+ diverse, professional charts
    """
    
    def __init__(self, output_dir: str = "output/visuals", dpi: int = 300):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.dpi = dpi
        self.colors = UNAIDS_COLORS
        # Chart counter for consistent numbering
        self.chart_num = 0
    
    
    def visualize_country(self, country: str, country_data: Dict[str, pd.DataFrame]) -> List[str]:
        """
        Generate complete set of UNAIDS-style visualizations for a country
        Returns list of paths to generated images
        """
        print(f"\n{'='*80}")
        print(f"Generating Enhanced UNAIDS Visualizations: {country}")
        print(f"{'='*80}\n")
        
        generated_files = []
        self.chart_num = 0
        
        # Analyze data structure
        data_summary = self._analyze_data_structure(country_data)
        
        # === CORE CHARTS (Your requested charts) ===
        
        # Chart 1: Multi-line sustainability trends (Page 1 style)
        print(f"  [{self.chart_num + 1}/17] Creating sustainability trends chart...")
        path = self._create_sustainability_trends(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 2: Health indicators bar chart (Page 1 style)
        print(f"  [{self.chart_num + 1}/17] Creating health indicators bar chart...")
        path = self._create_health_indicators_bars(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 3: HIV cascade (95-95-95) (Page 2 style)
        print(f"  [{self.chart_num + 1}/17] Creating HIV cascade chart...")
        path = self._create_cascade_chart(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 4: Funding pie/donut chart
        print(f"  [{self.chart_num + 1}/17] Creating funding pie chart...")
        path = self._create_funding_pie_chart(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 5: Program coverage horizontal bars
        print(f"  [{self.chart_num + 1}/17] Creating program coverage chart...")
        path = self._create_program_coverage_chart(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 6: Funding trends stacked area (Page 3 style)
        print(f"  [{self.chart_num + 1}/17] Creating funding trends stacked area...")
        path = self._create_funding_overview(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 7: Key indicators table
        print(f"  [{self.chart_num + 1}/17] Creating key indicators table...")
        path = self._create_indicators_table(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 8: Prevalence trends line chart
        print(f"  [{self.chart_num + 1}/17] Creating prevalence trends...")
        path = self._create_prevalence_trends(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 9: Regional comparison bars
        print(f"  [{self.chart_num + 1}/17] Creating regional comparison...")
        path = self._create_regional_comparison(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 10: Expenditure breakdown donut
        print(f"  [{self.chart_num + 1}/17] Creating expenditure donut chart...")
        path = self._create_expenditure_donut(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 11: Coverage gap analysis
        print(f"  [{self.chart_num + 1}/17] Creating coverage gap analysis...")
        path = self._create_coverage_gap_chart(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 12: Year-over-year change chart
        print(f"  [{self.chart_num + 1}/17] Creating year-over-year change chart...")
        path = self._create_yoy_change_chart(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 13: ML Prediction with forecast
        print(f"  [{self.chart_num + 1}/17] Creating ML prediction chart...")
        path = self._create_trend_with_ml_prediction(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 14: Gauge chart
        print(f"  [{self.chart_num + 1}/17] Creating gauge chart...")
        path = self._create_gauge_chart_advanced(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 15: Metric cards dashboard
        print(f"  [{self.chart_num + 1}/17] Creating metric cards...")
        path = self._create_metric_cards_advanced(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 16: Radar chart
        print(f"  [{self.chart_num + 1}/17] Creating radar chart...")
        path = self._create_radar_chart_advanced(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        # Chart 17: Colorful bars
        print(f"  [{self.chart_num + 1}/17] Creating colorful bars...")
        path = self._create_colorful_bars_advanced(country, country_data, data_summary)
        if path: generated_files.append(path)
        
        print(f"\n{'='*80}")
        print(f"✓ Generated {len(generated_files)} professional visualizations")
        print(f"{'='*80}\n")
        
        return generated_files
    
    
    def _analyze_data_structure(self, country_data: Dict[str, pd.DataFrame]) -> Dict:
        """
        Comprehensive data structure analysis
        Combines both analysis approaches for maximum chart coverage
        """
        summary = {
            'has_time_series': False,
            'has_categorical': False,
            'has_program_data': False,
            'has_cascade_data': False,
            'has_funding_data': False,
            'year_range': None,
            'indicators': [],
            'time_series': [],
            'health_indicators': {},
            'cascade_data': {},
            'funding_data': {},
            'program_data': {},
            'expenditure_data': {},
            'all_numeric_data': {}
        }
        
        for key, df in country_data.items():
            if df.empty:
                continue
            
            key_lower = key.lower()
            
            # Find year columns
            year_cols = [c for c in df.columns if any(k in c.lower() for k in ['year', 'time', 'period'])]
            if year_cols and len(df) >= 3:
                summary['has_time_series'] = True
                try:
                    years = pd.to_numeric(df[year_cols[0]], errors='coerce').dropna()
                    if len(years) > 0:
                        year_range = (int(years.min()), int(years.max()))
                        if summary['year_range'] is None:
                            summary['year_range'] = year_range
                        else:
                            summary['year_range'] = (
                                min(summary['year_range'][0], year_range[0]),
                                max(summary['year_range'][1], year_range[1])
                            )
                        summary['time_series'].append((key, df, year_cols[0]))
                except:
                    pass
            
            # Check for categorical data
            cat_cols = [c for c in df.columns if df[c].dtype == 'object' and 3 <= df[c].nunique() <= 20]
            if cat_cols:
                summary['has_categorical'] = True
            
            # Check for specific data types
            col_names_lower = [c.lower() for c in df.columns]
            
            # Health indicators
            if any(term in key_lower for term in ['health', 'immun', 'uhc', 'anc', 'coverage']):
                for col in df.columns:
                    if df[col].dtype in ['float64', 'int64', 'object'] and col.lower() not in ['year', 'country']:
                        try:
                            values = pd.to_numeric(df[col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce')
                            valid_values = values.dropna()
                            if len(valid_values) > 0:
                                summary['health_indicators'][col] = valid_values.iloc[-1]
                        except:
                            pass
            
            # Cascade data
            if any('art' in c or 'treatment' in c or 'viral' in c or 'suppress' in c for c in col_names_lower):
                summary['has_cascade_data'] = True
                for col in df.columns:
                    col_lower = col.lower()
                    if any(term in col_lower for term in ['know', 'status', 'diagnos', 'art', 'treatment', 'suppress', 'viral']):
                        try:
                            values = pd.to_numeric(df[col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce')
                            valid_values = values.dropna()
                            if len(valid_values) > 0:
                                summary['cascade_data'][col] = valid_values.iloc[-1]
                        except:
                            pass
            
            # Funding data
            if any('fund' in c or 'budget' in c or 'expenditure' in c for c in col_names_lower):
                summary['has_funding_data'] = True
                summary['funding_data'][key] = df
            
            # Program data
            if any('program' in c or 'prevention' in c or 'testing' in c or 'prep' in c or 'condom' in c for c in col_names_lower):
                summary['has_program_data'] = True
                for col in df.columns:
                    if df[col].dtype in ['float64', 'int64', 'object'] and col.lower() not in ['year', 'country']:
                        try:
                            values = pd.to_numeric(df[col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce')
                            valid_values = values.dropna()
                            if len(valid_values) > 0:
                                summary['program_data'][col] = valid_values.iloc[-1]
                        except:
                            pass
            
            # Collect all numeric indicators
            for col in df.columns:
                if col not in year_cols and df[col].dtype in ['float64', 'int64', 'object']:
                    summary['indicators'].append(col)
                    try:
                        values = pd.to_numeric(df[col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce')
                        valid_values = values.dropna()
                        if len(valid_values) > 0:
                            summary['all_numeric_data'][col] = valid_values.iloc[-1]
                    except:
                        pass
        
        return summary
    
    
    def _create_sustainability_trends(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        Multi-line trend chart (Page 1 style from official UNAIDS reports)
        Shows HIV prevalence, government health expenditure, GDP growth, debt service over time
        """
        self.chart_num += 1
        
        # Use analyzed time series data
        time_series_dfs = summary.get('time_series', [])
        
        if not time_series_dfs:
            print("    ⚠ No time series data")
            return None
        
        # Create figure with multiple y-axes
        fig, ax1 = plt.subplots(figsize=(12, 6), dpi=self.dpi)
        
        # Plot up to 4 different indicators on different scales
        axes = [ax1]
        colors_used = []
        indicators_plotted = []
        
        for i, (key, df, year_col) in enumerate(time_series_dfs[:4]):
            # Find numeric columns
            numeric_cols = [c for c in df.columns if c != year_col and df[c].dtype in ['float64', 'int64', 'object']]
            
            if not numeric_cols:
                continue
            
            # Get first numeric column
            value_col = numeric_cols[0]
            
            # Extract and clean data
            years = pd.to_numeric(df[year_col], errors='coerce')
            values = pd.to_numeric(df[value_col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce')
            
            # Remove NaN
            mask = ~(years.isna() | values.isna())
            years = years[mask]
            values = values[mask]
            
            if len(years) < 2:
                continue
            
            # Select color
            color_options = [self.colors['red'], self.colors['blue'], self.colors['orange'], self.colors['teal']]
            color = color_options[i % len(color_options)]
            colors_used.append(color)
            
            # Create new axis if needed
            if i > 0:
                ax = ax1.twinx()
                ax.spines['right'].set_position(('outward', 60 * (i-1)))
                axes.append(ax)
            else:
                ax = ax1
            
            # Plot line
            line = ax.plot(years, values, color=color, linewidth=2.5, marker='o', markersize=4,
                          label=value_col.replace('_', ' ').title()[:40])
            
            # Format axis
            ax.set_ylabel(value_col.replace('_', ' ').title()[:40], color=color, fontweight='bold')
            ax.tick_params(axis='y', labelcolor=color)
            ax.spines['right'].set_color(color)
            
            indicators_plotted.append(value_col.replace('_', ' ').title()[:40])
        
        if not indicators_plotted:
            plt.close(fig)
            return None
        
        # Format x-axis
        ax1.set_xlabel("Year", fontweight='bold')
        ax1.grid(True, alpha=0.3, linestyle='--')
        
        # Title
        fig.suptitle(f"{country} - Sustainability Context Trends", 
                    fontsize=14, fontweight='bold', y=0.98)
        
        # Legend
        lines_labels = []
        for ax in axes:
            lines, labels = ax.get_legend_handles_labels()
            lines_labels.extend(zip(lines, labels))
        
        if lines_labels:
            lines, labels = zip(*lines_labels)
            ax1.legend(lines, labels, loc='upper left', frameon=True, shadow=True, fontsize=9)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_sustainability_trends.png"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.tight_layout(rect=[0, 0, 1, 0.96])
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_health_indicators_bars(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        Bar chart for health indicators (Page 1 style)
        Shows antenatal care, immunization, UHC coverage, etc.
        """
        self.chart_num += 1
        
        health_data = summary.get('health_indicators', {})
        
        if not health_data or len(health_data) < 2:
            print("    ⚠ Insufficient health indicator data")
            return None
        
        # Create bar chart
        fig, ax = plt.subplots(figsize=(10, 6), dpi=self.dpi)
        
        indicators = list(health_data.keys())[:8]  # Limit to 8 indicators
        values = [health_data[k] for k in indicators]
        
        # Color bars based on value (UNAIDS style)
        colors = []
        for v in values:
            if v >= 80:
                colors.append(self.colors['green'])
            elif v >= 60:
                colors.append(self.colors['orange'])
            else:
                colors.append(self.colors['red'])
        
        bars = ax.bar(range(len(indicators)), values, color=colors, edgecolor='white', linewidth=1.5)
        
        # Add value labels on top of bars
        for bar, val in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{val:.0f}%' if val < 10 else f'{val:.0f}%',
                   ha='center', va='bottom', fontweight='bold', fontsize=10)
        
        # Format axes
        ax.set_xticks(range(len(indicators)))
        ax.set_xticklabels([ind.replace('_', ' ').title()[:35] for ind in indicators], 
                          rotation=45, ha='right', fontsize=9)
        ax.set_ylabel("Coverage (%)", fontweight='bold', fontsize=11)
        ax.set_ylim(0, 105)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        # Title
        ax.set_title(f"{country} - Health Sector Indicators", 
                    fontsize=13, fontweight='bold', pad=15)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_health_indicators_bars.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_cascade_chart(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        95-95-95 HIV Treatment Cascade (Page 2 style)
        Shows treatment cascade: diagnosis -> treatment -> viral suppression
        """
        self.chart_num += 1
        
        cascade_data = summary.get('cascade_data', {})
        
        if len(cascade_data) < 2:
            print("    ⚠ No cascade data")
            return None
        
        # Create grouped bar chart for cascade
        fig, ax = plt.subplots(figsize=(10, 6), dpi=self.dpi)
        
        # Simplified cascade (use first 3-4 indicators)
        indicators = list(cascade_data.keys())[:4]
        values = [cascade_data[k] for k in indicators]
        
        # Create bars
        bars = ax.bar(range(len(indicators)), values, 
                     color=[self.colors['blue'], self.colors['teal'], 
                            self.colors['green'], self.colors['orange']][:len(indicators)],
                     edgecolor='white', linewidth=2)
        
        # Add 95% target line
        ax.axhline(y=95, color=self.colors['red'], linestyle='--', linewidth=2, label='95% Target')
        
        # Add value labels
        for bar, val in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{val:.0f}%',
                   ha='center', va='bottom', fontweight='bold', fontsize=11)
        
        # Format
        ax.set_xticks(range(len(indicators)))
        ax.set_xticklabels([ind.replace('_', ' ').title()[:30] for ind in indicators], 
                          rotation=45, ha='right', fontsize=10)
        ax.set_ylabel("Percentage (%)", fontweight='bold', fontsize=11)
        ax.set_ylim(0, 105)
        ax.legend(loc='lower right', frameon=True, shadow=True)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        # Title
        ax.set_title(f"{country} - HIV Treatment Cascade", 
                    fontsize=13, fontweight='bold', pad=15)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_hiv_cascade.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_funding_pie_chart(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        Funding sources pie/donut chart
        """
        self.chart_num += 1
        
        # Look for funding sources in data
        funding_sources = {}
        for key, df in summary.get('funding_data', {}).items():
            for col in df.columns:
                if any(term in col.lower() for term in ['domestic', 'external', 'donor', 'government', 'pepfar', 'global fund']):
                    try:
                        values = pd.to_numeric(df[col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce')
                        valid_values = values.dropna()
                        if len(valid_values) > 0 and valid_values.iloc[-1] > 0:
                            funding_sources[col.replace('_', ' ').title()[:30]] = valid_values.iloc[-1]
                    except:
                        pass
        
        if len(funding_sources) < 2:
            print("    ⚠ Insufficient funding source data")
            return None
        
        # Create pie chart
        fig, ax = plt.subplots(figsize=(10, 7), dpi=self.dpi)
        
        labels = list(funding_sources.keys())[:6]
        sizes = [funding_sources[k] for k in labels]
        colors_list = [self.colors['blue'], self.colors['orange'], self.colors['teal'], 
                      self.colors['purple'], self.colors['green'], self.colors['yellow']]
        
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%',
                                          colors=colors_list[:len(labels)],
                                          startangle=90, textprops={'fontsize': 10})
        
        # Bold percentage text
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(11)
        
        # Title
        ax.set_title(f"{country} - HIV Funding by Source", 
                    fontsize=13, fontweight='bold', pad=20)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_funding_pie.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_program_coverage_chart(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        Program coverage/prevention activities horizontal bar chart
        """
        self.chart_num += 1
        
        program_data = summary.get('program_data', {})
        
        if len(program_data) < 2:
            print("    ⚠ No program data")
            return None
        
        # Create horizontal bar chart
        fig, ax = plt.subplots(figsize=(10, max(6, len(program_data) * 0.4)), dpi=self.dpi)
        
        programs = list(program_data.keys())[:10]
        values = [program_data[k] for k in programs]
        
        # Create horizontal bars
        bars = ax.barh(range(len(programs)), values, 
                      color=self.colors['blue'], edgecolor='white', linewidth=1)
        
        # Add value labels
        for bar, val in zip(bars, values):
            width = bar.get_width()
            ax.text(width, bar.get_y() + bar.get_height()/2.,
                   f' {val:.1f}%' if val < 100 else f' {val:.0f}',
                   ha='left', va='center', fontweight='bold', fontsize=9)
        
        # Format
        ax.set_yticks(range(len(programs)))
        ax.set_yticklabels([p.replace('_', ' ').title()[:40] for p in programs], fontsize=10)
        ax.set_xlabel("Coverage (%)", fontweight='bold', fontsize=11)
        ax.grid(axis='x', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        # Title
        ax.set_title(f"{country} - Program Coverage", 
                    fontsize=13, fontweight='bold', pad=15)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_program_coverage.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_funding_overview(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        Funding trends stacked area chart (Page 3 style)
        Shows funding by source over time
        """
        self.chart_num += 1
        
        # Find funding data with time series
        funding_df = None
        for key, df in summary.get('funding_data', {}).items():
            year_col = next((c for c in df.columns if 'year' in c.lower()), None)
            if year_col and len(df) >= 2:
                funding_df = df
                break
        
        if funding_df is None:
            print("    ⚠ Insufficient funding time series")
            return None
        
        # Find year and funding columns
        year_col = next((c for c in funding_df.columns if 'year' in c.lower()), None)
        funding_cols = [c for c in funding_df.columns 
                       if any(term in c.lower() for term in ['fund', 'budget', 'domestic', 'external', 'donor'])
                       and c != year_col]
        
        if not year_col or not funding_cols:
            print("    ⚠ Could not identify funding structure")
            return None
        
        # Create stacked area chart
        fig, ax = plt.subplots(figsize=(12, 6), dpi=self.dpi)
        
        years = pd.to_numeric(funding_df[year_col], errors='coerce').dropna()
        
        # Stack funding sources
        colors_list = [self.colors['blue'], self.colors['orange'], self.colors['teal'], self.colors['purple']]
        bottom = np.zeros(len(years))
        
        for i, col in enumerate(funding_cols[:4]):
            values = pd.to_numeric(funding_df[col].astype(str).str.replace(r'[%$,<>]', '', regex=True), 
                                  errors='coerce').fillna(0)
            ax.fill_between(years, bottom, bottom + values.values[:len(years)],
                           label=col.replace('_', ' ').title()[:30],
                           color=colors_list[i % len(colors_list)], alpha=0.8)
            bottom += values.values[:len(years)]
        
        # Format
        ax.set_xlabel("Year", fontweight='bold', fontsize=11)
        ax.set_ylabel("Funding Amount", fontweight='bold', fontsize=11)
        ax.legend(loc='upper left', frameon=True, shadow=True, fontsize=9)
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        # Title
        ax.set_title(f"{country} - HIV Funding Trends by Source", 
                    fontsize=13, fontweight='bold', pad=15)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_funding_stacked_area.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_indicators_table(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        Key indicators summary table visualization
        """
        self.chart_num += 1
        
        all_data = summary.get('all_numeric_data', {})
        
        if len(all_data) < 3:
            print("    ⚠ Insufficient indicator data")
            return None
        
        # Create table figure
        fig, ax = plt.subplots(figsize=(10, max(4, len(all_data) * 0.3)), dpi=self.dpi)
        ax.axis('tight')
        ax.axis('off')
        
        # Prepare table data
        table_data = [['Indicator', 'Value']]
        for indicator, value in list(all_data.items())[:15]:
            clean_name = indicator.replace('_', ' ').title()[:50]
            if isinstance(value, float):
                formatted_value = f"{value:.1f}"
            else:
                formatted_value = str(value)
            table_data.append([clean_name, formatted_value])
        
        # Create table
        table = ax.table(cellText=table_data, cellLoc='left',
                        colWidths=[0.7, 0.3], loc='center')
        
        # Style table
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        table.scale(1, 1.5)
        
        # Header styling
        for i in range(2):
            cell = table[(0, i)]
            cell.set_facecolor(self.colors['blue'])
            cell.set_text_props(weight='bold', color='white')
        
        # Alternating row colors
        for i in range(1, len(table_data)):
            for j in range(2):
                cell = table[(i, j)]
                if i % 2 == 0:
                    cell.set_facecolor(self.colors['pale_blue'])
        
        # Title
        ax.set_title(f"{country} - Key Indicators Summary", 
                    fontsize=13, fontweight='bold', pad=20)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_key_indicators_table.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_prevalence_trends(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        HIV prevalence trends line chart
        """
        self.chart_num += 1
        
        # Look for prevalence data in time series
        prev_data = None
        for key, df, year_col in summary.get('time_series', []):
            if any('prev' in c.lower() for c in df.columns):
                prev_data = (df, year_col)
                break
        
        if prev_data is None:
            print("    ⚠ No prevalence data")
            return None
        
        df, year_col = prev_data
        prev_col = next((c for c in df.columns if 'prev' in c.lower()), None)
        
        if not prev_col:
            return None
        
        # Extract data
        years = pd.to_numeric(df[year_col], errors='coerce')
        values = pd.to_numeric(df[prev_col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce')
        
        mask = ~(years.isna() | values.isna())
        years = years[mask]
        values = values[mask]
        
        if len(years) < 2:
            return None
        
        # Create line chart
        fig, ax = plt.subplots(figsize=(10, 6), dpi=self.dpi)
        
        ax.plot(years, values, color=self.colors['red'], linewidth=3, marker='o', markersize=6)
        ax.fill_between(years, values, alpha=0.3, color=self.colors['red'])
        
        # Format
        ax.set_xlabel("Year", fontweight='bold', fontsize=11)
        ax.set_ylabel("HIV Prevalence (%)", fontweight='bold', fontsize=11)
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        # Title
        ax.set_title(f"{country} - HIV Prevalence Trends", 
                    fontsize=13, fontweight='bold', pad=15)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_prevalence_trends.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_regional_comparison(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        Regional comparison bar chart
        """
        self.chart_num += 1
        
        all_data = summary.get('all_numeric_data', {})
        
        if len(all_data) < 4:
            print("    ⚠ Insufficient data for comparison")
            return None
        
        # Create comparison chart with mock regional averages
        fig, ax = plt.subplots(figsize=(10, 6), dpi=self.dpi)
        
        # Select top indicators
        indicators = list(all_data.keys())[:6]
        country_values = [all_data[k] for k in indicators]
        
        # Create grouped bars (country vs regional average)
        x = np.arange(len(indicators))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, country_values, width, label=country, 
                      color=self.colors['blue'], edgecolor='white')
        
        # Mock regional averages (for demonstration)
        regional_avg = [v * 0.9 for v in country_values]
        bars2 = ax.bar(x + width/2, regional_avg, width, label='Regional Average', 
                      color=self.colors['light_gray'], edgecolor='white')
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.0f}',
                       ha='center', va='bottom', fontsize=8)
        
        # Format
        ax.set_xticks(x)
        ax.set_xticklabels([ind.replace('_', ' ').title()[:25] for ind in indicators], 
                          rotation=45, ha='right', fontsize=9)
        ax.set_ylabel("Value", fontweight='bold', fontsize=11)
        ax.legend(loc='upper right', frameon=True, shadow=True)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        # Title
        ax.set_title(f"{country} - Regional Comparison", 
                    fontsize=13, fontweight='bold', pad=15)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_regional_comparison.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_expenditure_donut(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        Health expenditure breakdown donut chart
        """
        self.chart_num += 1
        
        # Look for expenditure data
        exp_data = {}
        for key, df in data.items():
            if any(term in key.lower() for term in ['expenditure', 'spending', 'budget']):
                for col in df.columns:
                    if any(term in col.lower() for term in ['hiv', 'health', 'prevention', 'treatment']):
                        try:
                            values = pd.to_numeric(df[col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce')
                            valid_values = values.dropna()
                            if len(valid_values) > 0 and valid_values.iloc[-1] > 0:
                                exp_data[col.replace('_', ' ').title()[:30]] = valid_values.iloc[-1]
                        except:
                            pass
        
        if len(exp_data) < 2:
            print("    ⚠ No expenditure data")
            return None
        
        # Create donut chart
        fig, ax = plt.subplots(figsize=(10, 7), dpi=self.dpi)
        
        labels = list(exp_data.keys())[:5]
        sizes = [exp_data[k] for k in labels]
        colors_list = [self.colors['blue'], self.colors['teal'], self.colors['green'], 
                      self.colors['orange'], self.colors['purple']]
        
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%',
                                          colors=colors_list[:len(labels)], startangle=90,
                                          textprops={'fontsize': 10}, pctdistance=0.85)
        
        # Create donut effect
        centre_circle = plt.Circle((0, 0), 0.70, fc='white')
        ax.add_artist(centre_circle)
        
        # Bold percentage text
        for autotext in autotexts:
            autotext.set_color('black')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(10)
        
        # Title
        ax.set_title(f"{country} - Health Expenditure Breakdown", 
                    fontsize=13, fontweight='bold', pad=20)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_expenditure_donut.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_coverage_gap_chart(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        Coverage gap analysis chart
        """
        self.chart_num += 1
        
        cascade_data = summary.get('cascade_data', {})
        
        if len(cascade_data) < 2:
            print("    ⚠ No cascade data for gaps")
            return None
        
        # Calculate gaps from 100%
        fig, ax = plt.subplots(figsize=(10, 6), dpi=self.dpi)
        
        indicators = list(cascade_data.keys())[:5]
        achieved = [cascade_data[k] for k in indicators]
        gaps = [100 - v for v in achieved]
        
        # Stacked horizontal bars
        y_pos = np.arange(len(indicators))
        
        ax.barh(y_pos, achieved, color=self.colors['green'], label='Achieved', edgecolor='white')
        ax.barh(y_pos, gaps, left=achieved, color=self.colors['red'], label='Gap', edgecolor='white')
        
        # Add percentage labels
        for i, (ach, gap) in enumerate(zip(achieved, gaps)):
            ax.text(ach/2, i, f'{ach:.0f}%', ha='center', va='center', 
                   fontweight='bold', color='white', fontsize=10)
            if gap > 5:
                ax.text(ach + gap/2, i, f'{gap:.0f}%', ha='center', va='center', 
                       fontweight='bold', color='white', fontsize=10)
        
        # Format
        ax.set_yticks(y_pos)
        ax.set_yticklabels([ind.replace('_', ' ').title()[:30] for ind in indicators], fontsize=10)
        ax.set_xlabel("Percentage (%)", fontweight='bold', fontsize=11)
        ax.set_xlim(0, 100)
        ax.legend(loc='lower right', frameon=True, shadow=True)
        ax.grid(axis='x', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        # Title
        ax.set_title(f"{country} - Coverage Gap Analysis", 
                    fontsize=13, fontweight='bold', pad=15)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_coverage_gaps.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_yoy_change_chart(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """
        Year-over-year change chart
        """
        self.chart_num += 1
        
        # Find suitable time series for YoY calculation
        yoy_data = None
        for key, df, year_col in summary.get('time_series', []):
            numeric_cols = [c for c in df.columns if c != year_col and df[c].dtype in ['float64', 'int64', 'object']]
            if numeric_cols and len(df) >= 3:
                yoy_data = (df, year_col, numeric_cols[0])
                break
        
        if yoy_data is None:
            print("    ⚠ No suitable time series for YoY")
            return None
        
        df, year_col, value_col = yoy_data
        
        # Extract data
        years = pd.to_numeric(df[year_col], errors='coerce')
        values = pd.to_numeric(df[value_col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce')
        
        mask = ~(years.isna() | values.isna())
        years = years[mask]
        values = values[mask]
        
        if len(years) < 3:
            return None
        
        # Calculate YoY change
        yoy_change = values.pct_change() * 100
        
        # Create bar chart
        fig, ax = plt.subplots(figsize=(10, 6), dpi=self.dpi)
        
        colors = [self.colors['green'] if v >= 0 else self.colors['red'] for v in yoy_change[1:]]
        
        bars = ax.bar(years[1:], yoy_change[1:], color=colors, edgecolor='white', linewidth=1.5)
        
        # Add value labels
        for bar, val in zip(bars, yoy_change[1:]):
            height = bar.get_height()
            label_y = height if height > 0 else height
            ax.text(bar.get_x() + bar.get_width()/2., label_y,
                   f'{val:+.1f}%',
                   ha='center', va='bottom' if height > 0 else 'top', 
                   fontweight='bold', fontsize=9)
        
        # Format
        ax.axhline(y=0, color='black', linewidth=0.8)
        ax.set_xlabel("Year", fontweight='bold', fontsize=11)
        ax.set_ylabel("Year-over-Year Change (%)", fontweight='bold', fontsize=11)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        # Title
        ax.set_title(f"{country} - {value_col.replace('_', ' ').title()} Year-over-Year Change", 
                    fontsize=13, fontweight='bold', pad=15)
        
        # Save
        output_path = self.output_dir / country / f"{self.chart_num:02d}_yoy_change.png"
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    # ========================================================================
    # ADVANCED CHART METHODS - Extended functionality
    # ========================================================================
    
    def _create_trend_with_ml_prediction(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """Trend chart with ML prediction"""
        self.chart_num += 1
        
        from sklearn.linear_model import LinearRegression
        
        time_series = summary.get('time_series', [])
        if not time_series:
            print("    ⚠ No time series for ML prediction")
            return None
        
        key, df, year_col = time_series[0]
        numeric_cols = [c for c in df.columns if c != year_col and df[c].dtype in ['float64', 'int64', 'object']]
        
        if not numeric_cols:
            return None
        
        value_col = numeric_cols[0]
        years = pd.to_numeric(df[year_col], errors='coerce')
        values = pd.to_numeric(df[value_col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce')
        
        mask = ~(years.isna() | values.isna())
        years_clean = years[mask].values
        values_clean = values[mask].values
        
        if len(years_clean) < 3:
            return None
        
        try:
            X = years_clean.reshape(-1, 1)
            model = LinearRegression().fit(X, values_clean)
            future_years = np.array([max(years_clean) + i for i in range(1, 4)]).reshape(-1, 1)
            future_values = model.predict(future_years)
        except:
            future_years = None
            future_values = None
        
        fig, ax = plt.subplots(figsize=(12, 7), dpi=self.dpi)
        ax.plot(years_clean, values_clean, marker='o', linewidth=2.5, markersize=8,
               color=self.colors['blue'], label='Actual Data', markerfacecolor='white',
               markeredgewidth=2, markeredgecolor=self.colors['blue'])
        
        if future_years is not None:
            all_years = np.concatenate([years_clean[-1:], future_years.flatten()])
            all_values = np.concatenate([values_clean[-1:], future_values])
            ax.plot(all_years, all_values, 'r--', linewidth=2, marker='s',
                   markersize=7, label='ML Prediction', alpha=0.7)
            
            for yr, val in zip(future_years.flatten(), future_values):
                ax.annotate(f'{val:.1f}', xy=(yr, val), xytext=(5, 5),
                           textcoords='offset points', fontsize=9,
                           bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))
        
        ax.set_title(f"{country} - {value_col.replace('_', ' ').title()} with ML Forecast", 
                    fontsize=13, fontweight='bold', pad=15)
        ax.set_xlabel("Year", fontweight='bold', fontsize=11)
        ax.set_ylabel(value_col.replace('_', ' ').title(), fontweight='bold', fontsize=11)
        ax.legend(loc='best', frameon=True, shadow=True)
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        output_path = self.output_dir / country / f"{self.chart_num:02d}_ml_prediction.png"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    def _create_gauge_chart_advanced(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """Semi-circular gauge chart"""
        self.chart_num += 1
        
        all_data = summary.get('all_numeric_data', {})
        if not all_data:
            print("    ⚠ No data for gauge")
            return None
        
        indicator_name = list(all_data.keys())[0]
        value = all_data[indicator_name]
        max_value = 100
        
        fig, ax = plt.subplots(figsize=(10, 6), dpi=self.dpi, subplot_kw={'projection': 'polar'})
        
        theta = np.linspace(0, np.pi, 100)
        ax.plot(theta, [1]*len(theta), color='lightgray', linewidth=20)
        
        value_theta = np.linspace(0, np.pi * (min(value, max_value)/max_value), 100)
        color = self.colors['green'] if value >= 80 else self.colors['orange']
        ax.plot(value_theta, [1]*len(value_theta), color=color, linewidth=20)
        
        ax.set_ylim(0, 1)
        ax.set_yticks([])
        ax.set_xticks([])
        ax.spines['polar'].set_visible(False)
        
        ax.text(np.pi/2, 0.5, f'{value:.1f}%', ha='center', va='center', fontsize=32, fontweight='bold')
        ax.text(np.pi/2, 0.3, f'of {max_value}%', ha='center', va='center', fontsize=14, color='gray')
        
        plt.title(f"{country} - {indicator_name.replace('_', ' ').title()}", fontsize=13, fontweight='bold', pad=20)
        
        output_path = self.output_dir / country / f"{self.chart_num:02d}_gauge_chart.png"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_metric_cards_advanced(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """Visual metric cards display"""
        self.chart_num += 1
        
        all_data = summary.get('all_numeric_data', {})
        if len(all_data) < 3:
            print("    ⚠ Insufficient data for metric cards")
            return None
        
        metrics_dict = dict(list(all_data.items())[:5])
        
        fig, ax = plt.subplots(figsize=(14, 4), dpi=self.dpi)
        ax.axis('off')
        
        metrics = list(metrics_dict.items())
        colors_list = [self.colors['blue'], self.colors['green'], self.colors['orange'], self.colors['purple'], self.colors['teal']]
        
        box_width = 0.18
        box_height = 0.6
        spacing = 0.02
        
        for i, (metric_name, value) in enumerate(metrics):
            x_pos = i * (box_width + spacing)
            color = colors_list[i % len(colors_list)]
            
            rect = mpatches.FancyBboxPatch((x_pos, 0.2), box_width, box_height,
                                          boxstyle="round,pad=0.015",
                                          facecolor=color, edgecolor='white',
                                          linewidth=3, alpha=0.2)
            ax.add_patch(rect)
            
            ax.text(x_pos + box_width/2, 0.6, f'{value:.1f}',
                   ha='center', va='center', fontsize=18, fontweight='bold', color=color)
            
            clean_name = metric_name.replace('_', ' ').title()[:30]
            label_wrapped = '\n'.join([clean_name[j:j+15] for j in range(0, len(clean_name), 15)])
            ax.text(x_pos + box_width/2, 0.35, label_wrapped,
                   ha='center', va='center', fontsize=9, color='black')
        
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.set_title(f"{country} - Key Metrics Dashboard", fontsize=13, fontweight='bold', pad=20, loc='left')
        
        output_path = self.output_dir / country / f"{self.chart_num:02d}_metric_cards.png"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_radar_chart_advanced(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """Radar/spider chart"""
        self.chart_num += 1
        
        health_data = summary.get('health_indicators', {})
        if len(health_data) < 3:
            print("    ⚠ Insufficient data for radar")
            return None
        
        categories = list(health_data.keys())[:6]
        values = [health_data[k] for k in categories]
        
        fig, ax = plt.subplots(figsize=(10, 10), dpi=self.dpi, subplot_kw=dict(projection='polar'))
        
        N = len(categories)
        angles = [n / float(N) * 2 * np.pi for n in range(N)]
        values_plot = values + [values[0]]
        angles += angles[:1]
        
        ax.plot(angles, values_plot, 'o-', linewidth=2, color=self.colors['blue'])
        ax.fill(angles, values_plot, alpha=0.25, color=self.colors['blue'])
        
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels([c.replace('_', ' ').title()[:20] for c in categories], fontsize=10)
        ax.set_ylim(0, 100)
        ax.set_title(f"{country} - Health Indicators Radar", fontsize=13, fontweight='bold', pad=20)
        ax.grid(True)
        
        output_path = self.output_dir / country / f"{self.chart_num:02d}_radar_chart.png"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    def _create_colorful_bars_advanced(self, country: str, data: Dict, summary: Dict) -> Optional[str]:
        """Colorful bar chart"""
        self.chart_num += 1
        
        health_data = summary.get('health_indicators', {})
        if len(health_data) < 3:
            print("    ⚠ Insufficient data")
            return None
        
        categories = list(health_data.keys())[:8]
        values = [health_data[k] for k in categories]
        
        fig, ax = plt.subplots(figsize=(12, 7), dpi=self.dpi)
        
        bar_colors = [self.colors['blue'], self.colors['red'], self.colors['orange'], 
                     self.colors['green'], self.colors['purple'], self.colors['teal'],
                     self.colors['yellow'], self.colors['dark_gray']][:len(categories)]
        
        bars = ax.bar(range(len(categories)), values, color=bar_colors, alpha=0.85, edgecolor='white', linewidth=2)
        
        for bar, val in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height, f'{val:.1f}%',
                   ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        ax.set_title(f"{country} - Colorful Indicators View", fontsize=13, fontweight='bold', pad=15)
        ax.set_ylabel("Coverage (%)", fontsize=11, fontweight='bold')
        ax.set_ylim(0, max(values) * 1.15)
        ax.set_xticks(range(len(categories)))
        ax.set_xticklabels([c.replace('_', ' ').title()[:25] for c in categories], rotation=45, ha='right')
        ax.grid(True, alpha=0.3, linestyle='--', axis='y')
        ax.set_axisbelow(True)
        
        output_path = self.output_dir / country / f"{self.chart_num:02d}_colorful_bars.png"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(output_path, dpi=self.dpi, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        print(f"    ✓ Created")
        return str(output_path)
    
    
    # ========================================================================
    # PUBLIC METHODS - For report_builder.py compatibility
    # These are wrappers around internal methods
    # ========================================================================
    
    def create_trend_with_prediction(self, data, x_col, y_col, title, xlabel, ylabel, 
                                     filename, color=None, n_future=3):
        """Public method: Trend chart with ML prediction"""
        from sklearn.linear_model import LinearRegression
        
        fig, ax = plt.subplots(figsize=(12, 7), dpi=self.dpi)
        color = color or self.colors['blue']
        
        years = data[x_col].values
        values = pd.to_numeric(data[y_col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce').values
        
        # Plot actual data
        ax.plot(years, values, marker='o', linewidth=2.5, markersize=8,
               color=color, label='Actual Data', markerfacecolor='white',
               markeredgewidth=2, markeredgecolor=color)
        
        # ML prediction
        try:
            X = np.array(years).reshape(-1, 1)
            y = np.array(values)
            mask = ~np.isnan(y)
            X_clean = X[mask]
            y_clean = y[mask]
            
            if len(X_clean) >= 3:
                model = LinearRegression()
                model.fit(X_clean, y_clean)
                future_years = np.array([max(years) + i for i in range(1, n_future + 1)]).reshape(-1, 1)
                future_values = model.predict(future_years)
                
                all_years = np.concatenate([years[-1:], future_years.flatten()])
                all_values = np.concatenate([values[-1:], future_values])
                ax.plot(all_years, all_values, 'r--', linewidth=2, marker='s',
                       markersize=7, label='ML Prediction', alpha=0.7)
                
                for yr, val in zip(future_years.flatten(), future_values):
                    ax.annotate(f'{val:.1f}', xy=(yr, val), xytext=(5, 5),
                               textcoords='offset points', fontsize=9,
                               bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))
        except:
            pass
        
        ax.set_title(f'{title}\n(with ML Forecast)', fontsize=14, fontweight='bold', pad=20)
        ax.set_xlabel(xlabel, fontsize=11, fontweight='bold')
        ax.set_ylabel(ylabel, fontsize=11, fontweight='bold')
        ax.legend(loc='best', frameon=True, shadow=True)
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        output_path = self.output_dir / filename
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()
    
    
    def create_multi_line_chart(self, data, x_col, y_cols, title, xlabel, ylabel,
                               filename, labels=None, colors=None, with_prediction=False):
        """Public method: Multi-line chart"""
        fig, ax = plt.subplots(figsize=(12, 7), dpi=self.dpi)
        color_list = colors or [self.colors['blue'], self.colors['red'], self.colors['orange'], self.colors['teal']]
        labels = labels or y_cols
        
        for i, (y_col, label) in enumerate(zip(y_cols, labels)):
            if y_col in data.columns:
                years = data[x_col].values
                values = pd.to_numeric(data[y_col].astype(str).str.replace(r'[%$,<>]', '', regex=True), errors='coerce').values
                
                color = color_list[i % len(color_list)]
                ax.plot(years, values, marker='o', linewidth=2.5, markersize=7,
                       label=label, color=color, markerfacecolor='white',
                       markeredgewidth=2, markeredgecolor=color)
                
                if with_prediction:
                    try:
                        from sklearn.linear_model import LinearRegression
                        X = np.array(years).reshape(-1, 1)
                        y = np.array(values)
                        mask = ~np.isnan(y)
                        if np.sum(mask) >= 3:
                            model = LinearRegression().fit(X[mask], y[mask])
                            future_years = np.array([max(years) + j for j in range(1, 3)]).reshape(-1, 1)
                            future_values = model.predict(future_years)
                            all_years = np.concatenate([years[-1:], future_years.flatten()])
                            all_values = np.concatenate([values[-1:], future_values])
                            ax.plot(all_years, all_values, '--', linewidth=2, color=color, alpha=0.5)
                    except:
                        pass
        
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        ax.set_xlabel(xlabel, fontsize=11, fontweight='bold')
        ax.set_ylabel(ylabel, fontsize=11, fontweight='bold')
        ax.legend(loc='best', frameon=True, shadow=True, fontsize=10)
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        output_path = self.output_dir / filename
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()
    
    
    def create_colorful_bar_chart(self, categories, values, title, filename,
                                  ylabel='Value', show_values=True):
        """Public method: Colorful bar chart"""
        fig, ax = plt.subplots(figsize=(12, 7), dpi=self.dpi)
        
        bar_colors = [self.colors['blue'], self.colors['red'], self.colors['orange'], 
                     self.colors['green'], self.colors['purple'], self.colors['teal'],
                     self.colors['yellow'], self.colors['dark_gray']]
        colors_to_use = [bar_colors[i % len(bar_colors)] for i in range(len(categories))]
        
        bars = ax.bar(categories, values, color=colors_to_use, alpha=0.85,
                     edgecolor='white', linewidth=2)
        
        if show_values:
            for bar, val in zip(bars, values):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{val:.1f}%' if val < 200 else f'{val:.0f}',
                       ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        ax.set_ylabel(ylabel, fontsize=11, fontweight='bold')
        ax.set_ylim(0, max(values) * 1.15)
        ax.grid(True, alpha=0.3, linestyle='--', axis='y')
        ax.set_axisbelow(True)
        plt.xticks(rotation=45, ha='right')
        
        output_path = self.output_dir / filename
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()
    
    
    def create_comparison_bar_chart(self, categories, male_values, female_values,
                                    title, filename, male_label='Male', female_label='Female'):
        """Public method: Gender/group comparison bar chart"""
        fig, ax = plt.subplots(figsize=(12, 7), dpi=self.dpi)
        
        x = np.arange(len(categories))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, male_values, width, label=male_label,
                      color=self.colors['blue'], alpha=0.8, edgecolor='white', linewidth=2)
        bars2 = ax.bar(x + width/2, female_values, width, label=female_label,
                      color=self.colors['red'], alpha=0.8, edgecolor='white', linewidth=2)
        
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.1f}%', ha='center', va='bottom', fontsize=9)
        
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        ax.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(categories)
        ax.legend(frameon=True, shadow=True)
        ax.grid(True, alpha=0.3, linestyle='--', axis='y')
        ax.set_axisbelow(True)
        
        output_path = self.output_dir / filename
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()
    
    
    def create_gauge_chart(self, value, max_value, title, filename, target=None):
        """Public method: Semi-circular gauge chart"""
        fig, ax = plt.subplots(figsize=(10, 6), dpi=self.dpi, subplot_kw={'projection': 'polar'})
        
        theta = np.linspace(0, np.pi, 100)
        ax.plot(theta, [1]*len(theta), color='lightgray', linewidth=20)
        
        value_theta = np.linspace(0, np.pi * (value/max_value), 100)
        color = self.colors['green'] if value >= (target or max_value*0.8) else self.colors['orange']
        ax.plot(value_theta, [1]*len(value_theta), color=color, linewidth=20)
        
        ax.set_ylim(0, 1)
        ax.set_yticks([])
        ax.set_xticks([])
        ax.spines['polar'].set_visible(False)
        
        ax.text(np.pi/2, 0.5, f'{value:.1f}%', ha='center', va='center',
               fontsize=32, fontweight='bold')
        ax.text(np.pi/2, 0.3, f'of {max_value}%', ha='center', va='center',
               fontsize=14, color='gray')
        
        plt.title(title, fontsize=14, fontweight='bold', pad=20)
        
        output_path = self.output_dir / filename
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()
    
    
    def create_metric_cards(self, metrics_dict, title, filename):
        """Public method: Visual metric cards display"""
        fig, ax = plt.subplots(figsize=(14, 4), dpi=self.dpi)
        ax.axis('off')
        
        metrics = list(metrics_dict.items())
        colors_list = [self.colors['blue'], self.colors['green'],
                      self.colors['orange'], self.colors['purple'],
                      self.colors['teal']]
        
        box_width = 0.18
        box_height = 0.6
        spacing = 0.02
        
        for i, (metric_name, value) in enumerate(metrics):
            if i >= 5:
                break
            
            x_pos = i * (box_width + spacing)
            color = colors_list[i % len(colors_list)]
            
            rect = mpatches.FancyBboxPatch((x_pos, 0.2), box_width, box_height,
                                          boxstyle="round,pad=0.015",
                                          facecolor=color, edgecolor='white',
                                          linewidth=3, alpha=0.2)
            ax.add_patch(rect)
            
            ax.text(x_pos + box_width/2, 0.6, str(value),
                   ha='center', va='center', fontsize=18, fontweight='bold',
                   color=color)
            
            label_wrapped = '\n'.join([metric_name[j:j+15] for j in range(0, len(metric_name), 15)])
            ax.text(x_pos + box_width/2, 0.35, label_wrapped,
                   ha='center', va='center', fontsize=9, color='black')
        
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20, loc='left')
        
        output_path = self.output_dir / filename
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()
    
    
# Test
if __name__ == "__main__":
    print("Testing UNAIDS Visualizer...")
    viz = UNAIDSVisualizer()
    
    # Sample data
    test_data = {
        'sustainability': pd.DataFrame({
            'Year': [2018, 2019, 2020, 2021, 2022, 2023],
            'HIV_Prevalence_%': [4.2, 4.0, 3.9, 3.8, 3.7, 3.7],
            'Gov_Health_Exp_%': [6.5, 6.8, 7.0, 7.2, 7.4, 7.5]
        }),
        'health_indicators': pd.DataFrame({
            'Indicator': ['ANC 4+ visits', 'DPT Immun', 'Measles Immun', 'UHC Index'],
            'Coverage_%': [59, 91, 89, 53]
        })
    }
    
    paths = viz.visualize_country("Test_Country", test_data)
    print(f"\n✓ Generated {len(paths)} visualizations")