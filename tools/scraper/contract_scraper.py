#!/usr/bin/env python3
"""
SaaSCUAD Contract Scraper
Fetches public SaaS contracts from government procurement databases

Sources:
1. USASpending.gov - Federal government contracts
2. SAM.gov - System for Award Management
3. State procurement portals (California, Texas, New York)
4. FOIA requests automation

Target: Salesforce contracts to seed initial dataset
"""

import requests
import json
import csv
import time
import os
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class USASpendingScraper:
    """
    Scrapes contracts from USASpending.gov API
    Free, public API with extensive federal contract data
    """
    
    BASE_URL = "https://api.usaspending.gov/api/v2"
    
    def __init__(self, output_dir: str = "./contracts"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
        
    def search_vendor_contracts(
        self, 
        vendor_name: str, 
        start_date: str = "2020-01-01",
        end_date: Optional[str] = None,
        min_amount: float = 10000.0
    ) -> List[Dict]:
        """
        Search for contracts from a specific vendor
        
        Args:
            vendor_name: Name of vendor (e.g., "Salesforce")
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format (defaults to today)
            min_amount: Minimum contract value in USD
            
        Returns:
            List of contract dictionaries
        """
        if end_date is None:
            end_date = datetime.now().strftime("%Y-%m-%d")
            
        logger.info(f"Searching for {vendor_name} contracts from {start_date} to {end_date}")
        
        # USASpending API endpoint for contract search
        url = f"{self.BASE_URL}/search/spending_by_award/"
        
        payload = {
            "filters": {
                "keywords": [vendor_name],
                "award_type_codes": ["A", "B", "C", "D"],  # Contract types
                "time_period": [
                    {
                        "start_date": start_date,
                        "end_date": end_date
                    }
                ],
                "award_amounts": [
                    {
                        "lower_bound": min_amount
                    }
                ]
            },
            "fields": [
                "Award ID",
                "Recipient Name", 
                "Start Date",
                "End Date",
                "Award Amount",
                "Awarding Agency",
                "Awarding Sub Agency",
                "Award Description",
                "Product or Service Code",
                "Product or Service Description",
                "Contract Pricing Type",
                "Place of Performance City",
                "Place of Performance State"
            ],
            "page": 1,
            "limit": 100,
            "sort": "Award Amount",
            "order": "desc"
        }
        
        try:
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            results = data.get("results", [])
            
            logger.info(f"Found {len(results)} contracts")
            return results
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching contracts: {e}")
            return []
    
    def get_contract_details(self, award_id: str) -> Optional[Dict]:
        """
        Fetch detailed information about a specific contract
        
        Args:
            award_id: USASpending award ID
            
        Returns:
            Detailed contract information or None if not found
        """
        url = f"{self.BASE_URL}/awards/{award_id}/"
        
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            logger.info(f"Retrieved details for award {award_id}")
            return data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching award details: {e}")
            return None
    
    def download_contract_documents(self, award_id: str) -> List[str]:
        """
        Download contract documents if available
        
        Args:
            award_id: USASpending award ID
            
        Returns:
            List of downloaded file paths
        """
        # Note: USASpending doesn't directly provide contract PDFs
        # This would need to be supplemented with FOIA requests
        # or direct agency procurement portals
        
        logger.warning(
            "Contract documents not directly available via USASpending API. "
            "Consider FOIA request or agency-specific portals."
        )
        return []
    
    def save_contracts_to_json(self, contracts: List[Dict], filename: str):
        """Save contracts to JSON file"""
        filepath = self.output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(contracts, f, indent=2, ensure_ascii=False)
            
        logger.info(f"Saved {len(contracts)} contracts to {filepath}")
    
    def save_contracts_to_csv(self, contracts: List[Dict], filename: str):
        """Save contracts to CSV file"""
        if not contracts:
            logger.warning("No contracts to save")
            return
            
        filepath = self.output_dir / filename
        
        # Extract flattened data
        fieldnames = set()
        for contract in contracts:
            fieldnames.update(contract.keys())
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=sorted(fieldnames))
            writer.writeheader()
            writer.writerows(contracts)
            
        logger.info(f"Saved {len(contracts)} contracts to {filepath}")


