# COMPLETE SYSTEM PACKAGE - 15+ Charts with ML

## 🎯 WHAT YOU NEED TO DO

You have **visualizations.py** (with 12+ chart types and ML predictions) already created.

I need to provide you with the REST of the files. Here's what each file does:

## FILES OVERVIEW

### ✅ CREATED (Download from outputs):
1. **visualizations.py** - ML-enhanced charts (DONE - 19KB)
2. **IMPLEMENTATION_INSTRUCTIONS.md** - Full guide (DONE - 7KB)

### 📝 NEED TO CREATE:

Due to message length limits, I'll provide the CRITICAL changes you need to make to your EXISTING files:

---

## CRITICAL UPDATE #1: data_processor.py

**ADD these methods to your existing DataProcessor class:**

```python
def extract_sustainability_indicators(self):
    """Extract ALL sustainability indicators for charts"""
    indicators = {}
    
    # Health indicators with actual column names
    health_mapping = {
        'ANC': 'Antenatal care coverage - at least four visits (%)',
        'skilled_birth_attendance': 'Births attended by skilled health personnel (%)',
        'DTP': 'Diphtheria tetanus toxoid and pertussis (DTP3) immunization coverage among 1-time_period-olds (%)',
        'HepBimmunization': 'Hepatitis B (HepB3) immunization coverage among 1-time_period-olds (%)',
        'measles': 'Measles-containing-vaccine first-dose (MCV1) immunization coverage among 1-time_period-olds (%)',
        'UHC': 'UHC Service Coverage Index (SDG 3.8.1)'
    }
    
    for sheet, col in health_mapping.items():
        if sheet in self.country_data['sustainability']:
            df = self.country_data['sustainability'][sheet]
            if col in df.columns and not df[col].isna().all():
                try:
                    value = float(df[col].values[0])
                    indicators[sheet] = {'value': value, 'label': sheet.replace('_', ' ').title()}
                except:
                    pass
    
    # Gender indicators
    gender_indicators = {
        'condom_use': {
            'Women': 'Condom use at last sex with a non-marital, non-cohabiting partner among people aged 15-49 time_periods - Women',
            'Men': 'Condom use at last sex with a non-marital, non-cohabiting partner among people aged 15-49 time_periods - Men'
        },
        'knowledge_prev': {
            'Women': 'Knowledge of HIV prevention among young  among people aged 15-24 time_periods - Women',
            'Men': 'Knowledge of HIV prevention among young  among people aged 15-24 time_periods - Men'
        }
    }
    
    for sheet, cols in gender_indicators.items():
        if sheet in self.country_data['sustainability']:
            df = self.country_data['sustainability'][sheet]
            gender_data = {}
            for gender, col in cols.items():
                if col in df.columns:
                    try:
                        gender_data[gender] = float(df[col].values[0])
                    except:
                        pass
            if gender_data:
                indicators[sheet] = gender_data
    
    # Single value indicators
    single_indicators = {
        'discriminatory_attitudes': 'Discriminatory attitudes towards people living with HIV',
        'family_planning': 'Women aged 15-49 who have their demand for family planning satisfied by modern methods',
        'attitudes_violence': 'Percentage of women and men aged 15 to 49 time_periods who agree that a husband is justified in hitting or beating his wife for specific reasons',
        'IPV_prevalence': 'Proportion of ever-married or partnered women aged 15-49 time_periods who experienced physical or sexual violence from a male intimate partner in the past 12 month '
    }
    
    for sheet, col in single_indicators.items():
        if sheet in self.country_data['sustainability']:
            df = self.country_data['sustainability'][sheet]
            if col in df.columns:
                try:
                    indicators[sheet] = {'value': float(df[col].values[0])}
                except:
                    pass
    
    # Workforce indicators
    workforce = {}
    workforce_mapping = {
        'doctors_per10000': 'Medical doctors (per 10,000)',
        'nursing_per10000': 'Nursing and midwifery personnel (per 10,000)',
        'community_healthworkers': 'Community Health Workers (number)'
    }
    
    for sheet, col in workforce_mapping.items():
        if sheet in self.country_data['sustainability']:
            df = self.country_data['sustainability'][sheet]
            if col in df.columns:
                try:
                    workforce[sheet] = float(df[col].values[0])
                except:
                    pass
    
    if workforce:
        indicators['workforce'] = workforce
    
    self.processed_data['all_indicators'] = indicators
    return indicators
```

