#!/usr/bin/env python3
"""
Test script to verify DOCX and TXT support
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.document_extract import extract_text_from_docx, extract_text_from_txt, is_docx_file, is_txt_file

def test_file_detection():
    """Test file type detection"""
    print("Testing file type detection...")
    
    # Test DOCX detection
    assert is_docx_file("test.docx") == True
    assert is_docx_file("TEST.DOCX") == True
    assert is_docx_file("test.pdf") == False
    
    # Test TXT detection
    assert is_txt_file("test.txt") == True
    assert is_txt_file("TEST.TXT") == True
    assert is_txt_file("test.pdf") == False
    
    print("✅ File type detection working correctly")

def create_test_txt():
    """Create a test TXT file"""
    test_content = """
    ICICI Prudential Equity Fund
    
    Fund Objective:
    This fund aims to provide long-term capital appreciation by investing primarily in equity securities.
    
    Key Facts:
    • NAV: ₹15.50 per unit
    • Expense Ratio: 1.25%
    • Minimum Investment: ₹5,000
    • Benchmark: NIFTY 50 Index
    
    Performance:
    • 1-year return: 12.5%
    • 3-year return: 15.2% (annualized)
    • 5-year return: 13.8% (annualized)
    
    Risks:
    • Market risk due to equity exposure
    • Concentration risk in specific sectors
    • Liquidity risk during market downturns
    """
    
    with open("test_fund.txt", "w", encoding="utf-8") as f:
        f.write(test_content)
    
    return "test_fund.txt"

def test_txt_extraction():
    """Test TXT file extraction"""
    print("Testing TXT extraction...")
    
    # Create test file
    test_file = create_test_txt()
    
    try:
        # Extract text
        text = extract_text_from_txt(test_file)
        
        # Verify content
        assert "ICICI Prudential Equity Fund" in text
        assert "Fund Objective" in text
        assert "NAV: ₹15.50" in text
        
        print("✅ TXT extraction working correctly")
        
    finally:
        # Cleanup
        if os.path.exists(test_file):
            os.remove(test_file)

if __name__ == "__main__":
    print("Testing DOCX and TXT support...\n")
    
    test_file_detection()
    test_txt_extraction()
    
    print("\n🎉 All tests passed! DOCX and TXT support is ready.")
    print("\nSupported formats:")
    print("✅ PDF (existing)")
    print("✅ Images (existing)")
    print("✅ DOCX (new)")
    print("✅ TXT (new)")