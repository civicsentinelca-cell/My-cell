import textwrap
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import LETTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import qrcode
from PIL import Image as PILImage
import io

# ============================================================================
# MOVIE PROP LICENSE GENERATOR - NOT A REAL GOVERNMENT DOCUMENT
# For theatrical/film production use only. Not valid for any legal purpose.
# ============================================================================

# Business Details
BUSINESS_NAME = "SUNSET 3084"
DBA = "Sunset 3084 Transportation Services"
ADDRESS = "1427 Magnolia Avenue, Suite 204"
CITY = "Riverside"
STATE = "CA"
ZIP = "92503"
ESTABLISHMENT_DATE = "September 15, 2024"
LICENSE_NUMBER = "RIV-T-2024-3084-77192"  # Transportation specific format
EIN = "87-4921736"
OWNER_NAME = "Gabriel Lopez"
EMAIL = "gabriel@sunset3084.com"
PHONE = "(951) 867-5309"
NAICS = "484110 - General Freight Trucking, Local"
BUSINESS_TYPE = "Transportation & Logistics"

def create_pdf_license(filename="sunset_3084_transportation_license.pdf", add_watermark=True):
    """
    Creates a realistic-looking transportation business license PDF for film/theatrical use.
    
    Args:
        filename: Output PDF filename
        add_watermark: If True, adds "PROP" watermark to document
    """
    doc = SimpleDocTemplate(
        filename,
        pagesize=LETTER,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Title'],
        fontName='Helvetica-Bold',
        fontSize=26,
        textColor=colors.HexColor('#1a3c5e'),
        spaceAfter=30,
        alignment=1
    )
    
    header_style = ParagraphStyle(
        'HeaderStyle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=16,
        textColor=colors.HexColor('#2c5282'),
        spaceAfter=12,
        alignment=1
    )
    
    normal_style = ParagraphStyle(
        'NormalStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        textColor=colors.black,
        spaceAfter=8
    )
    
    seal_style = ParagraphStyle(
        'SealStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        textColor=colors.HexColor('#9b2c2c'),
        alignment=1
    )
    
    story = []
    
    # Optional watermark
    if add_watermark:
        watermark = ParagraphStyle(
            'Watermark',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=48,
            textColor=colors.HexColor('cccccc'),
            alignment=1,
            textTransform='uppercase'
        )
        story.append(Paragraph("PROP / NOT VALID", watermark))
        story.append(Spacer(1, 0.3*inch))
    
    # Header
    story.append(Paragraph("CITY OF RIVERSIDE", header_style))
    story.append(Paragraph("Department of Business & Economic Development", normal_style))
    story.append(Paragraph("Division of Transportation Licensing", normal_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Main Title
    story.append(Paragraph("OFFICIAL BUSINESS LICENSE", title_style))
    story.append(Paragraph(f"Transportation Services • License No: <b>{LICENSE_NUMBER}</b>", 
                          ParagraphStyle('LicenseNum', parent=normal_style, fontSize=14, alignment=1)))
    story.append(Spacer(1, 0.5*inch))
    
    # Business Information Table
    data = [
        ["Business Name:", BUSINESS_NAME],
        ["Doing Business As:", DBA],
        ["Physical Address:", f"{ADDRESS}\n{CITY}, {STATE} {ZIP}"],
        ["Owner:", OWNER_NAME],
        ["EIN:", EIN],
        ["NAICS Code:", NAICS],
        ["Business Type:", BUSINESS_TYPE],
        ["License Issue Date:", "September 20, 2024"],
        ["Establishment Date:", ESTABLISHMENT_DATE],
        ["Expiration Date:", "December 31, 2025"],
        ["Contact Email:", EMAIL],
        ["Phone:", PHONE]
    ]
    
    table = Table(data, colWidths=[2.4*inch, 4.3*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f0f4f8')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
        ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#2c5282')),
        ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#1a3c5e')),
    ]))
    story.append(table)
    story.append(Spacer(1, 0.7*inch))
    
    # Official Statement
    statement = f"""
    This certifies that <b>{BUSINESS_NAME}</b> operating as <b>{DBA}</b> and owned by 
    <b>{OWNER_NAME}</b> (EIN: {EIN}) is duly licensed to conduct transportation and 
    logistics services within the City of Riverside, California. 
    This license is issued pursuant to Riverside Municipal Code Chapter 5.04 and 
    California Vehicle Code provisions for commercial transportation operations.
    """
    story.append(Paragraph(statement, normal_style))
    story.append(Spacer(1, 0.5*inch))
    
    # Signature Block
    sig_data = [
        ["", "", ""],
        ["", "Maria Elena Vargas", ""],
        ["", "Director of Business & Transportation Licensing", ""],
        ["", "Issued: September 20, 2024", ""]
    ]
    
    sig_table = Table(sig_data, colWidths=[2*inch, 3.5*inch, 1.5*inch])
    sig_table.setStyle(TableStyle([
        ('ALIGN', (1, 1), (1, 3), 'CENTER'),
        ('FONTNAME', (1, 1), (1, 1), 'Helvetica-Bold'),
        ('LINEABOVE', (1, 1), (1, 1), 1, colors.black),
        ('FONTSIZE', (1, 2), (1, 2), 10),
        ('TEXTCOLOR', (1, 2), (1, 2), colors.HexColor('#555555')),
    ]))
    story.append(sig_table)
    
    # Official Seal
    story.append(Spacer(1, 0.4*inch))
    story.append(Paragraph("◉ OFFICIAL CITY SEAL ◉", seal_style))
    story.append(Paragraph("<i>City of Riverside • Founded 1870 • Transportation Division • Seal of Authenticity</i>", 
                          ParagraphStyle('SealSmall', parent=normal_style, alignment=1, fontSize=9)))
    
    # QR Code for verification
    qr = qrcode.QRCode(version=1, box_size=3, border=2)
    qr.add_data(f"https://riversideca.gov/verify/trans/{LICENSE_NUMBER}")
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color="#1a3c5e", back_color="white")
    qr_buffer = io.BytesIO()
    qr_img.save(qr_buffer, format='PNG')
    qr_buffer.seek(0)
    
    story.append(Spacer(1, 0.3*inch))
    story.append(Image(qr_buffer, width=1.4*inch, height=1.4*inch))
    
    # Footer
    footer_text = f"""
    <font color="#666666">This is an official digitally issued document. EIN {EIN} has been verified with the IRS for tax purposes. 
    For verification please scan the QR code or visit riversideca.gov/business-license. 
    This license must be displayed at the place of business and carried in all vehicles. 
    Unauthorized duplication or alteration is prohibited under Riverside Municipal Code.</font>
    """
    story.append(Spacer(1, 0.8*inch))
    story.append(Paragraph(footer_text, ParagraphStyle('FooterStyle', parent=normal_style, fontSize=8, alignment=1)))
    
    doc.build(story)
    print(f"✅ PDF Transportation Business License generated: {filename}")

