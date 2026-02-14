"""
Utility functions for extracting and removing metadata from PDF files
"""
from PyPDF2 import PdfReader, PdfWriter
import os

def extract_pdf_metadata(file_path):
    """
    Extract metadata from PDF files
    Returns a dictionary of metadata found
    """
    metadata = {
        'author': None,
        'creator': None,
        'producer': None,
        'subject': None,
        'title': None,
        'creation_date': None,
        'modification_date': None,
        'other_metadata': {}
    }
    
    try:
        reader = PdfReader(file_path)
        pdf_info = reader.metadata
        
        if pdf_info:
            # Extract standard metadata fields
            metadata['author'] = pdf_info.get('/Author', None)
            metadata['creator'] = pdf_info.get('/Creator', None)
            metadata['producer'] = pdf_info.get('/Producer', None)
            metadata['subject'] = pdf_info.get('/Subject', None)
            metadata['title'] = pdf_info.get('/Title', None)
            metadata['creation_date'] = pdf_info.get('/CreationDate', None)
            metadata['modification_date'] = pdf_info.get('/ModDate', None)
            
            # Get other metadata fields
            for key, value in pdf_info.items():
                if key not in ['/Author', '/Creator', '/Producer', '/Subject', '/Title', '/CreationDate', '/ModDate']:
                    metadata['other_metadata'][key] = str(value)
        
        # Add page count
        metadata['num_pages'] = len(reader.pages)
        
    except Exception as e:
        print(f"Error extracting PDF metadata: {str(e)}")
    
    return metadata

def remove_pdf_metadata(input_path, output_path):
    """
    Remove all metadata from PDF and save cleaned version
    """
    try:
        reader = PdfReader(input_path)
        writer = PdfWriter()
        
        # Copy all pages to new PDF without metadata
        for page in reader.pages:
            writer.add_page(page)
        
        # Write the cleaned PDF
        with open(output_path, 'wb') as output_file:
            writer.write(output_file)
        
        return True
    except Exception as e:
        print(f"Error removing PDF metadata: {str(e)}")
        return False