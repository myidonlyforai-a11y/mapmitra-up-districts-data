# UP districts (modified geoBoundaries data)

75 district boundaries of Uttar Pradesh, used in the Map Mitra app (Android, `com.mapmitra.atlas`).

**Source:** geoBoundaries gbOpen IND ADM2 (Pathways Data Pvt. Ltd., lgdirectory.gov.in, 2021), www.geoboundaries.org.
**Licence:** Open Data Commons Open Database License (ODbL) 1.0, https://opendatacommons.org/licenses/odbl/1-0/
This database is a Derivative Database of the source and is shared under the same licence (ODbL 1.0).

**Changes made:** (1) kept only the 75 districts that fall inside the Uttar Pradesh state outline (geoBoundaries ADM1);
(2) shapes simplified (tolerance 0.01 degree); (3) 10 older district names replaced with current names
(Allahabad→Prayagraj, Faizabad→Ayodhya, Kanshiram Nagar→Kasganj, Mahamaya Nagar→Hathras, Jyotiba Phule Nagar→Amroha,
Samli→Shamli, Kheri→Lakhimpur Kheri, Sant Ravidas Nagar (Bhadohi)→Bhadohi, Bara Banki→Barabanki, Mahrajganj→Maharajganj);
the original name is kept in `geoBoundaries_name`.

Not affiliated with any government body. For education only; not for legal or survey use.
Script: `export_up_districts.py` (copy from the Map Mitra repository).
