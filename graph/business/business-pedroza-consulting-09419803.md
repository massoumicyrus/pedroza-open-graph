# Pedroza consulting business (Form 700 Schedule A-2 entity)

`business:pedroza-consulting` · type `business` · [JSON](business-pedroza-consulting-09419803.json)

## Record

- **id**: business:pedroza-consulting
- **type**: business
- **name**: Pedroza consulting business (Form 700 Schedule A-2 entity)
- **degree**: `1`
- **kind**: business
- **props**: 

```json
{
 "addresses_by_year": {
  "2016-2022": "[residence, APN 061-151-008], Napa, CA 94558",
  "2023": "1207 Coombs St",
  "2024": "[residence 2023-25, Doc 2023-0010217]"
 },
 "descriptions_by_year": {
  "2016-2022": "Finance, Banking, Investments",
  "2023": "Business Consulting",
  "2024": "Finance, Banking, Investments"
 },
 "grade": "PRIMARY",
 "gross_income_bands": {
  "2016": "$1,001 - $10,000",
  "2017-2022": "$10,001 - $100,000",
  "2023": "OVER $100,000",
  "2024": "$10,001 - $100,000"
 },
 "legal_form": "Sole proprietorship on the forms 2016-2024 (the 2024 form pairs the name 'ap advisors llc' with nature 'Sole Proprietorship')",
 "names_by_year": {
  "2016-2022": "Alfredo Pedroza",
  "2023-2024": "ap advisors llc"
 },
 "props": {
  "addresses_by_year": {
   "2016-2022": "[residence, APN 061-151-008], Napa, CA 94558",
   "2023": "1207 Coombs St",
   "2024": "[residence 2023-25, Doc 2023-0010217]"
  },
  "descriptions_by_year": {
   "2016-2022": "Finance, Banking, Investments",
   "2023": "Business Consulting",
   "2024": "Finance, Banking, Investments"
  },
  "grade": "PRIMARY",
  "gross_income_bands": {
   "2016": "$1,001 - $10,000",
   "2017-2022": "$10,001 - $100,000",
   "2023": "OVER $100,000",
   "2024": "$10,001 - $100,000"
  },
  "legal_form": "Sole proprietorship on the forms 2016-2024 (the 2024 form pairs the name 'ap advisors llc' with nature 'Sole Proprietorship')",
  "names_by_year": {
   "2016-2022": "Alfredo Pedroza",
   "2023-2024": "ap advisors llc"
  },
  "source": "Form 700 series, extraction §5(a)"
 },
 "source": "Form 700 series, extraction §5(a)"
}
```

- **provenance**: 

```json
[
 {
  "locator": "objects.jsonl:1660",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "3f7ad1835fd44f3c944f251e91162e851fa257011092aa29f42c0cc140af2f3e"
 }
]
```

- **visibility**: public

## Links out (this → other)

**address_2016_2022** (1)

- [[residence, APN 061-151-008], Napa, CA 94558](../address_cluster/address-residence-061-151-008-napa-9786acff.md) `address:residence-061-151-008-napa`

**address_2023** (1)

- [address:1207-coombs-st-napa](../address/address-1207-coombs-st-napa-b0165b26.md) `address:1207-coombs-st-napa`

**held investment (A-2 §4, FMV $10,001-$100,000, Shares/Investor)** (2)

- [EET Napa, LLC](../organization/5a/org-eet-napa-llc-5ac0d434.md) `org:eet-napa-llc`
- [Napa Franchise Ventures II, LLC (printed 'Napa Franchies Ventures II, LLC' in the 2019-2022 statements)](../organization/2c/org-napa-franchise-ventures-ii-llc-2c3de4a2.md) `org:napa-franchise-ventures-ii-llc`

**renamed on the filings as** (1)

- [ap advisors llc (as printed on Pedroza's 2023-2024 Form 700s)](../business_name/business-ap-advisors-llc-form700-820fc4aa.md) `business:ap-advisors-llc-form700`


## Links in (other → this)

**about** (12)

- [address_2016_2022](../fact/a5/fact-at02-f020-a5b4bade.md) `fact:AT02-F020`
- [address_2023](../fact/de/fact-at02-f021-dea5009d.md) `fact:AT02-F021`
- [role_in_network](../fact/12/fact-at05-f022-12c4b0d4.md) `fact:AT05-F022`
- [expansion_lead](../fact/c8/fact-at05-f023-c8844dbf.md) `fact:AT05-F023`
- [fact:vm08-f001](../fact/18/fact-vm08-f001-18e5deb3.md) `fact:vm08-f001`
- [fact:vm08-f002](../fact/3d/fact-vm08-f002-3ddcdaf1.md) `fact:vm08-f002`
- [fact:vm08-f003](../fact/82/fact-vm08-f003-8219be82.md) `fact:vm08-f003`
- [fact:vm08-f004](../fact/d5/fact-vm08-f004-d52ad963.md) `fact:vm08-f004`
- [fact:vm08-f005](../fact/3b/fact-vm08-f005-3b3d49f7.md) `fact:vm08-f005`
- [fact:vm08-f006](../fact/ba/fact-vm08-f006-baa92ae6.md) `fact:vm08-f006`
- [fact:vm08-f007](../fact/6e/fact-vm08-f007-6e6467d1.md) `fact:vm08-f007`
- [abc_license_search](../fact/d5/fact-vm16-lanea-00355-d5d9cc9f.md) `fact:vm16-laneA-00355`

**owns (sole proprietor / owner)** (1)

- [Alfredo Pedroza](../person/de/ent-person-pedroza-ded5664a.md) `ENT-PERSON-PEDROZA`

**paid >= $10,000/yr (A-2 §3 income source)** (3)

- [Mechanics Bank](../company/company-mechanics-bank-b1a1037e.md) `company:mechanics-bank`
- [Poppy Bank](../company/company-poppy-bank-3ca43cd3.md) `company:poppy-bank`
- [Pacific Hospitality Group / The Meritage Resort](../organization/46/org-pacific-hospitality-group-4684d907.md) `org:pacific-hospitality-group`

**paid_10000_plus** (7)

- [business:ap-advisors-llc-filed-name](business-ap-advisors-llc-filed-name-dd4e693e.md) `business:ap-advisors-llc-filed-name`
- [Mechanics Bank](../company/company-mechanics-bank-b1a1037e.md) `company:mechanics-bank`
- [Pacaso](../company/company-pacaso-3c201190.md) `company:pacaso`
- [Poppy Bank](../company/company-poppy-bank-3ca43cd3.md) `company:poppy-bank`
- [Pacific Hospitality Group / The Meritage Resort](../organization/46/org-pacific-hospitality-group-4684d907.md) `org:pacific-hospitality-group`
- [California Farm Bureau Federation](../organization/3d/organization-california-farm-bureau-federation-3da6f1ad.md) `organization:california-farm-bureau-federation`
- [Brian Kane](../person/16/person-brian-kane-1623f9e9.md) `person:brian-kane`

