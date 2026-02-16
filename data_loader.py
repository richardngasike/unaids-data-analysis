"""
Data Loader Module
Loads and processes all HIV sustainability data from Excel files
"""

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')


class DataLoader:
    """Load and process HIV sustainability data from multiple Excel sources"""
    
    def __init__(self, data_dir):
        """
        Initialize the data loader
        
        Args:
            data_dir (str): Path to directory containing Excel files
        """
        self.data_dir = Path(data_dir)
        self.sustainability_data = {}
        self.fiscal_data = {}
        self.health_data = {}
        self.debt_data = {}
        self.arv_data = {}
        
    def load_all_data(self):
        """Load all data files"""
        print("Loading sustainability data...")
        self.load_sustainability_data()
        
        print("Loading fiscal indicators...")
        self.load_fiscal_data()
        
        print("Loading health expenditure data...")
        self.load_health_data()
        
        print("Loading debt data...")
        self.load_debt_data()
        
        print("Loading ARV procurement data...")
        self.load_arv_data()
        
        print("Data loading complete!")
        
    def load_sustainability_data(self):
        """Load main sustainability data from multiple sources"""
        file_path = self.data_dir / 'sustainability_data_multiple_sources.xlsx'
        
        if not file_path.exists():
            print(f"Warning: {file_path} not found")
            return
            
        xl_file = pd.ExcelFile(file_path)
        
        # Load all sheets
        for sheet_name in xl_file.sheet_names:
            try:
                df = pd.read_excel(file_path, sheet_name=sheet_name)
                self.sustainability_data[sheet_name] = df
            except Exception as e:
                print(f"Error loading sheet {sheet_name}: {e}")
                
    def load_fiscal_data(self):
        """Load fiscal and economic indicators"""
        
        # Central government debt
        file_path = self.data_dir / 'Central_government_debt_GDP_2015-2023.xlsx'
        if file_path.exists():
            self.fiscal_data['central_govt_debt'] = pd.read_excel(file_path)
            
        # Real GDP growth
        file_path = self.data_dir / 'Real_GDP_growth_2015-2023.xlsx'
        if file_path.exists():
            self.fiscal_data['gdp_growth'] = pd.read_excel(file_path)
            
        # Debt service datapoints
        file_path = self.data_dir / 'Debt_service_datapoints_country_brief.xlsx'
        if file_path.exists():
            self.fiscal_data['debt_service'] = pd.read_excel(file_path)
            
    def load_health_data(self):
        """Load health expenditure data"""
        
        # Health expenditure as % of GDP
        file_path = self.data_dir / 'Health_expenditure_as_a_percent_of_GDP.xlsx'
        if file_path.exists():
            self.health_data['health_exp_gdp'] = pd.read_excel(file_path)
            
        # HIV expenditure as % of GDP
        file_path = self.data_dir / 'HIV_expenditure_as_a_Percentage_of_GDP.xlsx'
        if file_path.exists():
            self.health_data['hiv_exp_gdp'] = pd.read_excel(file_path)
            
        # Government expenditure to health
        file_path = self.data_dir / 'Percentage_of_general_government_expenditure_to_Health.xlsx'
        if file_path.exists():
            self.health_data['govt_exp_health'] = pd.read_excel(file_path)
            
        # Government expenditure on HIV
        file_path = self.data_dir / 'Percentage_of_General_Govt_expenditure_on_HIV.xlsx'
        if file_path.exists():
            self.health_data['govt_exp_hiv'] = pd.read_excel(file_path)
            
    def load_debt_data(self):
        """Load debt-related data"""
        
        # External debt stocks
        file_path = self.data_dir / 'External_debt_stocks___of_GNI.xlsx'
        if file_path.exists():
            self.debt_data['external_debt'] = pd.read_excel(file_path)
            
        # Total debt service
        file_path = self.data_dir / 'Total_debt_service___of_GNI_.xlsx'
        if file_path.exists():
            self.debt_data['total_debt_service'] = pd.read_excel(file_path)
            
    def load_arv_data(self):
        """Load ARV procurement data"""
        file_path = self.data_dir / 'Summary_of_ARV_procurement_price_for_First_line_Treatment_regimens.xlsx'
        
        if file_path.exists():
            try:
                self.arv_data['procurement'] = pd.read_excel(file_path)
            except Exception as e:
                print(f"Error loading ARV data: {e}")
                
    def get_country_data(self, country_code):
        """
        Extract all data for a specific country
        
        Args:
            country_code (str): ISO3 country code (e.g., 'KEN' for Kenya)
            
        Returns:
            dict: Dictionary containing all country-specific data
        """
        country_data = {
            'country_code': country_code,
            'sustainability': {},
            'fiscal': {},
            'health': {},
            'debt': {},
            'arv': {}
        }
        
        # Get country name from regions
        if 'regions' in self.sustainability_data:
            regions_df = self.sustainability_data['regions']
            country_info = regions_df[regions_df['area_id'] == country_code]
            if not country_info.empty:
                country_data['country_name'] = country_info.iloc[0]['area_name']
                country_data['region'] = country_info.iloc[0]['Region']
                
        # Extract sustainability data
        for sheet_name, df in self.sustainability_data.items():
            if 'area_id' in df.columns:
                country_df = df[df['area_id'] == country_code]
                if not country_df.empty:
                    country_data['sustainability'][sheet_name] = country_df
                    
        # Extract fiscal data
        for key, df in self.fiscal_data.items():
            if isinstance(df, pd.DataFrame) and 'Country Code' in df.columns:
                country_df = df[df['Country Code'] == country_code]
                if not country_df.empty:
                    country_data['fiscal'][key] = country_df
                    
        # Extract health data
        for key, df in self.health_data.items():
            if isinstance(df, pd.DataFrame) and 'Country Code' in df.columns:
                country_df = df[df['Country Code'] == country_code]
                if not country_df.empty:
                    country_data['health'][key] = country_df
                    
        # Extract debt data
        for key, df in self.debt_data.items():
            if isinstance(df, pd.DataFrame) and 'Country Code' in df.columns:
                country_df = df[df['Country Code'] == country_code]
                if not country_df.empty:
                    country_data['debt'][key] = country_df
                    
        return country_data
        
    def get_all_countries(self):
        """
        Get list of all available countries
        
        Returns:
            list: List of dictionaries with country codes and names
        """
        countries = []
        
        if 'regions' in self.sustainability_data:
            regions_df = self.sustainability_data['regions']
            # Remove NaN rows
            regions_df = regions_df.dropna(subset=['area_id'])
            
            for _, row in regions_df.iterrows():
                countries.append({
                    'code': row['area_id'],
                    'name': row['area_name'],
                    'region': row['Region']
                })
                
        return countries