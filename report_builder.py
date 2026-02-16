"""
COMPLETE Report Builder Module - FINAL WORKING VERSION
Generates 15+ Charts with ML - ALL METHODS COMPATIBLE
"""
import pandas as pd
from pathlib import Path
from datetime import datetime
from data_loader import DataLoader
from data_processor import DataProcessor
from visualizations1 import UNAIDSVisualizer  # FIXED: Changed from visualizations1
from pdf_generator import PDFGenerator


class ReportBuilder:
    """Build comprehensive HIV sustainability reports with ML predictions"""
    
    def __init__(self, data_dir, output_dir):
        self.data_dir = Path(data_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        print("Initializing data loader...")
        self.loader = DataLoader(data_dir)
        self.loader.load_all_data()
        
    def build_report(self, country_code):
        """Build a complete report for a country"""
        
        print("="*80)
        print(f"Building report for country: {country_code}")
        print("="*80)
        
        try:
            # Get country info
            countries = self.loader.get_all_countries()
            country_info = next((c for c in countries if c['code'] == country_code), None)
            
            if not country_info:
                print(f"Error: Country {country_code} not found")
                return False
            
            print(f"Country: {country_info['name']}")
            print(f"Region: {country_info['region']}")
            
            # Create country output directory
            country_dir = self.output_dir / country_code
            country_dir.mkdir(parents=True, exist_ok=True)
            charts_dir = country_dir / 'charts'
            charts_dir.mkdir(parents=True, exist_ok=True)
            
            # Get country data
            print("Processing country data...")
            country_data = self.loader.get_country_data(country_code)
            
            # Process data
            processor = DataProcessor(country_data)
            processed_data = processor.process_all_data()
            
            # Generate visualizations
            print("Generating visualizations...")
            viz = UNAIDSVisualizer(charts_dir)
            chart_files = self._generate_all_charts(viz, processed_data, country_info['name'])
            
            # Generate PDF - FIXED: correct method calls
            print("Generating PDF report...")
            pdf = PDFGenerator(str(country_dir), country_info['name'], country_code)
            self._build_pdf_content(pdf, country_info, processed_data, chart_files, charts_dir)
            
            print(f"✅ Report generated: {pdf.filepath}")
            print(f"✅ Charts generated: {len(chart_files)}")
            
            return True
            
        except Exception as e:
            print(f"❌ Error processing {country_code}: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def _generate_all_charts(self, viz, processed_data, country_name):
        """Generate 15+ comprehensive charts with ML predictions"""
        chart_files = {}
        chart_count = 0
        
        print(f"\n🎨 Generating comprehensive visualizations for {country_name}...")
        
        # Get all indicators
        all_indicators = processed_data.get('all_indicators', {})
        
        # 1-3: FISCAL TRENDS WITH ML PREDICTIONS
        if 'fiscal' in processed_data:
            fiscal = processed_data['fiscal']
            
            if 'gdp_growth' in fiscal:
                df = fiscal['gdp_growth']
                if len(df) >= 3:
                    viz.create_trend_with_prediction(
                        df, 'Year', 'GDP Growth (%)',
                        f'{country_name}: GDP Growth Forecast',
                        'Year', 'GDP Growth (%)',
                        f'01_gdp_growth_forecast.png', n_future=3
                    )
                    chart_files['gdp_forecast'] = f'01_gdp_growth_forecast.png'
                    chart_count += 1
                    print(f"  ✓ Chart {chart_count}: GDP Growth with ML Forecast")
            
            if 'central_govt_debt' in fiscal:
                df = fiscal['central_govt_debt']
                if len(df) >= 3:
                    viz.create_trend_with_prediction(
                        df, 'Year', 'Central Govt Debt (% GDP)',
                        f'{country_name}: Government Debt Projection',
                        'Year', 'Debt (% GDP)',
                        f'02_govt_debt_forecast.png'
                    )
                    chart_files['debt_forecast'] = f'02_govt_debt_forecast.png'
                    chart_count += 1
                    print(f"  ✓ Chart {chart_count}: Government Debt with ML Forecast")
            
            if 'debt_service' in fiscal:
                df = fiscal['debt_service']
                if len(df) >= 3:
                    viz.create_trend_with_prediction(
                        df, 'Year', 'Debt Service (% of exports)',
                        f'{country_name}: Debt Service Forecast',
                        'Year', 'Debt Service (%)',
                        f'03_debt_service_forecast.png'
                    )
                    chart_files['debt_service_forecast'] = f'03_debt_service_forecast.png'
                    chart_count += 1
                    print(f"  ✓ Chart {chart_count}: Debt Service with ML Forecast")
        
        # 4: FISCAL SUMMARY METRICS
        if 'fiscal' in processed_data or 'debt' in processed_data:
            metrics = {}
            if 'gdp_growth' in processed_data.get('fiscal', {}):
                latest = processed_data['fiscal']['gdp_growth'].iloc[-1]['GDP Growth (%)']
                metrics['GDP Growth'] = f"{latest:.1f}%"
            if 'central_govt_debt' in processed_data.get('fiscal', {}):
                latest = processed_data['fiscal']['central_govt_debt'].iloc[-1]['Central Govt Debt (% GDP)']
                metrics['Govt Debt'] = f"{latest:.1f}%"
            if 'external_debt' in processed_data.get('debt', {}):
                latest = processed_data['debt']['external_debt'].iloc[-1]['External Debt (% GNI)']
                metrics['Ext. Debt'] = f"{latest:.1f}%"
            
            if metrics:
                viz.create_metric_cards(
                    metrics,
                    f'{country_name}: Key Fiscal Indicators',
                    '04_fiscal_metrics.png'
                )
                chart_files['fiscal_metrics'] = '04_fiscal_metrics.png'
                chart_count += 1
                print(f"  ✓ Chart {chart_count}: Fiscal Metrics Cards")
        
        # 5-6: HEALTH EXPENDITURE
        if 'health_expenditure' in processed_data:
            health_exp = processed_data['health_expenditure']
            
            if 'health_gdp' in health_exp and 'govt_health' in health_exp:
                df1 = health_exp['health_gdp']
                df2 = health_exp['govt_health']
                combined = df1.merge(df2, on='Year', how='outer')
                
                if not combined.empty:
                    y_cols = [col for col in combined.columns if col != 'Year']
                    viz.create_multi_line_chart(
                        combined, 'Year', y_cols[:2],
                        f'{country_name}: Health Expenditure Trends',
                        'Year', 'Percentage (%)',
                        '05_health_expenditure.png',
                        labels=['Health (% GDP)', 'Govt Health (%)'],
                        with_prediction=True
                    )
                    chart_files['health_exp'] = '05_health_expenditure.png'
                    chart_count += 1
                    print(f"  ✓ Chart {chart_count}: Health Expenditure Trends")
            
            if 'hiv_gdp' in health_exp:
                df = health_exp['hiv_gdp']
                if len(df) >= 3:
                    viz.create_trend_with_prediction(
                        df, 'Year', 'HIV Exp (% GDP)',
                        f'{country_name}: HIV Expenditure Forecast',
                        'Year', 'HIV Exp (% GDP)',
                        '06_hiv_expenditure.png'
                    )
                    chart_files['hiv_exp'] = '06_hiv_expenditure.png'
                    chart_count += 1
                    print(f"  ✓ Chart {chart_count}: HIV Expenditure with ML Forecast")
        
        # 7: HEALTH SECTOR INDICATORS
        if 'ANC' in all_indicators or 'DTP' in all_indicators:
            categories = []
            values = []
            
            health_indicators = ['ANC', 'skilled_birth_attendance', 'DTP', 
                               'HepBimmunization', 'measles', 'UHC']
            
            for indicator in health_indicators:
                if indicator in all_indicators:
                    val = all_indicators[indicator].get('value')
                    if val:
                        categories.append(indicator.replace('_', ' ').title())
                        values.append(val)
            
            if categories:
                viz.create_colorful_bar_chart(
                    categories, values,
                    f'{country_name}: Health Sector Coverage',
                    '07_health_indicators.png',
                    ylabel='Coverage (%)'
                )
                chart_files['health_indicators'] = '07_health_indicators.png'
                chart_count += 1
                print(f"  ✓ Chart {chart_count}: Health Sector Indicators")
        
        # 8-9: GENDER COMPARISONS
        if 'condom_use' in all_indicators:
            data = all_indicators['condom_use']
            if 'Men' in data and 'Women' in data:
                viz.create_comparison_bar_chart(
                    ['Condom Use'],
                    [data['Men']], [data['Women']],
                    f'{country_name}: Condom Use by Gender',
                    '08_condom_use_gender.png'
                )
                chart_files['condom_gender'] = '08_condom_use_gender.png'
                chart_count += 1
                print(f"  ✓ Chart {chart_count}: Condom Use by Gender")
        
        if 'knowledge_prev' in all_indicators:
            data = all_indicators['knowledge_prev']
            if 'Men' in data and 'Women' in data:
                viz.create_comparison_bar_chart(
                    ['HIV Prevention Knowledge'],
                    [data['Men']], [data['Women']],
                    f'{country_name}: HIV Knowledge by Gender',
                    '09_knowledge_gender.png',
                    male_label='Men 15-24',
                    female_label='Women 15-24'
                )
                chart_files['knowledge_gender'] = '09_knowledge_gender.png'
                chart_count += 1
                print(f"  ✓ Chart {chart_count}: HIV Knowledge by Gender")
        
        # 10-11: GAUGE CHARTS
        if 'discriminatory_attitudes' in all_indicators:
            value = all_indicators['discriminatory_attitudes'].get('value')
            if value:
                viz.create_gauge_chart(
                    value, 100,
                    f'{country_name}: Discriminatory Attitudes',
                    '10_discrimination_gauge.png',
                    target=20
                )
                chart_files['discrimination'] = '10_discrimination_gauge.png'
                chart_count += 1
                print(f"  ✓ Chart {chart_count}: Discriminatory Attitudes Gauge")
        
        if 'family_planning' in all_indicators:
            value = all_indicators['family_planning'].get('value')
            if value:
                viz.create_gauge_chart(
                    value, 100,
                    f'{country_name}: Family Planning Met Need',
                    '11_family_planning_gauge.png',
                    target=75
                )
                chart_files['family_planning'] = '11_family_planning_gauge.png'
                chart_count += 1
                print(f"  ✓ Chart {chart_count}: Family Planning Gauge")
        
        # 12: WORKFORCE
        if 'workforce' in all_indicators:
            workforce = all_indicators['workforce']
            categories = []
            values = []
            
            mapping = {
                'doctors_per10000': 'Doctors',
                'nursing_per10000': 'Nurses',
                'community_healthworkers': 'CHWs'
            }
            
            for key, label in mapping.items():
                if key in workforce:
                    categories.append(label)
                    val = workforce[key]
                    if key == 'community_healthworkers':
                        val = val / 1000
                    values.append(val)
            
            if categories:
                viz.create_colorful_bar_chart(
                    categories, values,
                    f'{country_name}: Healthcare Workforce',
                    '12_workforce.png',
                    ylabel='Number per 10,000 (CHWs in 000s)'
                )
                chart_files['workforce'] = '12_workforce.png'
                chart_count += 1
                print(f"  ✓ Chart {chart_count}: Healthcare Workforce")
        
        # 13: DEBT SUSTAINABILITY
        if 'debt' in processed_data:
            debt = processed_data['debt']
            if 'external_debt' in debt and 'total_debt_service' in debt:
                df1 = debt['external_debt']
                df2 = debt['total_debt_service']
                combined = df1.merge(df2, on='Year', how='outer')
                
                if not combined.empty:
                    y_cols = [col for col in combined.columns if col != 'Year']
                    viz.create_multi_line_chart(
                        combined, 'Year', y_cols,
                        f'{country_name}: Debt Sustainability',
                        'Year', 'Percentage (%)',
                        '13_debt_sustainability.png',
                        labels=['External Debt (% GNI)', 'Debt Service (% GNI)'],
                        with_prediction=True
                    )
                    chart_files['debt_sustainability'] = '13_debt_sustainability.png'
                    chart_count += 1
                    print(f"  ✓ Chart {chart_count}: Debt Sustainability")
        
        # 14-15: SOCIAL INDICATORS
        if 'IPV_prevalence' in all_indicators:
            value = all_indicators['IPV_prevalence'].get('value')
            if value:
                viz.create_gauge_chart(
                    value, 100,
                    f'{country_name}: Intimate Partner Violence Prevalence',
                    '14_ipv_prevalence.png',
                    target=10
                )
                chart_files['ipv'] = '14_ipv_prevalence.png'
                chart_count += 1
                print(f"  ✓ Chart {chart_count}: IPV Prevalence Gauge")
        
        if 'attitudes_violence' in all_indicators:
            value = all_indicators['attitudes_violence'].get('value')
            if value:
                viz.create_gauge_chart(
                    value, 100,
                    f'{country_name}: Attitudes Justifying Violence',
                    '15_violence_attitudes.png',
                    target=15
                )
                chart_files['violence_attitudes'] = '15_violence_attitudes.png'
                chart_count += 1
                print(f"  ✓ Chart {chart_count}: Violence Attitudes Gauge")
        
        print(f"\n✅ Generated {chart_count} comprehensive charts with ML predictions!")
        return chart_files
    
    def _build_pdf_content(self, pdf, country_info, processed_data, chart_files, charts_dir):
        """Build PDF with all charts - FIXED: use correct method names"""
        
        # Add cover page
        pdf.add_cover_page(country_info['region'])
        
        # Section 1: Fiscal Context
        pdf.add_section_header("Fiscal and Economic Context with ML Forecasts")
        pdf.add_text(
            "The fiscal and economic indicators with machine learning-based 3-year forecasts show "
            "projected trends for GDP growth, government debt, and debt service obligations. "
            "Predictions are shown as red dashed lines with forecasted values in yellow boxes."
        )
        
        for chart_key in ['gdp_forecast', 'debt_forecast', 'debt_service_forecast', 'fiscal_metrics']:
            if chart_key in chart_files:
                chart_path = charts_dir / chart_files[chart_key]
                if chart_path.exists():
                    caption = chart_files[chart_key].replace('_', ' ').replace('.png', '').title()
                    pdf.add_chart(str(chart_path), caption=caption)
        
        # Section 2: Health
        pdf.add_section_header("Health System and Expenditure")
        pdf.add_text(
            "Health expenditure trends and sector indicators demonstrate the country's investment "
            "in health systems and HIV response. Coverage indicators show performance across "
            "key health services including immunization, antenatal care, and UHC."
        )
        
        for chart_key in ['health_exp', 'hiv_exp', 'health_indicators']:
            if chart_key in chart_files:
                chart_path = charts_dir / chart_files[chart_key]
                if chart_path.exists():
                    caption = chart_files[chart_key].replace('_', ' ').replace('.png', '').title()
                    pdf.add_chart(str(chart_path), caption=caption)
        
        # Section 3: Social & Prevention
        pdf.add_section_header("Social and Prevention Indicators")
        pdf.add_text(
            "Gender-disaggregated data and social indicators provide insights into HIV prevention "
            "efforts, social determinants of health, and healthcare workforce capacity. "
            "Gauge charts show progress toward international targets."
        )
        
        for chart_key in ['condom_gender', 'knowledge_gender', 'discrimination', 
                         'family_planning', 'workforce', 'debt_sustainability', 
                         'ipv', 'violence_attitudes']:
            if chart_key in chart_files:
                chart_path = charts_dir / chart_files[chart_key]
                if chart_path.exists():
                    caption = chart_files[chart_key].replace('_', ' ').replace('.png', '').title()
                    pdf.add_chart(str(chart_path), caption=caption)
        
        # Save PDF
        pdf.build()
        print(f"📄 PDF saved: {pdf.filepath}")
    
    def build_all_reports(self, country_list=None):
        """Build reports for multiple countries"""
        
        if country_list is None:
            countries = [c['code'] for c in self.loader.get_all_countries()]
        else:
            countries = country_list
        
        print(f"\nGenerating reports for {len(countries)} countries...")
        
        success_count = 0
        failed_countries = []
        
        for i, country_code in enumerate(countries, 1):
            print(f"\nProgress: {i}/{len(countries)}")
            
            if self.build_report(country_code):
                success_count += 1
            else:
                failed_countries.append(country_code)
        
        print("\n" + "="*80)
        print("GENERATION SUMMARY")
        print("="*80)
        print(f"Successfully generated: {success_count} reports")
        print(f"Failed: {len(failed_countries)} reports")
        if failed_countries:
            print(f"Failed countries: {', '.join(failed_countries)}")
        print(f"All outputs saved to: {self.output_dir}")
        print("="*80)