"""
Utility functions for extracting and removing metadata from images
"""
from PIL import Image
import piexif
import os
from datetime import datetime

def extract_image_metadata(file_path):
    """
    Extract metadata from image files (JPEG, PNG, etc.)
    Returns a dictionary of metadata found
    """
    metadata = {
        'gps_coordinates': None,
        'device_info': {},
        'software_info': None,
        'datetime_original': None,
        'author': None,
        'copyright': None,
        'other_metadata': {}
    }
    
    try:
        img = Image.open(file_path)
        
        # Get basic image info
        metadata['format'] = img.format
        metadata['size'] = f"{img.width}x{img.height}"
        metadata['mode'] = img.mode
        
        # Extract EXIF data if available
        if hasattr(img, '_getexif') and img._getexif() is not None:
            exif_data = img._getexif()
            
            # Common EXIF tags
            exif_tags = {
                271: 'make',  # Camera manufacturer
                272: 'model',  # Camera model
                305: 'software',  # Software used
                306: 'datetime',  # Date and time
                315: 'artist',  # Artist/Author
                33432: 'copyright',  # Copyright
                34853: 'gps_info'  # GPS data
            }
            
            for tag_id, tag_name in exif_tags.items():
                if tag_id in exif_data:
                    value = exif_data[tag_id]
                    
                    if tag_name == 'gps_info':
                        gps_data = extract_gps_from_exif(value)
                        if gps_data:
                            metadata['gps_coordinates'] = gps_data
                    elif tag_name in ['make', 'model']:
                        metadata['device_info'][tag_name] = value
                    elif tag_name == 'software':
                        metadata['software_info'] = value
                    elif tag_name == 'datetime':
                        metadata['datetime_original'] = value
                    elif tag_name == 'artist':
                        metadata['author'] = value
                    elif tag_name == 'copyright':
                        metadata['copyright'] = value
                    else:
                        metadata['other_metadata'][tag_name] = str(value)
        
        # Try piexif for more detailed EXIF extraction
        try:
            exif_dict = piexif.load(file_path)
            
            # Extract GPS coordinates
            if 'GPS' in exif_dict and exif_dict['GPS']:
                gps_info = exif_dict['GPS']
                if piexif.GPSIFD.GPSLatitude in gps_info and piexif.GPSIFD.GPSLongitude in gps_info:
                    lat = convert_to_degrees(gps_info[piexif.GPSIFD.GPSLatitude])
                    lon = convert_to_degrees(gps_info[piexif.GPSIFD.GPSLongitude])
                    
                    lat_ref = gps_info.get(piexif.GPSIFD.GPSLatitudeRef, b'N').decode()
                    lon_ref = gps_info.get(piexif.GPSIFD.GPSLongitudeRef, b'E').decode()
                    
                    if lat_ref == 'S':
                        lat = -lat
                    if lon_ref == 'W':
                        lon = -lon
                    
                    metadata['gps_coordinates'] = {
                        'latitude': lat,
                        'longitude': lon,
                        'coordinates_string': f"{lat}, {lon}"
                    }
            
            # Extract device information
            if '0th' in exif_dict:
                exif_0th = exif_dict['0th']
                if piexif.ImageIFD.Make in exif_0th:
                    metadata['device_info']['make'] = exif_0th[piexif.ImageIFD.Make].decode()
                if piexif.ImageIFD.Model in exif_0th:
                    metadata['device_info']['model'] = exif_0th[piexif.ImageIFD.Model].decode()
                if piexif.ImageIFD.Software in exif_0th:
                    metadata['software_info'] = exif_0th[piexif.ImageIFD.Software].decode()
                if piexif.ImageIFD.Artist in exif_0th:
                    metadata['author'] = exif_0th[piexif.ImageIFD.Artist].decode()
                if piexif.ImageIFD.Copyright in exif_0th:
                    metadata['copyright'] = exif_0th[piexif.ImageIFD.Copyright].decode()
            
            # Extract date/time information
            if 'Exif' in exif_dict and piexif.ExifIFD.DateTimeOriginal in exif_dict['Exif']:
                metadata['datetime_original'] = exif_dict['Exif'][piexif.ExifIFD.DateTimeOriginal].decode()
        
        except Exception as e:
            print(f"Error extracting EXIF with piexif: {str(e)}")
        
    except Exception as e:
        print(f"Error extracting image metadata: {str(e)}")
    
    return metadata

def convert_to_degrees(value):
    """
    Convert GPS coordinates to degrees
    """
    d = float(value[0][0]) / float(value[0][1])
    m = float(value[1][0]) / float(value[1][1])
    s = float(value[2][0]) / float(value[2][1])
    
    return d + (m / 60.0) + (s / 3600.0)

def extract_gps_from_exif(gps_info):
    """
    Extract GPS coordinates from EXIF GPS info
    """
    try:
        if 1 in gps_info and 2 in gps_info and 3 in gps_info and 4 in gps_info:
            lat = convert_to_degrees(gps_info[2])
            lon = convert_to_degrees(gps_info[4])
            
            if gps_info[1] == 'S':
                lat = -lat
            if gps_info[3] == 'W':
                lon = -lon
            
            return {
                'latitude': lat,
                'longitude': lon,
                'coordinates_string': f"{lat}, {lon}"
            }
    except Exception as e:
        print(f"Error extracting GPS: {str(e)}")
    
    return None

def remove_image_metadata(input_path, output_path):
    """
    Remove all metadata from image and save cleaned version
    """
    try:
        img = Image.open(input_path)
        
        # Remove EXIF data
        data = list(img.getdata())
        image_without_exif = Image.new(img.mode, img.size)
        image_without_exif.putdata(data)
        
        # Save without metadata
        image_without_exif.save(output_path, quality=95)
        
        return True
    except Exception as e:
        print(f"Error removing image metadata: {str(e)}")
        return False