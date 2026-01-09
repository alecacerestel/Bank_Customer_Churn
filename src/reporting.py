"""
Reporting utilities for generating business reports
"""
import pandas as pd
from typing import Dict, List
import json


def generate_text_report(data: Dict, title: str) -> str:
    """Generate formatted text report"""
    report = f"\n{'='*70}\n{title}\n{'='*70}\n\n"
    
    for key, value in data.items():
        if isinstance(value, float):
            report += f"{key.replace('_', ' ').title()}: {value:.2f}\n"
        elif isinstance(value, int):
            report += f"{key.replace('_', ' ').title()}: {value:,}\n"
        else:
            report += f"{key.replace('_', ' ').title()}: {value}\n"
    
    report += f"\n{'='*70}\n"
    return report


def export_to_json(data: Dict, filepath: str) -> None:
    """Export data to JSON file"""
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)


def create_markdown_report(sections: List[Dict]) -> str:
    """Create markdown formatted report"""
    md = "# Analysis Report\n\n"
    
    for section in sections:
        md += f"## {section['title']}\n\n"
        if 'content' in section:
            md += f"{section['content']}\n\n"
        if 'table' in section:
            md += section['table'].to_markdown() + "\n\n"
    
    return md