def create_variants():
    """Generate multiple versions for different scenes/angles."""
    variants = [
        ("sunset_3084_transportation_license.pdf", True),   # With watermark
        ("sunset_3084_transportation_license_clean.pdf", False),  # Clean version for close-ups
    ]
    
    for filename, watermark in variants:
        create_pdf_license(filename, add_watermark=watermark)

# Generate the main PDF
create_pdf_license()

# Generate variants
print("\nGenerating additional variants for filming...")
create_variants()

print("\n" + "="*85)
print("📽️  PROP DOCUMENT READY FOR FILMING")
print("="*85)
print("""
Files generated:
  • sunset_3084_transportation_license.pdf (with "PROP" watermark - recommended)
  • sunset_3084_transportation_license_clean.pdf (clean version for close-ups)

Filming Tips:
  • Use the watermarked version in wide/medium shots
  • Use the clean version for tight close-ups on the license
  • Print on slightly aged/cream paper for authenticity
  • Consider slightly crumpling edges for worn look
  • Use proper lighting to show the security QR code
  • Audio: QR code can be scanned by actors to add realism
  
Props Department Notes:
  • Document clearly marked as movie prop
  • Keep digital originals for reshoots
  • Consider printing on specialty paper stock
  • Add coffee stain/wear marks for period authenticity
""")
