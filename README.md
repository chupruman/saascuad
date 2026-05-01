# SaaSCUAD: SaaS Contract Understanding & Analysis Dataset

**Mission**: Create the definitive open dataset of SaaS contract pricing data, enabling fair negotiations and market transparency.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

---

## 🎯 What is SaaSCUAD?

SaaSCUAD is an open-source project to bring transparency to enterprise SaaS pricing through:

1. **Collaborative contract annotation** - Crowdsourced labeling of real SaaS contracts
2. **Open pricing dataset** - The first public database of SaaS contract pricing
3. **Benchmarking tools** - Help buyers see where they stand vs. market
4. **ML models** - Automatic pricing extraction from new contracts

**Inspired by**: [CUAD (Contract Understanding Atticus Dataset)](https://www.atticusprojectai.org/cuad/) - we apply their methodology specifically to SaaS pricing.

---

## 📊 Current Status

**Phase 1: MVP** (In Progress)
- ✅ Annotation schema designed (30+ pricing categories)
- ✅ Annotation tool built (React web interface)
- ✅ Contract scraper created (US & UK government contracts)
- ✅ FOIA automation tools (50+ requests ready)
- 🔄 Collecting initial Salesforce contracts

**Target**: 100 annotated contracts by Month 3

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+ (for annotation tool)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/saascuad.git
cd saascuad

# Install Python dependencies
pip install -r requirements.txt

# Run the contract scraper (US government contracts)
python tools/scraper/foia_generator_simple.py

# Run the annotation tool
cd tools/annotation-tool
npm install
npm start
```

---

## 📁 Project Structure

```
saascuad/
├── data/
│   ├── schema/                    # Annotation schema (YAML)
│   └── contracts/                 # Raw contracts (not in git)
│
├── tools/
│   ├── scraper/                   # Contract collection scripts
│   │   ├── foia_generator_simple.py      # US FOIA automation
│   │   └── uk_foi_generator_REAL.py      # UK FOI automation
│   ├── annotation-tool/           # React annotation interface
│   └── parser/                    # PDF extraction tools
│
├── docs/
│   ├── ANNOTATION_GUIDE.md        # How to annotate
│   ├── SCHEMA.md                  # Full schema documentation
│   └── FOIA_GUIDE.md              # FOIA submission guide
│
└── README.md
```

---

## 🔬 Annotation Schema

We define **30+ pricing categories** across 6 major groups:

### 1. Core Pricing
- Base License Fee
- Platform Fee
- Implementation Fee

### 2. Usage-Based Pricing
- Compute/Storage Pricing
- API Pricing
- Overage Rates

### 3. Discounts
- Volume Discount
- Multi-Year Discount
- **Total Effective Discount** (key metric!)

### 4. Contract Terms
- Auto-Renewal Terms
- Price Escalation
- Most Favored Customer Clause

### 5. Professional Services
- Implementation Rates
- Training Costs
- Premium Support

### 6. Metadata
- Company Size
- Industry Vertical
- Contract Date

[Full Schema →](./data/schema/saascuad_annotation_schema.yaml)

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### 1. Submit Contracts
Have a SaaS contract you can share (anonymized)?
- Remove all company-identifying information
- Submit via [our portal](#) (coming soon)

### 2. Annotate Contracts
Help us label pricing data:
- Sign up as an annotator
- Get paid $25-50 per contract
- [Learn more →](./docs/ANNOTATION_GUIDE.md)

### 3. Code Contributions
- See open issues
- Focus areas: PDF parsing, ML models, API development
- [Contributing Guidelines →](./CONTRIBUTING.md)

### 4. Research Collaboration
Academic researchers welcome!
- Access to full dataset
- Collaboration on publications
- Contact: research@saascuad.org

---

## 📈 Roadmap

### Q2 2026 (Current)
- ✅ Build annotation tool
- ✅ Design annotation schema
- ✅ Create contract scrapers
- 🔄 Collect 100 Salesforce contracts
- 🔄 Recruit annotators

### Q3 2026
- Train baseline pricing extraction model
- Build benchmark comparison engine
- Publish academic paper
- Release v0.1 dataset (100 contracts)

### Q4 2026
- Expand to 10 vendors
- Build REST API
- Release v1.0 dataset (500 contracts)
- First benchmark report

### 2027
- Expand to 100+ vendors
- Advanced ML models
- Enterprise API tier
- Annual SaaSCUAD Summit

---

## 📊 Dataset Statistics (Target)

**v1.0 Release**:
- 500+ contracts across 20 vendors
- 10,000+ annotations
- Coverage: 2020-2025
- Focus: Salesforce, Snowflake, AWS, Azure

**v2.0 (Long-term)**:
- 2,000+ contracts across 100+ vendors
- 50,000+ annotations
- Historical data back to 2015

---

## 📜 License & Usage

**Code**: MIT License
- Free to use, modify, and distribute

**Data**: CC BY 4.0
- Free to use with attribution
- Commercial use allowed

All contracts are anonymized before publication.

---

## 🔗 Resources

- **Documentation**: [docs.saascuad.org](#)
- **API**: [api.saascuad.org](#)
- **Discord**: [discord.gg/saascuad](#)
- **Twitter**: [@saascuad](#)

---

## 🙏 Acknowledgments

Inspired by:
- [Atticus Project](https://www.atticusprojectai.org/) - CUAD dataset
- [Levels.fyi](https://www.levels.fyi/) - Compensation transparency
- [Glassdoor](https://www.glassdoor.com/) - Company insights

---

## 📞 Contact

- Email: hello@saascuad.org
- GitHub Issues: [Report bugs](https://github.com/saascuad/saascuad/issues)

---

**Built with ❤️ by the open source community**  
**Making SaaS pricing transparent, one contract at a time**
