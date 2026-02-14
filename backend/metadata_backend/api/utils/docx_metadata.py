"""
Utility functions for extracting and removing metadata from DOCX files
"""
from docx import Document
import os

def extract_docx_metadata(file_path):
    """
    Extract metadata from DOCX files
    Returns a dictionary of metadata found
    """
    metadata = {
        'author': None,
        'category': None,
        'comments': None,
        'content_status': None,
        'created': None,
        'identifier': None,
        'keywords': None,
        'language': None,
        'last_modified_by': None,
        'last_printed': None,
        'modified': None,
        'revision': None,
        'subject': None,
        'title': None,
        'version': None,
        'other_metadata': {}
    }
    
    try:
        doc = Document(file_path)
        core_properties = doc.core_properties
        
        # Extract standard metadata
        metadata['author'] = core_properties.author
        metadata['category'] = core_properties.category
        metadata['comments'] = core_properties.comments
        metadata['content_status'] = core_properties.content_status
        metadata['created'] = str(core_properties.created) if core_properties.created else None
        metadata['identifier'] = core_properties.identifier
        metadata['keywords'] = core_properties.keywords
        metadata['language'] = core_properties.language
        metadata['last_modified_by'] = core_properties.last_modified_by
        metadata['last_printed'] = str(core_properties.last_printed) if core_properties.last_printed else None
        metadata['modified'] = str(core_properties.modified) if core_properties.modified else None
        metadata['revision'] = core_properties.revision
        metadata['subject'] = core_properties.subject
        metadata['title'] = core_properties.title
        metadata['version'] = core_properties.version
        
    except Exception as e:
        print(f"Error extracting DOCX metadata: {str(e)}")
    
    return metadata

def remove_docx_metadata(input_path, output_path):
    """
    Remove all metadata from DOCX and save cleaned version
    """
    try:
        doc = Document(input_path)
        
        # Clear all core properties
        core_properties = doc.core_properties
        core_properties.author = ''
        core_properties.category = ''
        core_properties.comments = ''
        core_properties.content_status = ''
        core_properties.identifier = ''
        core_properties.keywords = ''
        core_properties.language = ''
        core_properties.last_modified_by = ''
        core_properties.subject = ''
        core_properties.title = ''
        core_properties.version = ''
        
        # Save cleaned document
        doc.save(output_path)
        
        return True
    except Exception as e:
        print(f"Error removing DOCX metadata: {str(e)}")
        return False