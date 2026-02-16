"""
COMPLETE Enhanced Data Processor Module
Processes ALL country data for 15+ visualizations
"""

import pandas as pd
import numpy as np
from pathlib import Path


class DataProcessor:
    """Process comprehensive country data for 15+ visualizations"""
    
    def __init__(self, country_data):
        self.country_data = country_data
        self.processed_data = {}
        
    def process_all_data(self):
        """Process all available data"""
        self.process_fiscal_indicators()
        self.process_health_expenditure()
        self.process_debt_indicators()
        self.process_health_indicators()
        self.extract_sustainability_indicators()
        
        return self.processed_data
    
    def _extract_year_data(self, df):
        """Helper to extract time series data"""
        year_cols = []
        for col in df.columns:
            col_str = str(col)
            if '[YR' in col_str:
                year = col_str.split('[')[0].strip()
                if year.isdigit() and len(year) == 4:
                    year_cols.append((int(year), col))
            elif col_str.isdigit() and len(col_str) == 4:
                year_cols.append((int(col_str), col))
        
        if year_cols:
            year_cols.sort()
            years, values = [], []
            
            for year, col in year_cols:
                if col in df.columns and not df[col].isna().all():
                    value = df[col].values[0] if len(df) > 0 else np.nan
                    if value != '..' and value != '..':
                        try:
                            years.append(year)
                            values.append(float(value))
                        except (ValueError, TypeError):
                            pass
            return years, values
        return None, None
        
    def process_fiscal_indicators(self):
        """Process fiscal indicators"""
        fiscal = {}
        
        if 'gdp_growth' in self.country_data['fiscal']:
            years, values = self._extract_year_data(self.country_data['fiscal']['gdp_growth'])
            if years:
                fiscal['gdp_growth'] = pd.DataFrame({'Year': years, 'GDP Growth (%)': values})
        
        if 'central_govt_debt' in self.country_data['fiscal']:
            years, values = self._extract_year_data(self.country_data['fiscal']['central_govt_debt'])
            if years:
                fiscal['central_govt_debt'] = pd.DataFrame({'Year': years, 'Central Govt Debt (% GDP)': values})
        
        if 'debt_service' in self.country_data['fiscal']:
            years, values = self._extract_year_data(self.country_data['fiscal']['debt_service'])
            if years:
                fiscal['debt_service'] = pd.DataFrame({'Year': years, 'Debt Service (% of exports)': values})
        
        self.processed_data['fiscal'] = fiscal
        
    def process_health_expenditure(self):
        """Process health expenditure"""
        health_exp = {}
        
        if 'health_exp_gdp' in self.country_data['health']:
            years, values = self._extract_year_data(self.country_data['health']['health_exp_gdp'])
            if years:
                health_exp['health_gdp'] = pd.DataFrame({'Year': years, 'Health Exp (% GDP)': values})
        
        if 'hiv_exp_gdp' in self.country_data['health']:
            years, values = self._extract_year_data(self.country_data['health']['hiv_exp_gdp'])
            if years:
                health_exp['hiv_gdp'] = pd.DataFrame({'Year': years, 'HIV Exp (% GDP)': values})
        
        if 'govt_exp_health' in self.country_data['health']:
            years, values = self._extract_year_data(self.country_data['health']['govt_exp_health'])
            if years:
                health_exp['govt_health'] = pd.DataFrame({'Year': years, 'Govt Health Exp (% of total)': values})
        
        self.processed_data['health_expenditure'] = health_exp
        
    def process_debt_indicators(self):
        """Process debt indicators"""
        debt = {}
        
        if 'external_debt' in self.country_data['debt']:
            years, values = self._extract_year_data(self.country_data['debt']['external_debt'])
            if years:
                debt['external_debt'] = pd.DataFrame({'Year': years, 'External Debt (% GNI)': values})
        
        if 'total_debt_service' in self.country_data['debt']:
            years, values = self._extract_year_data(self.country_data['debt']['total_debt_service'])
            if years:
                debt['total_debt_service'] = pd.DataFrame({'Year': years, 'Total Debt Service (% GNI)': values})
        
        self.processed_data['debt'] = debt
        
    def process_health_indicators(self):
        """Process basic health indicators"""
        pass
    
    def extract_sustainability_indicators(self):
        """Extract ALL sustainability indicators for comprehensive charts"""
        indicators = {}
        
        # Health coverage indicators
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
        
        # Gender-disaggregated indicators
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