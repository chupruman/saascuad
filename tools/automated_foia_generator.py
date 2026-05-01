#!/usr/bin/env python3
"""
Automated FOIA Request Generator for Salesforce Contracts
Fetches the top 50 highest-value Salesforce contracts from USASpending.gov
and generates personalized FOIA requests for each agency.
"""

import requests
import json
import csv
from datetime import datetime
from pathlib import Path
from typing import List, Dict
import time

class SalesforceFOIAGenerator:
    """
    Automated system to:
    1. Find top Salesforce contracts from USASpending.gov
    2. Generate personalized FOIA requests for each
    3. Create tracking spreadsheet
    4. Provide submission instructions
    """
    
    BASE_URL = "https://api.usaspending.gov/api/v2"
    
    def __init__(self, output_dir: str = "./foia_requests"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
        
        # Create subdirectories
        (self.output_dir / "letters").mkdir(exist_ok=True)
        (self.output_dir / "data").mkdir(exist_ok=True)
        
    def fetch_top_salesforce_contracts(
        self, 
        limit: int = 50,
        min_amount: float = 100000.0
    ) -> List[Dict]:
        """
        Fetch the top N Salesforce contracts by value
        
        Args:
            limit: Number of contracts to fetch
            min_amount: Minimum contract value in USD
            
        Returns:
            List of contract dictionaries sorted by value (highest first)
        """
        print(f"Fetching top {limit} Salesforce contracts from USASpending.gov...")
        
        url = f"{self.BASE_URL}/search/spending_by_award/"
        
        payload = {
            "filters": {
                "keywords": ["Salesforce"],
                "award_type_codes": ["A", "B", "C", "D"],  # Contract types
                "time_period": [
                    {
                        "start_date": "2020-01-01",
                        "end_date": datetime.now().strftime("%Y-%m-%d")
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
                "PIID",
                "Product or Service Code",
                "Place of Performance State"
            ],
            "page": 1,
            "limit": limit,
            "sort": "Award Amount",
            "order": "desc"
        }
        
        try:
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            results = data.get("results", [])
            
            print(f"✓ Found {len(results)} Salesforce contracts")
            return results
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Error fetching contracts: {e}")
            return []
    
    def get_agency_foia_info(self, agency_name: str) -> Dict:
        """
        Get FOIA contact information for a federal agency
        
        Returns basic info - users should verify on agency websites
        """
        # Simplified agency FOIA info - users should verify
        agency_foia_map = {
            "Department of Health and Human Services": {
                "email": "FOIARequest@hhs.gov",
                "online": "https://www.hhs.gov/foia/request/index.html",
                "office": "HHS FOIA Office"
            },
            "Department of Veterans Affairs": {
                "email": "vacofoiaservice@va.gov",
                "online": "https://www.foia.gov/request/agency/department-of-veterans-affairs/",
                "office": "VA FOIA Service"
            },
            "Social Security Administration": {
                "email": "FOIA.DCBFM@ssa.gov",
                "online": "https://www.foia.gov/request/agency/social-security-administration/",
                "office": "SSA FOIA Office"
            },
            "Department of Defense": {
                "email": "dod.foia@mail.mil",
                "online": "https://www.foia.gov/request/agency/department-of-defense/",
                "office": "DoD FOIA Office"
            },
            "National Aeronautics and Space Administration": {
                "email": "hq-foia@nasa.gov",
                "online": "https://www.foia.gov/request/agency/national-aeronautics-and-space-administration/",
                "office": "NASA FOIA Office"
            },
            "Department of Homeland Security": {
                "email": "foia@hq.dhs.gov",
                "online": "https://www.foia.gov/request/agency/department-of-homeland-security/",
                "office": "DHS FOIA Office"
            },
            "General Services Administration": {
                "email": "foiaonline@gsa.gov",
                "online": "https://www.foia.gov/request/agency/general-services-administration/",
                "office": "GSA FOIA Office"
            }
        }
        
        # Return info if available, otherwise generic
        return agency_foia_map.get(agency_name, {
            "email": "Check agency FOIA website",
            "online": "https://www.foia.gov/",
            "office": f"{agency_name} FOIA Office"
        })
    
    def generate_foia_letter(
        self,
        contract: Dict,
        requester_name: str,
        requester_email: str,
        requester_org: str = None
    ) -> str:
        """
        Generate a personalized FOIA request letter for a specific contract
        
        Args:
            contract: Contract data from USASpending
            requester_name: Your name
            requester_email: Your email
            requester_org: Your organization (optional)
            
        Returns:
            Formatted FOIA request letter
        """
        agency = contract.get("Awarding Agency", "Unknown Agency")
        sub_agency = contract.get("Awarding Sub Agency", "")
        vendor = contract.get("Recipient Name", "Salesforce.com, Inc.")
        award_id = contract.get("Award ID", "")
        piid = contract.get("PIID", "")
        amount = contract.get("Award Amount", 0)
        start_date = contract.get("Start Date", "")
        end_date = contract.get("End Date", "")
        description = contract.get("Award Description", "")
        
        # Format dates
        if start_date:
            start_date = datetime.strptime(start_date, "%Y-%m-%d").strftime("%B %d, %Y")
        if end_date:
            end_date = datetime.strptime(end_date, "%Y-%m-%d").strftime("%B %d, %Y")
        
        # Get FOIA contact info
        foia_info = self.get_agency_foia_info(agency)
        
        org_line = f"\n{requester_org}" if requester_org else ""
        
        letter = f"""
{agency}
{foia_info['office']}
{foia_info['email']}

Re: Freedom of Information Act Request - Salesforce Contract {piid or award_id}

Dear FOIA Officer,

Pursuant to the Freedom of Information Act (FOIA), 5 U.S.C. § 552, I hereby request copies of all records related to the following contract:

CONTRACT INFORMATION:
- Vendor: {vendor}
- Contract ID (PIID): {piid or award_id}
- Award Amount: ${amount:,.2f}
- Contract Period: {start_date} to {end_date}
- Awarding Agency: {agency}
{f'- Sub-Agency: {sub_agency}' if sub_agency else ''}
{f'- Description: {description[:200]}...' if len(description) > 200 else f'- Description: {description}' if description else ''}

REQUESTED RECORDS:
I specifically request the following documents:

1. The fully executed contract and all amendments, modifications, or change orders
2. All Statements of Work (SOW) or Task Orders
3. Complete pricing schedules, including:
   - Per-user/per-seat pricing
   - Volume discount tiers
   - Multi-year commitment discounts
   - Implementation and professional services rates
   - Support and maintenance fees
4. Service Level Agreements (SLA) and performance metrics
5. Any negotiation records or internal agency memos regarding pricing
6. All invoices and payment records related to this contract
7. Any vendor performance evaluations or contract compliance reports

PURPOSE:
This request is made for educational and research purposes. The information will be used to create an open-source dataset of SaaS contract pricing to promote transparency in government procurement and help other agencies negotiate fair pricing.

I request a waiver of all fees pursuant to 5 U.S.C. § 552(a)(4)(A)(iii), as disclosure of the requested information is in the public interest and will contribute significantly to public understanding of government operations. The information will be made freely available to the public as part of an open-source research project.

If a fee waiver is not granted, I am willing to pay fees up to $100. Please notify me if the estimated fees exceed this amount before processing the request.

FORMAT PREFERENCE:
I request that responsive records be provided in electronic format (PDF preferred) via email to {requester_email}.

EXPEDITED PROCESSING:
If possible, I request expedited processing of this request as the information pertains to government contracting practices that are of significant current interest to the public.

If any portion of this request is denied, please:
1. Cite the specific exemption(s) claimed for each withheld document
2. Provide a detailed explanation of why each exemption applies
3. Release all segregable, non-exempt portions

Please acknowledge receipt of this request within 5 business days and provide an estimated completion date as required by law.

Thank you for your attention to this matter.

Sincerely,

{requester_name}{org_line}
{requester_email}
{datetime.now().strftime("%B %d, %Y")}

---
REFERENCE INFORMATION:
USASpending.gov Award ID: {award_id}
PIID: {piid or 'See Award ID'}
FOIA Online Portal: {foia_info['online']}
"""
        return letter.strip()
    
    def save_contract_data(self, contracts: List[Dict], filename: str = "top_salesforce_contracts.csv"):
        """Save contract data to CSV for tracking"""
        filepath = self.output_dir / "data" / filename
        
        if not contracts:
            print("No contracts to save")
            return
        
        fieldnames = [
            "Award ID", "PIID", "Recipient Name", "Awarding Agency", 
            "Awarding Sub Agency", "Award Amount", "Start Date", "End Date",
            "Award Description", "Product or Service Code", 
            "Place of Performance State", "FOIA Status", "FOIA Submitted Date",
            "FOIA Response Date", "Documents Received"
        ]
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            
            for contract in contracts:
                row = {key: contract.get(key, "") for key in fieldnames[:11]}
                # Add tracking columns
                row["FOIA Status"] = "Not Submitted"
                row["FOIA Submitted Date"] = ""
                row["FOIA Response Date"] = ""
                row["Documents Received"] = ""
                writer.writerow(row)
        
        print(f"✓ Contract data saved to {filepath}")
    
    def generate_all_foia_requests(
        self,
        contracts: List[Dict],
        requester_name: str,
        requester_email: str,
        requester_org: str = None
    ):
        """
        Generate FOIA request letters for all contracts
        
        Args:
            contracts: List of contracts from USASpending
            requester_name: Your name
            requester_email: Your email
            requester_org: Your organization (optional)
        """
        print(f"\nGenerating FOIA requests for {len(contracts)} contracts...")
        
        generated = 0
        by_agency = {}
        
        for i, contract in enumerate(contracts, 1):
            agency = contract.get("Awarding Agency", "Unknown")
            piid = contract.get("PIID", contract.get("Award ID", f"contract_{i}"))
            
            # Clean filename
            safe_piid = "".join(c for c in piid if c.isalnum() or c in "-_")[:50]
            filename = f"FOIA_{safe_piid}_{agency[:30].replace(' ', '_')}.txt"
            
            letter = self.generate_foia_letter(
                contract, 
                requester_name, 
                requester_email, 
                requester_org
            )
            
            filepath = self.output_dir / "letters" / filename
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(letter)
            
            generated += 1
            
            # Track by agency
            if agency not in by_agency:
                by_agency[agency] = []
            by_agency[agency].append(contract)
            
            # Progress indicator
            if i % 10 == 0:
                print(f"  Generated {i}/{len(contracts)} letters...")
        
        print(f"✓ Generated {generated} FOIA request letters")
        print(f"✓ Letters saved to {self.output_dir / 'letters'}")
        
        return by_agency
    
    def create_submission_guide(self, by_agency: Dict, contracts: List[Dict]):
        """
        Create a guide for submitting FOIA requests
        """
        guide_path = self.output_dir / "SUBMISSION_GUIDE.md"
        
        total_value = sum(c.get("Award Amount", 0) for c in contracts)
        
        guide = f"""# FOIA Submission Guide - Salesforce Contracts

Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Summary

- **Total Contracts**: {len(contracts)}
- **Total Contract Value**: ${total_value:,.2f}
- **Agencies Covered**: {len(by_agency)}

## Contracts by Agency

"""
        for agency, agency_contracts in sorted(by_agency.items(), key=lambda x: len(x[1]), reverse=True):
            agency_value = sum(c.get("Award Amount", 0) for c in agency_contracts)
            guide += f"\n### {agency}\n"
            guide += f"- **Contracts**: {len(agency_contracts)}\n"
            guide += f"- **Total Value**: ${agency_value:,.2f}\n"
            
            foia_info = self.get_agency_foia_info(agency)
            guide += f"- **FOIA Email**: {foia_info['email']}\n"
            guide += f"- **FOIA Portal**: {foia_info['online']}\n"
        
        guide += """

## How to Submit FOIA Requests

### Method 1: Online Portal (Recommended)

Most agencies accept FOIA requests through https://www.foia.gov/

1. Go to https://www.foia.gov/
2. Click "Submit a FOIA Request"
3. Select the agency from the list
4. Copy-paste the letter content from the generated .txt file
5. Submit

### Method 2: Email

1. Find the appropriate .txt file in the `letters/` folder
2. Copy the entire content
3. Send email to the agency's FOIA email address (listed above)
4. Subject line: "FOIA Request - Salesforce Contract [PIID]"

### Method 3: Mail (Slowest)

Send printed letter to the agency's FOIA office
Address can be found at: https://www.foia.gov/

## Tracking Your Requests

A spreadsheet has been created at `data/top_salesforce_contracts.csv`

Update the following columns as you submit:
- **FOIA Status**: Not Submitted → Submitted → In Progress → Completed
- **FOIA Submitted Date**: Date you submitted the request
- **FOIA Response Date**: Date you received a response
- **Documents Received**: Yes/No/Partial

## Expected Timeline

- **Acknowledgment**: 5-10 business days
- **Initial Response**: 20 business days (legally required)
- **Document Delivery**: 30-90 days (varies by agency)
- **Complex Requests**: Up to 180 days

## Tips for Success

1. **Submit in batches**: Don't submit all 50 at once. Start with 10-20 highest-value contracts
2. **Follow up**: If no response in 30 days, send a follow-up email
3. **Be patient**: FOIA requests take time, especially for complex contracts
4. **Track everything**: Use the provided spreadsheet
5. **Appeal if denied**: You have the right to appeal any denials

## What You'll Receive

Agencies may provide:
- ✓ Fully executed contract PDFs
- ✓ Pricing schedules and SOWs
- ✓ Amendments and modifications
- ✗ May redact: proprietary vendor information, PII
- ✗ May withhold: ongoing negotiations, trade secrets

## Next Steps

1. Review all generated letters in `letters/` folder
2. Verify your contact information is correct
3. Start with the top 10 highest-value contracts
4. Submit via https://www.foia.gov/
5. Track responses in the CSV spreadsheet
6. Share results with the SaaSCUAD project!

## Questions?

- FOIA.gov Help: https://www.foia.gov/faq.html
- Agency-specific help: Contact agency FOIA offices directly

---
**Generated by SaaSCUAD FOIA Automation Tool**
"""
        
        with open(guide_path, 'w', encoding='utf-8') as f:
            f.write(guide)
        
        print(f"✓ Submission guide created: {guide_path}")
    
    def create_summary_report(self, contracts: List[Dict]):
        """Create a summary report of the contracts"""
        report_path = self.output_dir / "CONTRACT_SUMMARY.txt"
        
        total_value = sum(c.get("Award Amount", 0) for c in contracts)
        avg_value = total_value / len(contracts) if contracts else 0
        
        # Sort by value
        sorted_contracts = sorted(contracts, key=lambda x: x.get("Award Amount", 0), reverse=True)
        
        report = f"""
SALESFORCE CONTRACT SUMMARY REPORT
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

{'='*80}
OVERVIEW
{'='*80}

Total Contracts Found: {len(contracts)}
Total Contract Value: ${total_value:,.2f}
Average Contract Value: ${avg_value:,.2f}
Highest Contract: ${sorted_contracts[0].get('Award Amount', 0):,.2f}
Lowest Contract: ${sorted_contracts[-1].get('Award Amount', 0):,.2f}

{'='*80}
TOP 10 CONTRACTS BY VALUE
{'='*80}

"""
        for i, contract in enumerate(sorted_contracts[:10], 1):
            agency = contract.get("Awarding Agency", "Unknown")
            amount = contract.get("Award Amount", 0)
            piid = contract.get("PIID", "N/A")
            vendor = contract.get("Recipient Name", "N/A")
            
            report += f"{i}. {agency}\n"
            report += f"   Amount: ${amount:,.2f}\n"
            report += f"   PIID: {piid}\n"
            report += f"   Vendor: {vendor}\n\n"
        
        # Agency breakdown
        by_agency = {}
        for contract in contracts:
            agency = contract.get("Awarding Agency", "Unknown")
            if agency not in by_agency:
                by_agency[agency] = {"count": 0, "value": 0}
            by_agency[agency]["count"] += 1
            by_agency[agency]["value"] += contract.get("Award Amount", 0)
        
        report += f"\n{'='*80}\n"
        report += "CONTRACTS BY AGENCY\n"
        report += f"{'='*80}\n\n"
        
        for agency, stats in sorted(by_agency.items(), key=lambda x: x[1]["value"], reverse=True):
            report += f"{agency}\n"
            report += f"  Contracts: {stats['count']}\n"
            report += f"  Total Value: ${stats['value']:,.2f}\n\n"
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"✓ Summary report created: {report_path}")


def main():
    """
    Main execution function
    """
    print("="*80)
    print("AUTOMATED FOIA REQUEST GENERATOR FOR SALESFORCE CONTRACTS")
    print("="*80)
    print()
    
    # User inputs
    print("Please provide your information for the FOIA requests:\n")
    
    requester_name = input("Your Full Name: ").strip()
    requester_email = input("Your Email: ").strip()
    requester_org = input("Your Organization (optional, press Enter to skip): ").strip() or None
    
    print("\nHow many contracts would you like to target?")
    num_contracts = input("Number (default 50, max 100): ").strip()
    num_contracts = int(num_contracts) if num_contracts.isdigit() else 50
    num_contracts = min(num_contracts, 100)  # Cap at 100
    
    print(f"\n{'='*80}")
    print("FETCHING CONTRACT DATA")
    print(f"{'='*80}\n")
    
    # Initialize generator
    generator = SalesforceFOIAGenerator()
    
    # Fetch contracts
    contracts = generator.fetch_top_salesforce_contracts(
        limit=num_contracts,
        min_amount=100000.0  # $100k minimum
    )
    
    if not contracts:
        print("\n✗ No contracts found. Exiting.")
        return
    
    # Save contract data
    generator.save_contract_data(contracts)
    
    # Generate FOIA requests
    print(f"\n{'='*80}")
    print("GENERATING FOIA REQUESTS")
    print(f"{'='*80}")
    
    by_agency = generator.generate_all_foia_requests(
        contracts,
        requester_name,
        requester_email,
        requester_org
    )
    
    # Create guides and reports
    print(f"\n{'='*80}")
    print("CREATING GUIDES & REPORTS")
    print(f"{'='*80}\n")
    
    generator.create_submission_guide(by_agency, contracts)
    generator.create_summary_report(contracts)
    
    # Final summary
    print(f"\n{'='*80}")
    print("COMPLETE!")
    print(f"{'='*80}\n")
    
    print(f"✓ Generated {len(contracts)} FOIA request letters")
    print(f"✓ Covering {len(by_agency)} federal agencies")
    print(f"✓ Total contract value: ${sum(c.get('Award Amount', 0) for c in contracts):,.2f}")
    print()
    print("Next steps:")
    print("1. Review generated files in ./foia_requests/")
    print("2. Read SUBMISSION_GUIDE.md for detailed instructions")
    print("3. Start submitting via https://www.foia.gov/")
    print("4. Track responses in data/top_salesforce_contracts.csv")
    print()
    print("Good luck! 🚀")


if __name__ == "__main__":
    main()
