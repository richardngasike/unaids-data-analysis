"""
Report Builder Module
Orchestrates the entire report generation process
"""

import numpy as np
import pandas as pd
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

from data_loader import DataLoader
from data_processor import DataProcessor
from visualizations import VisualizationGenerator
from pdf_generator import PDFGenerator


class ReportBuilder:
    """Build comprehensive HIV sustainability reports for countries"""
    
    def __init__(self, data_dir, output_base_dir):
        """
        Initialize report builder
        
        Args:
            data_dir (str): Directory containing input Excel files
            output_base_dir (str): Base directory for all outputs
        """
        self.data_dir = Path(data_dir)
        self.output_base_dir = Path(output_base_dir)
        self.output_base_dir.mkdir(parents=True, exist_ok=True)
        
        # Initialize data loader
        print("Initializing data loader...")
        self.loader = DataLoader(data_dir)
        self.loader.load_all_data()
        
    def build_country_report(self, country_code):
        """
        Build complete report for a single country
        
        Args:
            country_code (str): ISO3 country code
        """
        print(f"\n{'='*80}")
        print(f"Building report for country: {country_code}")
        print(f"{'='*80}\n")
        
        # Get country data
        country_data = self.loader.get_country_data(country_code)
        
        if 'country_name' not in country_data:
            print(f"Error: Country {country_code} not found in dataset")
            return None
        
        country_name = country_data['country_name']
        region = country_data.get('region', 'Unknown')
        
        print(f"Country: {country_name}")
        print(f"Region: {region}")
        
        # Create country-specific output directory
        country_dir = self.output_base_dir / country_code
        country_dir.mkdir(parents=True, exist_ok=True)
        
        charts_dir = country_dir / 'charts'
        charts_dir.mkdir(exist_ok=True)
        
        # Process data
        print("\nProcessing country data...")
        processor = DataProcessor(country_data)
        processed_data = processor.process_all_data()
        
        # Generate visualizations
        print("\nGenerating visualizations...")
        viz = VisualizationGenerator(charts_dir)
        chart_files = self._generate_all_charts(viz, processed_data, country_name)
        
        # Generate PDF
        print("\nGenerating PDF report...")
        pdf_path = self._generate_pdf(country_data, processed_data, chart_files, 
                                      country_dir, country_name, country_code, region)
        
        print(f"\n{'='*80}")
        print(f"Report completed for {country_name}")
        print(f"PDF saved to: {pdf_path}")
        print(f"Charts saved to: {charts_dir}")
        print(f"{'='*80}\n")
        
        return pdf_path
        
    def build_all_reports(self, country_list=None):
        """
        Build reports for all countries or a specified list
        
        Args:
            country_list (list): List of country codes to process (None for all)
        """
        countries = self.loader.get_all_countries()
        
        if country_list:
            countries = [c for c in countries if c['code'] in country_list]
        
        print(f"\nGenerating reports for {len(countries)} countries...\n")
        
        successful = []
        failed = []
        
        for i, country in enumerate(countries, 1):
            print(f"\nProgress: {i}/{len(countries)}")
            
            try:
                pdf_path = self.build_country_report(country['code'])
                if pdf_path:
                    successful.append(country['code'])
                else:
                    failed.append(country['code'])
            except Exception as e:
                print(f"Error processing {country['code']}: {e}")
                failed.append(country['code'])
        
        # Summary
        print(f"\n{'='*80}")
        print(f"GENERATION SUMMARY")
        print(f"{'='*80}")
        print(f"Successfully generated: {len(successful)} reports")
        print(f"Failed: {len(failed)} reports")
        
        if failed:
            print(f"\nFailed countries: {', '.join(failed)}")
        
        print(f"\nAll outputs saved to: {self.output_base_dir}")
        print(f"{'='*80}\n")
        
    def _generate_all_charts(self, viz, processed_data, country_name):
        """Generate all visualization charts"""
        chart_files = {}
        
        # Fiscal indicators charts
        if 'fiscal' in processed_data and processed_data['fiscal']:
            
            # GDP Growth trend
            if 'gdp_growth' in processed_data['fiscal']:
                df = processed_data['fiscal']['gdp_growth']
                if not df.empty and len(df) > 0:
                    viz.create_trend_chart(
                        df, 'Year', 'GDP Growth (%)',
                        f'{country_name}: Real GDP Growth (Annual %)',
                        'Year', 'GDP Growth (%)',
                        'gdp_growth_trend.png',
                        color=viz.colors['accent']
                    )
                    chart_files['gdp_growth'] = 'gdp_growth_trend.png'
            
            # Central Government Debt
            if 'central_govt_debt' in processed_data['fiscal']:
                df = processed_data['fiscal']['central_govt_debt']
                if not df.empty and len(df) > 0:
                    viz.create_trend_chart(
                        df, 'Year', 'Central Govt Debt (% GDP)',
                        f'{country_name}: Central Government Debt (% of GDP)',
                        'Year', 'Debt (% GDP)',
                        'central_govt_debt_trend.png',
                        color=viz.colors['warning']
                    )
                    chart_files['govt_debt'] = 'central_govt_debt_trend.png'
            
            # Debt Service
            if 'debt_service' in processed_data['fiscal']:
                df = processed_data['fiscal']['debt_service']
                if not df.empty and len(df) > 0:
                    viz.create_trend_chart(
                        df, 'Year', 'Debt Service (% of exports)',
                        f'{country_name}: Total Debt Service (% of Exports)',
                        'Year', 'Debt Service (%)',
                        'debt_service_trend.png',
                        color=viz.colors['secondary']
                    )
                    chart_files['debt_service'] = 'debt_service_trend.png'
        
        # Health expenditure charts
        if 'health_expenditure' in processed_data and processed_data['health_expenditure']:
            
            # Multi-line chart for health expenditures
            health_exp = processed_data['health_expenditure']
            
            # Combine health expenditure trends
            if 'health_gdp' in health_exp and 'govt_health' in health_exp:
                df1 = health_exp['health_gdp']
                df2 = health_exp['govt_health']
                
                # Merge on year
                combined = df1.merge(df2, on='Year', how='outer')
                
                if not combined.empty and len(combined) > 0:
                    y_cols = [col for col in combined.columns if col != 'Year']
                    
                    if len(y_cols) >= 2:
                        viz.create_multi_line_chart(
                            combined, 'Year', y_cols[:2],
                            f'{country_name}: Health Expenditure Trends',
                            'Year', 'Percentage (%)',
                            'health_expenditure_trends.png',
                            labels=['Health Exp (% GDP)', 'Govt Health Exp (% of total)'],
                            colors=[viz.colors['success'], viz.colors['primary']]
                        )
                        chart_files['health_exp'] = 'health_expenditure_trends.png'
            
            # HIV expenditure trends
            if 'hiv_gdp' in health_exp:
                df = health_exp['hiv_gdp']
                if not df.empty and len(df) > 0:
                    viz.create_trend_chart(
                        df, 'Year', 'HIV Exp (% GDP)',
                        f'{country_name}: HIV Expenditure as % of GDP',
                        'Year', 'HIV Expenditure (% GDP)',
                        'hiv_expenditure_trend.png',
                        color=viz.colors['warning']
                    )
                    chart_files['hiv_exp'] = 'hiv_expenditure_trend.png'
        
        # Debt indicators combined
        if 'debt' in processed_data and processed_data['debt']:
            debt_data = processed_data['debt']
            
            if 'external_debt' in debt_data and 'total_debt_service' in debt_data:
                df1 = debt_data['external_debt']
                df2 = debt_data['total_debt_service']
                
                combined = df1.merge(df2, on='Year', how='outer')
                
                if not combined.empty and len(combined) > 0:
                    y_cols = [col for col in combined.columns if col != 'Year']
                    
                    if len(y_cols) >= 2:
                        viz.create_multi_line_chart(
                            combined, 'Year', y_cols,
                            f'{country_name}: Debt Indicators Trends',
                            'Year', 'Percentage (%)',
                            'debt_indicators_trends.png',
                            labels=['External Debt (% GNI)', 'Debt Service (% GNI)'],
                            colors=[viz.colors['warning'], viz.colors['light_red']]
                        )
                        chart_files['debt_indicators'] = 'debt_indicators_trends.png'
        
        # Health indicators bar chart
        if 'health_indicators' in processed_data and processed_data['health_indicators']:
            if 'basic_indicators' in processed_data['health_indicators']:
                df = processed_data['health_indicators']['basic_indicators']
                
                if not df.empty and len(df) > 0:
                    viz.create_bar_chart(
                        df, 'Indicator', 'Value',
                        f'{country_name}: Basic Health Sector Indicators',
                        'Indicator', 'Coverage (%)',
                        'health_indicators_bar.png',
                        color=viz.colors['success']
                    )
                    chart_files['health_indicators'] = 'health_indicators_bar.png'
        
        print(f"Generated {len(chart_files)} charts")
        return chart_files
        
    def _generate_pdf(self, country_data, processed_data, chart_files, 
                     output_dir, country_name, country_code, region):
        """Generate the PDF report"""
        
        pdf = PDFGenerator(output_dir, country_name, country_code)
        
        # Add cover page
        pdf.add_cover_page(region)
        
        # Introduction
        pdf.add_section_header("Country Context")
        pdf.add_text(
            f"This report provides a comprehensive overview of {country_name}'s HIV "
            "sustainability context, including fiscal indicators, health expenditure, "
            "and program outcomes. The data presented helps inform strategic planning "
            "for sustainable HIV response."
        )
        
        # Fiscal Context Section
        if 'fiscal' in processed_data and processed_data['fiscal']:
            pdf.add_page_break()
            pdf.add_section_header("Fiscal and Economic Context")
            
            pdf.add_text(
                "The fiscal and economic indicators provide context for understanding "
                "the country's capacity to sustain HIV programs. These include GDP growth, "
                "government debt levels, and debt service obligations."
            )
            
            # Add GDP growth chart
            if 'gdp_growth' in chart_files:
                chart_path = output_dir / 'charts' / chart_files['gdp_growth']
                pdf.add_chart(
                    str(chart_path),
                    "Real GDP growth rate shows the annual economic growth trajectory"
                )
            
            # Add government debt chart
            if 'govt_debt' in chart_files:
                chart_path = output_dir / 'charts' / chart_files['govt_debt']
                pdf.add_chart(
                    str(chart_path),
                    "Central government debt as percentage of GDP indicates fiscal capacity"
                )
            
            # Add debt service chart
            if 'debt_service' in chart_files:
                chart_path = output_dir / 'charts' / chart_files['debt_service']
                pdf.add_chart(
                    str(chart_path),
                    "Debt service as percentage of exports shows debt burden on the economy"
                )
        
        # Health Expenditure Section
        if 'health_expenditure' in processed_data and processed_data['health_expenditure']:
            pdf.add_page_break()
            pdf.add_section_header("Health Expenditure Analysis")
            
            pdf.add_text(
                "Health expenditure indicators show the level of investment in the health "
                "sector, including both general health spending and HIV-specific allocations. "
                "These metrics are crucial for assessing sustainability of health programs."
            )
            
            # Add health expenditure trends
            if 'health_exp' in chart_files:
                chart_path = output_dir / 'charts' / chart_files['health_exp']
                pdf.add_chart(
                    str(chart_path),
                    "Health expenditure trends show government commitment to health sector"
                )
            
            # Add HIV expenditure
            if 'hiv_exp' in chart_files:
                chart_path = output_dir / 'charts' / chart_files['hiv_exp']
                pdf.add_chart(
                    str(chart_path),
                    "HIV expenditure as percentage of GDP shows resource allocation to HIV response"
                )
        
        # Debt Indicators Section
        if 'debt_indicators' in chart_files:
            pdf.add_page_break()
            pdf.add_section_header("Debt Burden Analysis")
            
            pdf.add_text(
                "Debt indicators provide insight into the country's debt sustainability "
                "and its implications for public spending, including health and HIV programs."
            )
            
            chart_path = output_dir / 'charts' / chart_files['debt_indicators']
            pdf.add_chart(
                str(chart_path),
                "External debt and debt service trends indicate fiscal sustainability challenges"
            )
        
        # Health Indicators Section
        if 'health_indicators' in chart_files:
            pdf.add_page_break()
            pdf.add_section_header("Health System Performance")
            
            pdf.add_text(
                "Basic health sector indicators measure the performance of the health system "
                "in delivering essential services. These indicators are important for understanding "
                "the broader health context in which HIV programs operate."
            )
            
            chart_path = output_dir / 'charts' / chart_files['health_indicators']
            pdf.add_chart(
                str(chart_path),
                "Coverage indicators for essential health services"
            )
        
        # Conclusion
        pdf.add_page_break()
        pdf.add_section_header("Key Takeaways")
        
        pdf.add_text(
            "This executive summary provides a snapshot of key indicators relevant to "
            f"{country_name}'s HIV sustainability. The data presented should be considered "
            "alongside detailed program data and country-specific context for comprehensive "
            "strategic planning."
        )
        
        pdf.add_text(
            "For more detailed analysis and additional indicators, please refer to the "
            "comprehensive country profile and consult with in-country stakeholders."
        )
        
        # Build PDF
        return pdf.build()
