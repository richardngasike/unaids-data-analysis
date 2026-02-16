"""
PDF Generator Module
Creates professional PDF reports with visualizations
"""

from reportlab.lib.pagesizes import A4, letter
from reportlab.lib.units import inch, cm
from reportlab.platypus import (SimpleDocTemplate, Table, TableStyle, Paragraph, 
                                Spacer, PageBreak, Image, KeepTogether)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from datetime import datetime
from pathlib import Path
import os


class PDFGenerator:
    """Generate professional PDF reports"""
    
    def __init__(self, output_dir, country_name, country_code):
        """
        Initialize PDF generator
        
        Args:
            output_dir (str): Directory to save PDF
            country_name (str): Full country name
            country_code (str): ISO3 country code
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.country_name = country_name
        self.country_code = country_code
        
        # Define filename
        date_str = datetime.now().strftime('%Y-%m')
        self.filename = f"{country_code}_Executive_Summary_{date_str}.pdf"
        self.filepath = self.output_dir / self.filename
        
        # Setup styles
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
        
        # Page elements
        self.elements = []
        
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2E86AB'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Subtitle style
        self.styles.add(ParagraphStyle(
            name='CustomSubtitle',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#2E86AB'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))
        
        # Section header style
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading3'],
            fontSize=14,
            textColor=colors.HexColor('#A23B72'),
            spaceAfter=10,
            spaceBefore=15,
            fontName='Helvetica-Bold'
        ))
        
        # Body text style
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['BodyText'],
            fontSize=10,
            alignment=TA_JUSTIFY,
            spaceAfter=6
        ))
        
        # Caption style
        self.styles.add(ParagraphStyle(
            name='Caption',
            parent=self.styles['Normal'],
            fontSize=9,
            textColor=colors.HexColor('#6C757D'),
            alignment=TA_CENTER,
            spaceAfter=15,
            italic=True
        ))
        
    def add_cover_page(self, region=None):
        """Add cover page to the report"""
        
        # Title
        title = Paragraph(
            "HIV Sustainability Planning: Analytical Resource",
            self.styles['CustomTitle']
        )
        self.elements.append(title)
        self.elements.append(Spacer(1, 0.3 * inch))
        
        # Country name
        country_title = Paragraph(
            f"<b>{self.country_name}</b>",
            self.styles['CustomTitle']
        )
        self.elements.append(country_title)
        self.elements.append(Spacer(1, 0.5 * inch))
        
        # Subtitle
        subtitle = Paragraph(
            "Country Profile: Executive Summary",
            self.styles['CustomSubtitle']
        )
        self.elements.append(subtitle)
        self.elements.append(Spacer(1, 0.2 * inch))
        
        # Version info
        version = Paragraph(
            f"Version: {datetime.now().strftime('%B %Y')}",
            self.styles['CustomSubtitle']
        )
        self.elements.append(version)
        self.elements.append(Spacer(1, 1 * inch))
        
        # Context box
        if region:
            context_data = [
                ['Region', region],
                ['Country Code', self.country_code],
                ['Report Date', datetime.now().strftime('%B %d, %Y')]
            ]
            
            context_table = Table(context_data, colWidths=[2 * inch, 3 * inch])
            context_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E9ECEF')),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 11),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('TOPPADDING', (0, 0), (-1, -1), 12),
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#DEE2E6'))
            ]))
            
            self.elements.append(context_table)
            self.elements.append(Spacer(1, 0.5 * inch))
        
        # Description
        description_text = """
        This HIV Analytics for Sustainability Planning country profile executive summary provides 
        a concise yet broad overview of an array of critical measures and indicators related to 
        the country's HIV response. These include data tables and graphics describing the 
        characteristics of the country's HIV epidemic, along with key fiscal and macroeconomic 
        metrics, and broader health systems spending figures. The executive summary has been 
        crafted to offer a quick and accessible understanding of these key metrics to inform 
        strategic planning.
        """
        
        description = Paragraph(description_text, self.styles['CustomBody'])
        self.elements.append(description)
        self.elements.append(Spacer(1, 0.5 * inch))
        
        # Attribution
        attribution_text = """
        This resource has been developed through the aegis of the HIV Resource Alignment 
        initiative, which is a joint collaboration between the US President's Emergency Plan 
        for AIDS Relief (PEPFAR), the Global Fund for AIDS, Tuberculosis, and Malaria (the 
        Global Fund), and the United Nations Joint Programme on HIV/AIDS (UNAIDS).
        """
        
        attribution = Paragraph(attribution_text, self.styles['CustomBody'])
        self.elements.append(attribution)
        
        self.elements.append(PageBreak())
        
    def add_section_header(self, title):
        """Add a section header"""
        header = Paragraph(title, self.styles['SectionHeader'])
        self.elements.append(Spacer(1, 0.2 * inch))
        self.elements.append(header)
        
    def add_text(self, text, style='CustomBody'):
        """Add a paragraph of text"""
        para = Paragraph(text, self.styles[style])
        self.elements.append(para)
        self.elements.append(Spacer(1, 0.1 * inch))
        
    def add_chart(self, image_path, caption=None, width=6 * inch, height=None):
        """
        Add a chart image to the PDF
        
        Args:
            image_path (str): Path to the image file
            caption (str): Caption for the image
            width (float): Image width
            height (float): Image height (auto if None)
        """
        if not os.path.exists(image_path):
            print(f"Warning: Image not found: {image_path}")
            return
        
        # Calculate height maintaining aspect ratio if not provided
        if height is None:
            img = Image(image_path)
            aspect = img.imageHeight / img.imageWidth
            height = width * aspect
        
        # Create image
        img = Image(image_path, width=width, height=height)
        
        # Add image and caption together
        elements_to_keep = [img]
        
        if caption:
            cap = Paragraph(caption, self.styles['Caption'])
            elements_to_keep.append(cap)
        
        # Keep image and caption together
        self.elements.append(KeepTogether(elements_to_keep))
        self.elements.append(Spacer(1, 0.2 * inch))
        
    def add_table(self, data, col_widths=None, style=None):
        """
        Add a table to the PDF
        
        Args:
            data (list): 2D list of table data
            col_widths (list): List of column widths
            style (TableStyle): Custom table style
        """
        if not col_widths:
            col_widths = [1.5 * inch] * len(data[0])
        
        table = Table(data, colWidths=col_widths)
        
        if not style:
            style = TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2E86AB')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 10),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#DEE2E6')),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8F9FA')])
            ])
        
        table.setStyle(style)
        self.elements.append(table)
        self.elements.append(Spacer(1, 0.2 * inch))
        
    def add_key_metrics_table(self, metrics):
        """
        Add a key metrics summary table
        
        Args:
            metrics (dict): Dictionary of metric name: value pairs
        """
        data = [['Indicator', 'Value']]
        
        for key, value in metrics.items():
            if isinstance(value, float):
                data.append([key, f"{value:.2f}"])
            else:
                data.append([key, str(value)])
        
        self.add_table(data, col_widths=[4 * inch, 2 * inch])
        
    def add_page_break(self):
        """Add a page break"""
        self.elements.append(PageBreak())
        
    def build(self):
        """Build the PDF document"""
        
        # Create PDF
        doc = SimpleDocTemplate(
            str(self.filepath),
            pagesize=A4,
            rightMargin=0.75 * inch,
            leftMargin=0.75 * inch,
            topMargin=0.75 * inch,
            bottomMargin=0.75 * inch
        )
        
        # Build PDF
        doc.build(self.elements, onFirstPage=self._add_header_footer, 
                 onLaterPages=self._add_header_footer)
        
        print(f"PDF generated successfully: {self.filepath}")
        return str(self.filepath)
        
    def _add_header_footer(self, canvas, doc):
        """Add header and footer to each page"""
        canvas.saveState()
        
        # Footer
        footer_text = f"{self.country_name} - HIV Sustainability Profile | Page {doc.page}"
        canvas.setFont('Helvetica', 9)
        canvas.setFillColor(colors.HexColor('#6C757D'))
        canvas.drawString(
            0.75 * inch,
            0.5 * inch,
            footer_text
        )
        
        # Date in footer
        date_text = datetime.now().strftime('%B %Y')
        canvas.drawRightString(
            A4[0] - 0.75 * inch,
            0.5 * inch,
            date_text
        )
        
        canvas.restoreState()