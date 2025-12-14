import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import black
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from io import BytesIO
import tempfile

def overlay_name_on_template(template_path, output_path, name, x, y, font_size=12, font_path=None):
    """
    Overlay a name on a template PDF at given coordinates
    
    Args:
        template_path (str): Path to the template PDF file
        output_path (str): Path where the output PDF will be saved
        name (str): Name to overlay on the template
        x (float): X coordinate for the name
        y (float): Y coordinate for the name
        font_size (int): Font size for the name (default: 12)
        font_path (str): Optional path to custom font file
    
    Returns:
        str: Path to the generated PDF file
    """
    try:
        # Read the template PDF
        template_reader = PdfReader(template_path)
        template_page = template_reader.pages[0]
        
        # Create a new PDF with the overlay
        packet = BytesIO()
        can = canvas.Canvas(packet, pagesize=template_page.mediabox)
        
        # Register custom font if provided
        if font_path and os.path.exists(font_path):
            try:
                pdfmetrics.registerFont(TTFont('CustomFont', font_path))
                font_name = 'CustomFont'
            except Exception as e:
                print(f"Warning: Could not register custom font: {e}")
                font_name = 'Helvetica'
        else:
            font_name = 'Helvetica'
            print("Warning: Font file not found, using default Helvetica font")
        
        # Set font and draw the name
        can.setFont(font_name, font_size)
        can.setFillColor(black)
        can.drawString(x, y, name)
        can.save()
        
        # Move to the beginning of the StringIO buffer
        packet.seek(0)
        new_pdf = PdfReader(packet)
        
        # Create output PDF
        output_writer = PdfWriter()
        
        # Merge template with overlay
        template_page.merge_page(new_pdf.pages[0])
        output_writer.add_page(template_page)
        
        # Write to output file
        with open(output_path, 'wb') as output_file:
            output_writer.write(output_file)
        
        return output_path
        
    except Exception as e:
        raise Exception(f"Error overlaying name on template: {str(e)}")

def generate_certificate_pdf(certificate_data, template_path, output_folder, fonts_folder):
    """
    Generate a certificate PDF with the provided data (legacy function for compatibility)
    
    Args:
        certificate_data (dict): Dictionary containing certificate information
        template_path (str): Path to template image (optional)
        output_folder (str): Folder to save the generated PDF
        fonts_folder (str): Folder containing font files
    
    Returns:
        str: Path to the generated PDF file
    """
    try:
        # Extract certificate data
        recipient_name = certificate_data.get('name', '')
        course_name = certificate_data.get('course', '')
        completion_date = certificate_data.get('date', '')
        certificate_id = certificate_data.get('id', '')
        
        # Generate filename
        safe_name = "".join(c for c in recipient_name if c.isalnum() or c in (' ', '-', '_')).rstrip()
        filename = f"certificate_{safe_name}_{certificate_id}.pdf"
        filepath = os.path.join(output_folder, filename)
        
        # If template is provided, use overlay method
        if template_path and os.path.exists(template_path):
            # Use template with name overlay
            overlay_name_on_template(
                template_path, 
                filepath, 
                recipient_name, 
                x=300,  # Default coordinates
                y=400, 
                font_size=24,
                font_path=os.path.join(fonts_folder, 'times-new-roman.ttf') if os.path.exists(os.path.join(fonts_folder, 'times-new-roman.ttf')) else None
            )
        else:
            # Generate from scratch (fallback)
            c = canvas.Canvas(filepath, pagesize=A4)
            width, height = A4
            
            # Certificate title
            c.setFont('Helvetica-Bold', 36)
            c.setFillColor('blue')
            title = "CERTIFICATE OF COMPLETION"
            c.drawCentredText(width/2, height - 150, title)
            
            # Recipient name
            c.setFont('Helvetica-Bold', 28)
            c.setFillColor('red')
            c.drawCentredText(width/2, height - 320, recipient_name)
            
            # Course name
            if course_name:
                c.setFont('Helvetica', 20)
                c.setFillColor('blue')
                c.drawCentredText(width/2, height - 420, course_name)
            
            c.save()
        
        return filepath
        
    except Exception as e:
        raise Exception(f"Error generating PDF: {str(e)}")

def generate_batch_certificates(certificates_data, template_path, output_folder, fonts_folder):
    """
    Generate multiple certificates in batch
    
    Args:
        certificates_data (list): List of certificate data dictionaries
        template_path (str): Path to template image (optional)
        output_folder (str): Folder to save the generated PDFs
        fonts_folder (str): Folder containing font files
    
    Returns:
        list: List of paths to generated PDF files
    """
    generated_files = []
    
    for cert_data in certificates_data:
        try:
            pdf_path = generate_certificate_pdf(
                cert_data, 
                template_path, 
                output_folder, 
                fonts_folder
            )
            generated_files.append(pdf_path)
        except Exception as e:
            print(f"Error generating certificate for {cert_data.get('name', 'Unknown')}: {str(e)}")
            continue
    
    return generated_files
