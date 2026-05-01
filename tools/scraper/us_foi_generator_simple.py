#!/usr/bin/env python3
"""
Automated FOIA Request Generator - No Dependencies Version
Uses only Python built-in libraries (urllib instead of requests)
"""

import urllib.request
import urllib.parse
import json
import csv
from datetime import datetime
from pathlib import Path
from typing import List, Dict

class SalesforceFOIAGenerator:
    """
    Automated FOIA request generator using only Python standard library
    """
    
    BASE_URL = "https://api.usaspending.gov/api/v2"
    
    def __init__(self, output_dir: str = "./us_foi_requests"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
        
        (self.output_dir / "letters").mkdir(exist_ok=True)
        (self.output_dir / "data").mkdir(exist_ok=True)
    
    def fetch_top_salesforce_contracts(self, limit: int = 50, min_amount: float = 100000.0) -> List[Dict]:
        """Fetch top Salesforce contracts using urllib (no requests library needed)"""
        print(f"Fetching top {limit} Salesforce contracts from USASpending.gov...")
        print("This may take 30-60 seconds... please wait...")
        
        url = f"{self.BASE_URL}/search/spending_by_award/"
        
        payload = {
            "filters": {
                "keywords": ["Salesforce"],
                "award_type_codes": ["A", "B", "C", "D"],
                "time_period": [
                    {
                        "start_date": "2020-01-01",
                        "end_date": datetime.now().strftime("%Y-%m-%d")
                    }
                ],
                "award_amounts": [{"lower_bound": min_amount}]
            },
            "fields": [
                "Award ID", "Recipient Name", "Start Date", "End Date",
                "Award Amount", "Awarding Agency", "Awarding Sub Agency",
                "Award Description", "PIID", "Product or Service Code",
                "Place of Performance State"
            ],
            "page": 1,
            "limit": limit,
            "sort": "Award Amount",
            "order": "desc"
        }
        
        try:
            # Convert payload to JSON and encode
            data = json.dumps(payload).encode('utf-8')
            
            # Create request
            req = urllib.request.Request(
                url,
                data=data,
                headers={'Content-Type': 'application/json'},
                method='POST'
            )
            
            print("Connecting to USASpending.gov API...")
            
            # Make request with 60 second timeout
            with urllib.request.urlopen(req, timeout=60) as response:
                print("Reading response...")
                result = json.loads(response.read().decode('utf-8'))
                results = result.get("results", [])
                
                print(f"✓ Found {len(results)} Salesforce contracts")
                return results
                
        except urllib.error.URLError as e:
            print(f"✗ Network error: {e}")
            print("The USASpending.gov API may be down or slow. Try again in a few minutes.")
            return []
        except TimeoutError:
            print(f"✗ Request timed out. The API is taking too long to respond.")
            print("Try again with fewer contracts (e.g., 25 instead of 50)")
            return []
        except Exception as e:
            print(f"✗ Error fetching contracts: {e}")
            print(f"Error type: {type(e).__name__}")
            return []
    
    def get_agency_foia_info(self, agency_name: str) -> Dict:
        """Get FOIA contact information for federal agencies"""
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
        
        return agency_foia_map.get(agency_name, {
            "email": "Check agency FOIA website",
            "online": "https://www.foia.gov/",
            "office": f"{agency_name} FOIA Office"
        })
    
    def generate_foia_letter(self, contract: Dict, requester_name: str, 
                            requester_email: str, requester_org: str = None) -> str:
        """Generate personalized FOIA request letter"""
        agency = contract.get("Awarding Agency", "Unknown Agency")
        sub_agency = contract.get("Awarding Sub Agency", "")
        vendor = contract.get("Recipient Name", "Salesforce.com, Inc.")
        award_id = contract.get("Award ID", "")
        piid = contract.get("PIID", "")
        amount = contract.get("Award Amount", 0)
        start_date = contract.get("Start Date", "")
        end_date = contract.get("End Date", "")
        description = contract.get("Award Description", "")
        
        if start_date:
            start_date = datetime.strptime(start_date, "%Y-%m-%d").strftime("%B %d, %Y")
        if end_date:
            end_date = datetime.strptime(end_date, "%Y-%m-%d").strftime("%B %d, %Y")
        
        foia_info = self.get_agency_foia_info(agency)
        org_line = f"\n{requester_org}" if requester_org else ""
        
        # Handle None values for description
        desc_line = ""
        if description:
            if len(description) > 200:
                desc_line = f"- Description: {description[:200]}..."
            else:
                desc_line = f"- Description: {description}"
        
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
{desc_line}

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
This request is made for educational and research purposes. The information will be used to create an open-source dataset of SaaS contract pricing to promote transparency in government procurement.

I request a waiver of all fees pursuant to 5 U.S.C. § 552(a)(4)(A)(iii), as disclosure of the requested information is in the public interest.

FORMAT PREFERENCE:
I request that responsive records be provided in electronic format (PDF preferred) via email to {requester_email}.

If any portion of this request is denied, please cite the specific exemption(s) claimed and release all segregable, non-exempt portions.

Thank you for your attention to this matter.

Sincerely,

{requester_name}{org_line}
{requester_email}
{datetime.now().strftime("%B %d, %Y")}

---
REFERENCE: USASpending.gov Award ID: {award_id}
FOIA Portal: {foia_info['online']}
"""
        return letter.strip()
    
    def save_contract_data(self, contracts: List[Dict]):
        """Save contracts to CSV"""
        filepath = self.output_dir / "data" / "top_salesforce_contracts.csv"
        
        if not contracts:
            return
        
        fieldnames = [
            "Award ID", "PIID", "Recipient Name", "Awarding Agency",
            "Award Amount", "Start Date", "End Date", "FOIA Status"
        ]
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            
            for contract in contracts:
                row = {key: contract.get(key, "") for key in fieldnames[:7]}
                row["FOIA Status"] = "Not Submitted"
                writer.writerow(row)
        
        print(f"✓ Contract data saved to {filepath}")
    
    def generate_all_us_foi_requests(self, contracts: List[Dict], requester_name: str,
                                   requester_email: str, requester_org: str = None):
        """Generate all FOIA request letters"""
        print(f"\nGenerating FOIA requests for {len(contracts)} contracts...")
        
        by_agency = {}
        
        for i, contract in enumerate(contracts, 1):
            agency = contract.get("Awarding Agency", "Unknown")
            piid = contract.get("PIID") or contract.get("Award ID") or f"contract_{i}"
            
            # Handle None/empty PIID
            piid_str = str(piid) if piid else f"contract_{i}"
            safe_piid = "".join(c for c in piid_str if c.isalnum() or c in "-_")[:50]
            filename = f"FOIA_{safe_piid}_{agency[:30].replace(' ', '_')}.txt"
            
            letter = self.generate_foia_letter(contract, requester_name, requester_email, requester_org)
            
            filepath = self.output_dir / "letters" / filename
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(letter)
            
            if agency not in by_agency:
                by_agency[agency] = []
            by_agency[agency].append(contract)
            
            if i % 10 == 0:
                print(f"  Generated {i}/{len(contracts)} letters...")
        
        print(f"✓ Generated {len(contracts)} FOIA request letters")
        return by_agency
    
    def create_summary(self, contracts: List[Dict], by_agency: Dict):
        """Create summary guide"""
        guide_path = self.output_dir / "QUICK_START.txt"
        
        total_value = sum(c.get("Award Amount", 0) for c in contracts)
        
        guide = f"""
FOIA REQUEST QUICK START GUIDE
Generated: {datetime.now().strftime("%Y-%m-%d")}

SUMMARY:
- Total Contracts: {len(contracts)}
- Total Value: ${total_value:,.2f}
- Agencies: {len(by_agency)}

TOP 10 CONTRACTS:
"""
        for i, contract in enumerate(sorted(contracts, key=lambda x: x.get("Award Amount", 0), reverse=True)[:10], 1):
            guide += f"\n{i}. {contract.get('Awarding Agency', 'Unknown')}"
            guide += f"\n   ${contract.get('Award Amount', 0):,.2f} - {contract.get('PIID', 'N/A')}\n"
        
        guide += """

HOW TO SUBMIT:

1. Go to https://www.foia.gov/
2. Click "Submit a FOIA Request"
3. Select the agency
4. Copy the letter from us_foi_requests/letters/
5. Paste and submit

Files generated:
- letters/ = Individual FOIA request letters (copy-paste these)
- data/top_salesforce_contracts.csv = Track your submissions

Next: Submit the top 10 highest-value contracts first!
"""
        
        with open(guide_path, 'w', encoding='utf-8') as f:
            f.write(guide)
        
        print(f"✓ Quick start guide: {guide_path}")


def main():
    print("="*60)
    print("FOIA REQUEST GENERATOR (No Dependencies Version)")
    print("="*60)
    print()
    
    requester_name = input("Your Full Name: ").strip()
    requester_email = input("Your Email: ").strip()
    requester_org = input("Organization (optional, press Enter to skip): ").strip() or None
    
    num_contracts = input("Number of contracts (default 50): ").strip()
    num_contracts = int(num_contracts) if num_contracts.isdigit() else 50
    
    print(f"\n{'='*60}")
    print("FETCHING CONTRACTS...")
    print(f"{'='*60}\n")
    
    generator = SalesforceFOIAGenerator()
    contracts = generator.fetch_top_salesforce_contracts(limit=num_contracts)
    
    if not contracts:
        print("\n✗ No contracts found. Check your internet connection.")
        return
    
    generator.save_contract_data(contracts)
    
    print(f"\n{'='*60}")
    print("GENERATING FOIA LETTERS...")
    print(f"{'='*60}")
    
    by_agency = generator.generate_all_us_foi_requests(contracts, requester_name, requester_email, requester_org)
    generator.create_summary(contracts, by_agency)
    
    print(f"\n{'='*60}")
    print("DONE!")
    print(f"{'='*60}\n")
    print(f"✓ {len(contracts)} FOIA letters ready")
    print(f"✓ Total value: ${sum(c.get('Award Amount', 0) for c in contracts):,.2f}")
    print()
    print("Next steps:")
    print("1. Check us_foi_requests/QUICK_START.txt")
    print("2. Review letters in us_foi_requests/letters/")
    print("3. Submit at https://www.foia.gov/")
    print()


if __name__ == "__main__":
    main()