class SAMGovScraper:
    """
    Scrapes contracts from SAM.gov (System for Award Management)
    Requires API key (free registration)
    """
    
    BASE_URL = "https://api.sam.gov"
    
    def __init__(self, api_key: str, output_dir: str = "./contracts"):
        """
        Initialize SAM.gov scraper
        
        Args:
            api_key: SAM.gov API key (get from https://sam.gov/data-services/Contract%20Opportunities/datagov/v1)
            output_dir: Directory to save contracts
        """
        self.api_key = api_key
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
    
    def search_opportunities(self, keywords: str = "Salesforce") -> List[Dict]:
        """
        Search for contract opportunities
        
        Args:
            keywords: Search keywords
            
        Returns:
            List of opportunities
        """
        url = f"{self.BASE_URL}/opportunities/v2/search"
        
        params = {
            "api_key": self.api_key,
            "q": keywords,
            "postedFrom": "01/01/2020",
            "postedTo": datetime.now().strftime("%m/%d/%Y"),
            "limit": 100
        }
        
        try:
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            opportunities = data.get("opportunitiesData", [])
            
            logger.info(f"Found {len(opportunities)} opportunities for '{keywords}'")
            return opportunities
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching opportunities: {e}")
            return []


class StatePortalScraper:
    """
    Scraper for state-level procurement portals
    Each state has different formats, so this provides templates
    """
    
    def __init__(self, output_dir: str = "./contracts"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
    
    def scrape_california_cscr(self, vendor_name: str = "Salesforce") -> List[Dict]:
        """
        California State Contract Register (CSCR)
        https://www.dgs.ca.gov/PD/Resources/Page-Content/Procurement-Division-Resources-List-Folder/State-Contracts
        
        Note: California data requires web scraping or manual download
        This is a template for implementation
        """
        logger.info(f"California CSCR scraping for {vendor_name}")
        logger.warning("California CSCR requires manual download or web scraping")
        
        # Template for implementation
        # Would use BeautifulSoup or Selenium to scrape the portal
        
        return []
    
    def scrape_texas_esbd(self, vendor_name: str = "Salesforce") -> List[Dict]:
        """
        Texas Electronic State Business Daily (ESBD)
        https://www.txsmartbuy.com/esbd
        """
        logger.info(f"Texas ESBD scraping for {vendor_name}")
        logger.warning("Texas ESBD requires account and manual access")
        
        return []


class FOIARequestGenerator:
    """
    Generates FOIA (Freedom of Information Act) request templates
    for obtaining contract documents
    """
    
    TEMPLATE = """
Subject: FOIA Request for {vendor} Contract Documents

Dear FOIA Officer,

Pursuant to the Freedom of Information Act, 5 U.S.C. § 552, I hereby request copies of all contracts, amendments, and related documents between {agency} and {vendor} for the period {start_date} to {end_date}.

Specifically, I request:

1. All executed contracts and amendments
2. Statements of Work (SOW)
3. Pricing schedules and fee structures
4. Service Level Agreements (SLA)
5. Any modifications or change orders

To expedite processing, I am willing to accept electronic copies via email at {email}.

If any portion of this request is denied, please provide a detailed explanation for each exemption claimed.

I request a waiver of all fees as this information is being sought for educational purposes and will contribute to public understanding of government operations.

Thank you for your attention to this matter.

Sincerely,
{requester_name}
{requester_email}
{date}
"""
    
    def generate_request(
        self,
        vendor: str,
        agency: str,
        start_date: str,
        end_date: str,
        requester_name: str,
        requester_email: str,
        output_file: Optional[str] = None
    ) -> str:
        """
        Generate FOIA request letter
        
        Args:
            vendor: Vendor name (e.g., "Salesforce.com, Inc.")
            agency: Government agency name
            start_date: Start date for request
            end_date: End date for request
            requester_name: Your name
            requester_email: Your email
            output_file: Optional file to save request
            
        Returns:
            Generated request text
        """
        request = self.TEMPLATE.format(
            vendor=vendor,
            agency=agency,
            start_date=start_date,
            end_date=end_date,
            email=requester_email,
            requester_name=requester_name,
            requester_email=requester_email,
            date=datetime.now().strftime("%B %d, %Y")
        )
        
        if output_file:
            with open(output_file, 'w') as f:
                f.write(request)
            logger.info(f"FOIA request saved to {output_file}")
        
        return request


def analyze_contract_data(contracts: List[Dict]) -> Dict:
    """
    Analyze scraped contract data for insights
    
    Args:
        contracts: List of contract dictionaries
        
    Returns:
        Analysis summary
    """
    if not contracts:
        return {"error": "No contracts to analyze"}
    
    total_value = sum(float(c.get("Award Amount", 0)) for c in contracts)
    avg_value = total_value / len(contracts) if contracts else 0
    
    # Extract agencies
    agencies = {}
    for contract in contracts:
        agency = contract.get("Awarding Agency", "Unknown")
        agencies[agency] = agencies.get(agency, 0) + 1
    
    # Extract dates
    dates = [c.get("Start Date") for c in contracts if c.get("Start Date")]
    
    analysis = {
        "total_contracts": len(contracts),
        "total_value": total_value,
        "average_value": avg_value,
        "agencies": agencies,
        "date_range": {
            "earliest": min(dates) if dates else None,
            "latest": max(dates) if dates else None
        }
    }
    
    return analysis


def main():
    """
    Main execution function - demonstrates usage
    """
    print("=" * 80)
    print("SaaSCUAD Contract Scraper")
    print("=" * 80)
    print()
    
    # Initialize scraper
    scraper = USASpendingScraper(output_dir="./scraped_contracts")
    
    # Search for Salesforce contracts
    print("Searching for Salesforce contracts in USASpending.gov...")
    contracts = scraper.search_vendor_contracts(
        vendor_name="Salesforce",
        start_date="2022-01-01",
        min_amount=50000.0
    )
    
    if contracts:
        # Save results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        scraper.save_contracts_to_json(
            contracts, 
            f"salesforce_contracts_{timestamp}.json"
        )
        scraper.save_contracts_to_csv(
            contracts,
            f"salesforce_contracts_{timestamp}.csv"
        )
        
        # Analyze
        analysis = analyze_contract_data(contracts)
        print(f"\nAnalysis Results:")
        print(f"Total contracts found: {analysis['total_contracts']}")
        print(f"Total contract value: ${analysis['total_value']:,.2f}")
        print(f"Average contract value: ${analysis['average_value']:,.2f}")
        print(f"\nTop agencies:")
        for agency, count in sorted(
            analysis['agencies'].items(), 
            key=lambda x: x[1], 
            reverse=True
        )[:5]:
            print(f"  - {agency}: {count} contracts")
    
    # Generate sample FOIA request
    print("\n" + "=" * 80)
    print("Generating sample FOIA request...")
    print("=" * 80)
    
    foia = FOIARequestGenerator()
    request = foia.generate_request(
        vendor="Salesforce.com, Inc.",
        agency="Department of Health and Human Services",
        start_date="January 1, 2020",
        end_date="December 31, 2024",
        requester_name="Your Name",
        requester_email="your.email@example.com",
        output_file="./scraped_contracts/sample_foia_request.txt"
    )
    
    print("\nSample FOIA request:")
    print("-" * 80)
    print(request)
    
    print("\n" + "=" * 80)
    print("Next Steps:")
    print("=" * 80)
    print("1. Review scraped contracts in ./scraped_contracts/")
    print("2. For SAM.gov: Register for free API key at https://sam.gov/")
    print("3. Submit FOIA requests using generated templates")
    print("4. Manually download contracts from agency procurement portals")
    print("5. Use annotation tool to label extracted contracts")
    print()


if __name__ == "__main__":
    main()
