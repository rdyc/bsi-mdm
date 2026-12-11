# 07 Reference data and dictionaries

> Reference tables and the dictionary (.dic) files behind them.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-07 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

* **Reference tables** (`ReferenceTable`, 21) are Informatica Reference Tables stored in the staging DB (`Ref_Connection`) / `CMX_ORS`. Standardiser transformations replace dictionary variants by the standard value.
* **`.dic` files** (folders `IDQ_Cleansing`, `Data_Reference`) are the CSV dictionary exports of those tables: first column = standard value, remaining columns = variants (one per column, blank-padded).
* `Reference_Kelurahan.dic` / `Reference_Kelurahan_1.dic` and `Reference_Kecamatan` / `_1` are near-copies at different generations; see findings.

| Reference table | Connection | Columns | Dic rows | Dic bytes | Used by (#) | Used by |
|---|---|---|---|---|---|---|
| C_BO_DISTRICT | CMX_ORS | ROWID_OBJECT, CREATOR, CREATE_DATE, UPDATED_BY |  |  | 2 | r_indv_kabupaten, r_nindv_kota_kabupaten |
| Reference_Alamat | Ref_Connection | column, column1, column2, column3 | 21 | 1282 | 9 | CopyOf_mpl_alamat_new, mpl_alamat, mpl_alamat_gabungan, mpl_alamat_gabungan2 ... |
| Reference_Kota_Kabupaten | Ref_Connection | Field1, Field2, Field3, Field4 | 753 | 134164 | 1 | mpl_kabupaten |
| Reference_Provinsi | Ref_Connection | provinsi, provinsi_1, provinsi_2, provinsi_3 | 40 | 3515 | 4 | mpl_alamat_last, mpl_alamat_new, mpl_prov, mpl_prov_not_null |
| indv_nama_ibu_kandung_lama | Ref_Connection | indv_nama_ibu_kandung_lama | 0 | 0 | 0 |  |
| reff_jenis_pekerjaan | CMX_ORS | ROWID_OBJECT, CREATOR, CREATE_DATE, UPDATED_BY |  |  | 0 |  |
| reff_negara | CMX_ORS | ROWID_OBJECT, CREATOR, CREATE_DATE, UPDATED_BY |  |  | 0 |  |
| Reference_Agama | Ref_Connection | column, column1, column2, column3 | 8 | 402 | 1 | mpl_agama |
| Reference_Alamat | Ref_Connection | column, column1, column2, column3 | 21 | 1282 | 9 | CopyOf_mpl_alamat_new, mpl_alamat, mpl_alamat_gabungan, mpl_alamat_gabungan2 ... |
| Reference_Alamat_Gabungan | Ref_Connection | KODEPOS, PROVINSI, KABUPATEN, KECAMATAN | 95317 | 5608823 | 0 |  |
| Reference_Alamat_Indonesia | Ref_Connection | Field1, Field2, Field3, Field4 | 11464 | 698146 | 2 | mpl_alamat_last, mpl_alamat_new |
| Reference_Badan_Usaha | Ref_Connection | column, column1, column2, column3 | 25 | 1021 | 1 | mpl_nama_lengkap |
| Reference_Cleansing_Custom_String | Ref_Connection | column, column1, column2, column3 | 4 | 212 | 0 |  |
| Reference_Consent_Nasabah | Ref_Connection | column, column1, column2, column3 | 4 | 167 | 0 |  |
| Reference_Custom_Name | Ref_Connection | column, column1, column2, column3 | 13 | 1168 | 3 | mpl_nama_lengkap, mpl_nama_no_title, mpl_nama_no_title_standalone |
| Reference_Gelar_Belakang | Ref_Connection | column, column1, column2, column3 | 238 | 20954 | 3 | mpl_nama_lengkap, mpl_nama_no_title, mpl_nama_no_title_standalone |
| Reference_Gelar_Depan | Ref_Connection | column, column1, column2, column3 | 33 | 1738 | 3 | mpl_nama_lengkap, mpl_nama_no_title, mpl_nama_no_title_standalone |
| Reference_Gender | Ref_Connection | column, column1, column2, column3 | 3 | 127 | 2 | mpl_gender, mpl_gender_standalone |
| Reference_Hubungan_Nasabah | Ref_Connection | column, column1, column2 | 15 | 1220 | 1 | mpl_hubungan_nasabah |
| Reference_Hubungan_Nasabah_Bank_1 | Ref_Connection | Field1, Field2 | 15 | 1175 | 0 |  |
| Reference_Jabatan_Pengurus | Ref_Connection | column, column1, column2, column3 | 24 | 948 | 1 | mpl_jabatan_pengurus |
| Reference_Jenis_Identitas | Ref_Connection | column, column1, column2, column3 | 19 | 532 | 1 | mpl_jenis_identitas |
| Reference_Kecamatan | Ref_Connection | Field1, Field2, column, column3 | 4857 | 231469 | 2 | mpl_kec_not_null, mpl_kecamatan_isnull |
| Reference_Kecamatan_1 | Ref_Connection | kecamatan, kecamatan_1, kecamatan_2, kecamatan_5 | 4857 | 346773 | 1 | mpl_kecamatan_isnull |
| Reference_Kelompok_Nasabah | Ref_Connection | column, column1, column2, column3 | 23 | 842 | 1 | mpl_kelompok_nasabah |
| Reference_Kelompok_Nasabah_1 | Ref_Connection | Field1, Field2, Field3, Field4 | 23 | 940 | 0 |  |
| Reference_Kelurahan | Ref_Connection | kelurahan, kelurahan_1, kelurahan_2, kelurahan_3 | 7377 | 609040 | 0 |  |
| Reference_Kelurahan_1 | Ref_Connection | kelurahan, kelurahan_1, kelurahan_2, kelurahan_4 | 7369 | 525237 | 0 |  |
| Reference_Kode_Negara | Ref_Connection | Field1, Field2, Field3, Field4 | 266 | 6747 | 3 | mpl_kewarganegaraan, mpl_kewarganegaraan_standalone, mpl_kode_negara |
| Reference_Kota_Kabupaten | Ref_Connection | Field1, Field2, Field3, Field4 | 753 | 134164 | 1 | mpl_kabupaten |
| Reference_Kota_Kabupaten1 | Ref_Connection | column1, column2, column3, column4 | 767 | 155359 | 4 | mpl_alamat_new, mpl_kabupaten_not_null, mpl_kota_pengurus, mpl_recover_lagi |
| Reference_Kota_Provinsi | Ref_Connection | province_name, city_name | 582 | 22697 | 2 | mpl_alamat_gabungan, mpl_prov |
| Reference_Kota_Sem | Ref_Connection | Field1, Field2 | 600 | 19002 | 1 | mpl_exa |
| Reference_Marital_Status | Ref_Connection | column, column1, column2, column3 | 9 | 519 | 2 | mpl_marital_status, mpl_recover_lagi |
| Reference_Negara_Sementara | Ref_Connection | Field1, Field2 | 18 | 250 | 1 | mpl_negara |
| Reference_Pendidikan | Ref_Connection | column, column1, column2, column3 | 15 | 752 | 1 | mpl_pendidikan |
| Reference_Prov_Sem | Ref_Connection | Field1, Field2 | 600 | 14408 | 1 | mpl_exa |
| Reference_Provinsi | Ref_Connection | provinsi, provinsi_1, provinsi_2, provinsi_3 | 40 | 3515 | 4 | mpl_alamat_last, mpl_alamat_new, mpl_prov, mpl_prov_not_null |
| Reference_Risk_Profile | Ref_Connection | column, column1, column2, column3 | 5 | 87 | 1 | mpl_risk_profile |
| Reference_Status_Pekerjaan | Ref_Connection | column, column1, column2, column3 | 15 | 580 | 1 | mpl_status_pekerjaan |
| Reference_Sumber_Dana | Ref_Connection | column, column1, column2, column3 | 10 | 580 | 1 | mpl_sumber_dana |

---
_MDM_BSI-DOC-07 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
