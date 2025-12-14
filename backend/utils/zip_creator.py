import zipfile
import os
from datetime import datetime

def create_certificates_zip(generated_pdfs_folder, output_folder):
    """
    Create a single certificates.zip file from the generated PDFs folder
    
    Args:
        generated_pdfs_folder (str): Path to the folder containing generated PDFs
        output_folder (str): Folder to save the generated zip file
    
    Returns:
        str: Path to the created zip file
    """
    try:
        # Generate zip filename
        zip_filename = "certificates.zip"
        zip_path = os.path.join(output_folder, zip_filename)
        
        # Create zip file
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # Add all PDF files from the generated_pdfs folder
            for root, dirs, files in os.walk(generated_pdfs_folder):
                for file in files:
                    if file.lower().endswith('.pdf'):
                        file_path = os.path.join(root, file)
                        # Add file to zip with just the filename (no folder structure)
                        zipf.write(file_path, file)
        
        return zip_path
        
    except Exception as e:
        raise Exception(f"Error creating certificates zip: {str(e)}")

def create_zip_file(pdf_paths, output_folder):
    """
    Create a zip file containing all the generated PDFs
    
    Args:
        pdf_paths (list): List of paths to PDF files to include in the zip
        output_folder (str): Folder to save the generated zip file
    
    Returns:
        str: Path to the created zip file
    """
    try:
        # Generate zip filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        zip_filename = f"certificates_{timestamp}.zip"
        zip_path = os.path.join(output_folder, zip_filename)
        
        # Create zip file
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for pdf_path in pdf_paths:
                if os.path.exists(pdf_path):
                    # Get just the filename for the zip entry
                    filename = os.path.basename(pdf_path)
                    zipf.write(pdf_path, filename)
                else:
                    print(f"Warning: PDF file not found: {pdf_path}")
        
        return zip_path
        
    except Exception as e:
        raise Exception(f"Error creating zip file: {str(e)}")

def create_zip_from_folder(folder_path, output_folder, zip_name=None):
    """
    Create a zip file from all files in a folder
    
    Args:
        folder_path (str): Path to the folder containing files to zip
        output_folder (str): Folder to save the generated zip file
        zip_name (str): Optional custom name for the zip file
    
    Returns:
        str: Path to the created zip file
    """
    try:
        if not zip_name:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            zip_name = f"files_{timestamp}.zip"
        
        zip_path = os.path.join(output_folder, zip_name)
        
        # Create zip file
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(folder_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    # Get relative path for the zip entry
                    arcname = os.path.relpath(file_path, folder_path)
                    zipf.write(file_path, arcname)
        
        return zip_path
        
    except Exception as e:
        raise Exception(f"Error creating zip from folder: {str(e)}")

def extract_zip_file(zip_path, extract_to):
    """
    Extract a zip file to a specified directory
    
    Args:
        zip_path (str): Path to the zip file to extract
        extract_to (str): Directory to extract files to
    
    Returns:
        list: List of extracted file paths
    """
    try:
        extracted_files = []
        
        with zipfile.ZipFile(zip_path, 'r') as zipf:
            zipf.extractall(extract_to)
            extracted_files = zipf.namelist()
        
        return extracted_files
        
    except Exception as e:
        raise Exception(f"Error extracting zip file: {str(e)}")

def get_zip_info(zip_path):
    """
    Get information about a zip file
    
    Args:
        zip_path (str): Path to the zip file
    
    Returns:
        dict: Information about the zip file
    """
    try:
        with zipfile.ZipFile(zip_path, 'r') as zipf:
            file_list = zipf.namelist()
            total_size = sum(info.file_size for info in zipf.infolist())
            compressed_size = os.path.getsize(zip_path)
            
            return {
                'file_count': len(file_list),
                'files': file_list,
                'total_uncompressed_size': total_size,
                'compressed_size': compressed_size,
                'compression_ratio': round((1 - compressed_size / total_size) * 100, 2) if total_size > 0 else 0
            }
            
    except Exception as e:
        raise Exception(f"Error getting zip info: {str(e)}")
