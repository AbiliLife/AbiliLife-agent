"""
Tools for Abby Agent
Provides functions for retrieving and filtering accessible services data.
"""

import json
from pathlib import Path
from typing import List, Dict, Any, Optional


def load_services() -> List[Dict[str, Any]]:
    """
    Load accessibility services from JSON file.
    
    Returns:
        List of service dictionaries
    """
    data_file = Path(__file__).parent / "data" / "accessible_services.json"
    try:
        with open(data_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Warning: Data file {data_file} not found.")
        return []


def format_services(services: List[Dict[str, Any]]) -> str:
    """
    Format service results into a readable string.
    
    Args:
        services: List of service dictionaries
        
    Returns:
        Formatted string for display
    """
    if not services:
        return "No services found matching your criteria."
    
    result = []
    for idx, service in enumerate(services, 1):
        name = service.get('name', 'Unknown')
        service_type = service.get('type', 'Service')
        city = service.get('city', 'Unknown')
        rating = service.get('accessibility_rating', 0)
        features = service.get('features', [])
        contact = service.get('contact', '')
        description = service.get('description', '')
        
        service_text = f"\n{idx}. {name} ({service_type})"
        service_text += f"\n   Location: {city}"
        service_text += f"\n   Accessibility Rating: {rating}/5.0"
        
        if features:
            feature_list = ', '.join(features[:3])
            service_text += f"\n   Features: {feature_list}"
        
        if description:
            service_text += f"\n   Description: {description}"
        
        if contact:
            service_text += f"\n   Contact: {contact}"
        
        result.append(service_text)
    
    return '\n'.join(result)


def get_services_by_city(city: str, min_rating: float = 4.0) -> str:
    """
    Find accessible services in a specific city.
    
    Args:
        city: City name to search in (e.g., 'Nairobi', 'Kisumu')
        min_rating: Minimum accessibility rating (default: 4.0)
        
    Returns:
        Formatted string with matching services
    """
    services = load_services()
    
    # Filter by city (case-insensitive) and minimum rating
    filtered = [
        s for s in services
        if s.get('city', '').lower() == city.lower()
        and s.get('accessibility_rating', 0) >= min_rating
    ]
    
    # Sort by rating (descending)
    filtered.sort(key=lambda x: x.get('accessibility_rating', 0), reverse=True)
    
    return format_services(filtered)


def get_services_by_type(service_type: str, city: Optional[str] = None, min_rating: float = 4.0) -> str:
    """
    Find accessible services by type (Healthcare, Employment, Transport, Education, Marketplace).
    
    Args:
        service_type: Type of service (e.g., 'Healthcare', 'Employment')
        city: Optional city filter
        min_rating: Minimum accessibility rating (default: 4.0)
        
    Returns:
        Formatted string with matching services
    """
    services = load_services()
    
    # Filter by type and rating
    filtered = [
        s for s in services
        if s.get('type', '').lower() == service_type.lower()
        and s.get('accessibility_rating', 0) >= min_rating
    ]
    
    # Optional city filter
    if city:
        filtered = [
            s for s in filtered
            if s.get('city', '').lower() == city.lower()
        ]
    
    # Sort by rating (descending)
    filtered.sort(key=lambda x: x.get('accessibility_rating', 0), reverse=True)
    
    return format_services(filtered)


def get_services_by_feature(feature: str, city: Optional[str] = None) -> str:
    """
    Find services offering a specific accessibility feature.
    
    Args:
        feature: Accessibility feature (e.g., 'wheelchair_accessible', 'sign_language_support')
        city: Optional city filter
        
    Returns:
        Formatted string with matching services
    """
    services = load_services()
    
    # Filter by feature (case-insensitive)
    filtered = [
        s for s in services
        if feature.lower() in [f.lower() for f in s.get('features', [])]
    ]
    
    # Optional city filter
    if city:
        filtered = [
            s for s in filtered
            if s.get('city', '').lower() == city.lower()
        ]
    
    # Sort by rating (descending)
    filtered.sort(key=lambda x: x.get('accessibility_rating', 0), reverse=True)
    
    return format_services(filtered)


def get_all_cities() -> str:
    """
    Get list of all available cities.
    
    Returns:
        Comma-separated list of city names
    """
    services = load_services()
    cities = sorted(set(s.get('city') for s in services if s.get('city')))
    return f"Available cities: {', '.join(cities)}"


def get_all_service_types() -> str:
    """
    Get list of all available service types.
    
    Returns:
        Comma-separated list of service types
    """
    services = load_services()
    types = sorted(set(s.get('type') for s in services if s.get('type')))
    return f"Available service types: {', '.join(types)}"