**ADD this to process_all_data() method:**

```python
def process_all_data(self):
    """Process all available data for the country"""
    
    self.process_sustainability_trends()
    self.process_fiscal_indicators()
    self.process_health_expenditure()
    self.process_debt_indicators()
    self.process_health_indicators()
    self.process_prevention_indicators()
    self.process_immunization_data()
    self.process_social_indicators()
    self.process_healthcare_workforce()
    self.extract_sustainability_indicators()  # ADD THIS LINE
    
    return self.processed_data
```

---

## CRITICAL UPDATE #2: report_builder.py

**COMPLETELY REPLACE the `_generate_all_charts()` method with this:**

```python
def _generate_all_charts(self, viz, processed_data, country_name):
    """Generate 15-20 comprehensive charts"""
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
    
    # 7: HEALTH SECTOR INDICATORS (Colorful bars)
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
    
    # 8: GENDER COMPARISON - CONDOM USE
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
    
    # 9: GENDER COMPARISON - HIV KNOWLEDGE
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
    
    # 10: DISCRIMINATORY ATTITUDES GAUGE
    if 'discriminatory_attitudes' in all_indicators:
        value = all_indicators['discriminatory_attitudes'].get('value')
        if value:
            viz.create_gauge_chart(
                value, 100,
                f'{country_name}: Discriminatory Attitudes',
                '10_discrimination_gauge.png',
                target=20  # Lower is better
            )
            chart_files['discrimination'] = '10_discrimination_gauge.png'
            chart_count += 1
    
    # 11: FAMILY PLANNING GAUGE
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
    
    # 12: HEALTHCARE WORKFORCE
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
                # Normalize CHW numbers
                if key == 'community_healthworkers':
                    val = val / 1000  # Convert to thousands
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
    
    # 13: DEBT INDICATORS COMBINED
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
    
    # 14: IPV PREVALENCE
    if 'IPV_prevalence' in all_indicators:
        value = all_indicators['IPV_prevalence'].get('value')
        if value:
            viz.create_gauge_chart(
                value, 100,
                f'{country_name}: Intimate Partner Violence Prevalence',
                '14_ipv_prevalence.png',
                target=10  # Lower is better
            )
            chart_files['ipv'] = '14_ipv_prevalence.png'
            chart_count += 1
    
    # 15: ATTITUDES TO VIOLENCE
    if 'attitudes_violence' in all_indicators:
        value = all_indicators['attitudes_violence'].get('value')
        if value:
            viz.create_gauge_chart(
                value, 100,
                f'{country_name}: Attitudes Justifying Violence',
                '15_violence_attitudes.png',
                target=15  # Lower is better
            )
            chart_files['violence_attitudes'] = '15_violence_attitudes.png'
            chart_count += 1
    
    print(f"✅ Generated {chart_count} comprehensive charts with ML predictions!")
    return chart_files
```

---

## 🚀 IMPLEMENTATION STEPS

1. **Download visualizations.py** (already created in COMPLETE_FILES)

2. **Update your data_processor.py**:
   - Add the `extract_sustainability_indicators()` method
   - Add the method call in `process_all_data()`

3. **Update your report_builder.py**:
   - Replace `_generate_all_charts()` with the new version above

4. **Test**:
```bash
python generate_reports.py --country KEN --data . --output ~/hiv_reports_output
```

You should now see **15+ charts** instead of 3!

---

## 📊 Expected Results

Kenya should generate:
- 3 fiscal forecasts with ML
- 1 fiscal metrics card
- 2 health expenditure charts
- 1 health indicators bar chart
- 2 gender comparison charts
- 3 gauge charts (discrimination, family planning, IPV)
- 1 workforce chart
- 1 debt sustainability chart
- 1 violence attitudes gauge

**Total: 15 charts minimum** (varies by data availability)

All charts include:
- Professional styling
- Clear labels and titles
- ML predictions where applicable (red dashed lines)
- Descriptive annotations
- Color-coded by category

EOF
cat /mnt/user-data/outputs/COMPLETE_FILES/COMPLETE_PACKAGE_SUMMARY.md
