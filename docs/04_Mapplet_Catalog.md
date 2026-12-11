# 04 Mapplet catalog

> Catalogue of all mapplets and where they are used.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-04 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

154 mapplets. `mpl_*` are cleansing/standardisation helpers, `r_indv_*` / `r_nindv_*` are the data-quality **rule** mapplets used by profiling (individual / non-individual customer).

| Mapplet | Folder | In | Out | Used by (#) | Findings |
|---|---|---|---|---|---|
| [CopyOf_mpl_alamat_new](mapplets/CopyOf_mpl_alamat_new.md) | IDQ_Cleansing | 1 | 1 | 1 | F-09 |
| [mpl_agama](mapplets/mpl_agama.md) | IDQ_Cleansing | 1 | 1 | 21 |  |
| [mpl_alamat](mapplets/mpl_alamat.md) | IDQ_Cleansing | 4 | 4 | 16 | F-09 |
| [mpl_alamat_gabungan](mapplets/mpl_alamat_gabungan.md) | IDQ_Cleansing | 7 | 7 | 0 | F-09, F-34 |
| [mpl_alamat_gabungan2](mapplets/mpl_alamat_gabungan2.md) | IDQ_Cleansing | 1 | 1 | 3 |  |
| [mpl_alamat_last](mapplets/mpl_alamat_last.md) | IDQ_Cleansing | 5 | 5 | 3 |  |
| [mpl_alamat_new](mapplets/mpl_alamat_new.md) | IDQ_Cleansing | 7 | 7 | 16 | F-09 |
| [mpl_consent_nasabah](mapplets/mpl_consent_nasabah.md) | IDQ_Cleansing | 2 | 1 | 5 |  |
| [mpl_exa](mapplets/mpl_exa.md) | IDQ_Cleansing | 4 | 4 | 1 |  |
| [mpl_fraction_time](mapplets/mpl_fraction_time.md) | S09_HC_Asscend | 1 | 1 | 2 |  |
| [mpl_gender](mapplets/mpl_gender.md) | IDQ_Cleansing | 3 | 3 | 16 |  |
| [mpl_gender_standalone](mapplets/mpl_gender_standalone.md) | IDQ_Cleansing | 1 | 1 | 4 |  |
| [mpl_hubungan_nasabah](mapplets/mpl_hubungan_nasabah.md) | IDQ_Cleansing | 1 | 1 | 4 |  |
| [mpl_jabatan_pengurus](mapplets/mpl_jabatan_pengurus.md) | IDQ_Cleansing | 1 | 1 | 19 |  |
| [mpl_jenis_identitas](mapplets/mpl_jenis_identitas.md) | IDQ_Cleansing | 3 | 3 | 19 |  |
| [mpl_kabupaten](mapplets/mpl_kabupaten.md) | IDQ_Cleansing | 3 | 3 | 1 |  |
| [mpl_kabupaten_not_null](mapplets/mpl_kabupaten_not_null.md) | IDQ_Cleansing | 1 | 1 | 1 |  |
| [mpl_kec_not_null](mapplets/mpl_kec_not_null.md) | IDQ_Cleansing | 1 | 1 | 1 |  |
| [mpl_kecamatan_isnull](mapplets/mpl_kecamatan_isnull.md) | IDQ_Cleansing | 3 | 3 | 1 |  |
| [mpl_kel_not_null](mapplets/mpl_kel_not_null.md) | IDQ_Cleansing | 1 | 1 | 1 |  |
| [mpl_kelompok_nasabah](mapplets/mpl_kelompok_nasabah.md) | IDQ_Cleansing | 1 | 1 | 19 |  |
| [mpl_kelurahan_isnull](mapplets/mpl_kelurahan_isnull.md) | IDQ_Cleansing | 3 | 2 | 1 |  |
| [mpl_kewarganegaraan](mapplets/mpl_kewarganegaraan.md) | IDQ_Cleansing | 3 | 3 | 16 |  |
| [mpl_kewarganegaraan_standalone](mapplets/mpl_kewarganegaraan_standalone.md) | IDQ_Cleansing | 1 | 1 | 4 |  |
| [mpl_kode_negara](mapplets/mpl_kode_negara.md) | IDQ_Cleansing | 3 | 3 | 16 |  |
| [mpl_kota_pengurus](mapplets/mpl_kota_pengurus.md) | IDQ_Cleansing | 1 | 1 | 16 |  |
| [mpl_marital_status](mapplets/mpl_marital_status.md) | IDQ_Cleansing | 4 | 2 | 21 |  |
| [mpl_nama](mapplets/mpl_nama.md) | IDQ_Cleansing | 4 | 3 | 16 | F-09 |
| [mpl_nama_ibu_kandung](mapplets/mpl_nama_ibu_kandung.md) | IDQ_Cleansing | 1 | 1 | 20 | F-09 |
| [mpl_nama_identitas_standalone](mapplets/mpl_nama_identitas_standalone.md) | IDQ_Cleansing | 1 | 1 | 4 |  |
| [mpl_nama_lengkap](mapplets/mpl_nama_lengkap.md) | IDQ_Cleansing | 1 | 1 | 16 | F-09 |
| [mpl_nama_no_title](mapplets/mpl_nama_no_title.md) | IDQ_Cleansing | 1 | 1 | 16 | F-09 |
| [mpl_nama_no_title_standalone](mapplets/mpl_nama_no_title_standalone.md) | IDQ_Cleansing | 1 | 1 | 1 |  |
| [mpl_nama_pengurus](mapplets/mpl_nama_pengurus.md) | IDQ_Cleansing | 1 | 1 | 3 | F-09 |
| [mpl_nama_tertukar](mapplets/mpl_nama_tertukar.md) | IDQ_Cleansing | 2 | 2 | 1 |  |
| [mpl_negara](mapplets/mpl_negara.md) | IDQ_Cleansing | 5 | 5 | 3 |  |
| [mpl_no_telp_hp](mapplets/mpl_no_telp_hp.md) | IDQ_Cleansing | 6 | 6 | 16 |  |
| [mpl_nomor_identitas](mapplets/mpl_nomor_identitas.md) | IDQ_Cleansing | 7 | 4 | 16 |  |
| [mpl_nomor_identitas_standalone](mapplets/mpl_nomor_identitas_standalone.md) | IDQ_Cleansing | 1 | 1 | 4 |  |
| [mpl_pendidikan](mapplets/mpl_pendidikan.md) | IDQ_Cleansing | 1 | 1 | 21 |  |
| [mpl_prov](mapplets/mpl_prov.md) | IDQ_Cleansing | 4 | 3 | 1 |  |
| [mpl_prov_not_null](mapplets/mpl_prov_not_null.md) | IDQ_Cleansing | 1 | 1 | 1 |  |
| [mpl_recover_lagi](mapplets/mpl_recover_lagi.md) | IDQ_Cleansing | 11 | 11 | 3 |  |
| [mpl_risk_profile](mapplets/mpl_risk_profile.md) | IDQ_Cleansing | 1 | 1 | 21 |  |
| [mpl_rules](mapplets/mpl_rules.md) | Profilings | 75 | 163 | 17 |  |
| [mpl_spcl_chr](mapplets/mpl_spcl_chr.md) | IDQ_Cleansing | 8 | 8 | 16 | F-09 |
| [mpl_spcl_chr_numeric](mapplets/mpl_spcl_chr_numeric.md) | IDQ_Cleansing | 5 | 5 | 16 |  |
| [mpl_spcl_chr_standalone](mapplets/mpl_spcl_chr_standalone.md) | IDQ_Cleansing | 1 | 1 | 4 |  |
| [mpl_status_pekerjaan](mapplets/mpl_status_pekerjaan.md) | IDQ_Cleansing | 1 | 1 | 19 |  |
| [mpl_sumber_dana](mapplets/mpl_sumber_dana.md) | IDQ_Cleansing | 2 | 2 | 16 |  |
| [mpl_tipe_nasabah_standalone](mapplets/mpl_tipe_nasabah_standalone.md) | IDQ_Cleansing | 1 | 1 | 4 |  |
| [r_indv_alamat](mapplets/r_indv_alamat.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_indv_alamat_perusahaan](mapplets/r_indv_alamat_perusahaan.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 |  |
| [r_indv_alamat_sesuai_domisili_bo](mapplets/r_indv_alamat_sesuai_domisili_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 |  |
| [r_indv_alamat_tempat_kerja_bo](mapplets/r_indv_alamat_tempat_kerja_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 |  |
| [r_indv_desa_kelurahan](mapplets/r_indv_desa_kelurahan.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 0 | F-34 |
| [r_indv_gol_nasabah_lbus](mapplets/r_indv_gol_nasabah_lbus.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_indv_hubungan_nasabah_siswa_nasabah_exa](mapplets/r_indv_hubungan_nasabah_siswa_nasabah_exa.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 |  |
| [r_indv_jenis_identitas](mapplets/r_indv_jenis_identitas.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 | F-26 |
| [r_indv_jenis_identitas_bo](mapplets/r_indv_jenis_identitas_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 | F-26 |
| [r_indv_jenis_kelamin](mapplets/r_indv_jenis_kelamin.md) | MDM_DQ_Reusable_Rules | 5 | 2 | 2 |  |
| [r_indv_jenis_kelamin_bo](mapplets/r_indv_jenis_kelamin_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 | F-26 |
| [r_indv_jenis_pekerjaan](mapplets/r_indv_jenis_pekerjaan.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 | F-26 |
| [r_indv_jumlah_sumber_dana](mapplets/r_indv_jumlah_sumber_dana.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 | F-26 |
| [r_indv_jumlah_tanggungan](mapplets/r_indv_jumlah_tanggungan.md) | MDM_DQ_Reusable_Rules | 5 | 1 | 2 |  |
| [r_indv_kabupaten](mapplets/r_indv_kabupaten.md) | MDM_DQ_Reusable_Rules | 4 | 2 | 2 | F-26 |
| [r_indv_kecamatan](mapplets/r_indv_kecamatan.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_indv_kelurahan](mapplets/r_indv_kelurahan.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_indv_kewarganegaraan_bo](mapplets/r_indv_kewarganegaraan_bo.md) | MDM_DQ_Reusable_Rules | 4 | 1 | 2 | F-26 |
| [r_indv_kodepos](mapplets/r_indv_kodepos.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_indv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo](mapplets/r_indv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo.md) | MDM_DQ_Reusable_Rules | 4 | 1 | 2 |  |
| [r_indv_nama_ibu_kandung](mapplets/r_indv_nama_ibu_kandung.md) | MDM_DQ_Reusable_Rules | 5 | 2 | 2 |  |
| [r_indv_nama_lengkap](mapplets/r_indv_nama_lengkap.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 |  |
| [r_indv_nama_pasangan](mapplets/r_indv_nama_pasangan.md) | MDM_DQ_Reusable_Rules | 8 | 1 | 2 |  |
| [r_indv_nama_perusahaan_atau_nama_sekolah](mapplets/r_indv_nama_perusahaan_atau_nama_sekolah.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 |  |
| [r_indv_nama_sesuai_identitas](mapplets/r_indv_nama_sesuai_identitas.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_indv_negara](mapplets/r_indv_negara.md) | MDM_DQ_Reusable_Rules | 4 | 2 | 2 | F-26 |
| [r_indv_no_identitas_bo](mapplets/r_indv_no_identitas_bo.md) | MDM_DQ_Reusable_Rules | 4 | 1 | 2 |  |
| [r_indv_no_telp_seluler_bo](mapplets/r_indv_no_telp_seluler_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 |  |
| [r_indv_no_tlp](mapplets/r_indv_no_tlp.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 |  |
| [r_indv_no_tlp_hp](mapplets/r_indv_no_tlp_hp.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 |  |
| [r_indv_no_tlp_tempat_kerja_bo](mapplets/r_indv_no_tlp_tempat_kerja_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 |  |
| [r_indv_nomor_identitas](mapplets/r_indv_nomor_identitas.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 |  |
| [r_indv_nomor_identitas_pasangan](mapplets/r_indv_nomor_identitas_pasangan.md) | MDM_DQ_Reusable_Rules | 6 | 1 | 2 |  |
| [r_indv_npwp](mapplets/r_indv_npwp.md) | MDM_DQ_Reusable_Rules | 4 | 2 | 2 |  |
| [r_indv_pekerjaan_bo](mapplets/r_indv_pekerjaan_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 | F-26 |
| [r_indv_pendidikan](mapplets/r_indv_pendidikan.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 | F-26 |
| [r_indv_provinsi](mapplets/r_indv_provinsi.md) | MDM_DQ_Reusable_Rules | 4 | 2 | 2 | F-26 |
| [r_indv_status_perkawinan](mapplets/r_indv_status_perkawinan.md) | MDM_DQ_Reusable_Rules | 4 | 2 | 2 | F-26 |
| [r_indv_status_pernikahan_bo](mapplets/r_indv_status_pernikahan_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 | F-26 |
| [r_indv_sumber_dana](mapplets/r_indv_sumber_dana.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 | F-26 |
| [r_indv_sumber_dana_bo](mapplets/r_indv_sumber_dana_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 | F-26 |
| [r_indv_tanggal_lahir_bo](mapplets/r_indv_tanggal_lahir_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 |  |
| [r_indv_tanggal_lahir_pasangan](mapplets/r_indv_tanggal_lahir_pasangan.md) | MDM_DQ_Reusable_Rules | 5 | 1 | 2 |  |
| [r_indv_tempat_lahir](mapplets/r_indv_tempat_lahir.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 |  |
| [r_indv_tempat_lahir_bo](mapplets/r_indv_tempat_lahir_bo.md) | MDM_DQ_Reusable_Rules | 6 | 1 | 2 |  |
| [r_indv_tgl_expired_id_yyyymmdd](mapplets/r_indv_tgl_expired_id_yyyymmdd.md) | MDM_DQ_Reusable_Rules | 4 | 1 | 2 |  |
| [r_indv_tgl_lahir](mapplets/r_indv_tgl_lahir.md) | MDM_DQ_Reusable_Rules | 5 | 2 | 2 |  |
| [r_indv_warga_negara](mapplets/r_indv_warga_negara.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 | F-26 |
| [r_nindv_alamat_perusahaan](mapplets/r_nindv_alamat_perusahaan.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_alamat_sesuai_domisili_bo](mapplets/r_nindv_alamat_sesuai_domisili_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_alamat_tempat_kerja_bo](mapplets/r_nindv_alamat_tempat_kerja_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_alamatpengurus_alamatpenanggungjawab1](mapplets/r_nindv_alamatpengurus_alamatpenanggungjawab1.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_bentuk_badan_usaha](mapplets/r_nindv_bentuk_badan_usaha.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 | F-26 |
| [r_nindv_bidangusaha_jenisaktivitas_jeniskegiatan](mapplets/r_nindv_bidangusaha_jenisaktivitas_jeniskegiatan.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_desa_kelurahan](mapplets/r_nindv_desa_kelurahan.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_gol_nasabah_lbus](mapplets/r_nindv_gol_nasabah_lbus.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 | F-26 |
| [r_nindv_hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah](mapplets/r_nindv_hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 1 | F-26 |
| [r_nindv_jabatanpengurus_jabatanpenanggungjawab](mapplets/r_nindv_jabatanpengurus_jabatanpenanggungjawab.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 | F-26 |
| [r_nindv_jenis_identitas_bo](mapplets/r_nindv_jenis_identitas_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 | F-26 |
| [r_nindv_jenis_identitas_pengurus_penanggungjawab](mapplets/r_nindv_jenis_identitas_pengurus_penanggungjawab.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 | F-26 |
| [r_nindv_jenis_kelamin_bo](mapplets/r_nindv_jenis_kelamin_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 1 | F-26 |
| [r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab](mapplets/r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab.md) | MDM_DQ_Reusable_Rules | 5 | 2 | 2 |  |
| [r_nindv_jenispekerjaan_pengurus](mapplets/r_nindv_jenispekerjaan_pengurus.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 | F-26 |
| [r_nindv_jumlah_sumber_dana](mapplets/r_nindv_jumlah_sumber_dana.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_kecamatan](mapplets/r_nindv_kecamatan.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 |  |
| [r_nindv_kecamatan_pengurus](mapplets/r_nindv_kecamatan_pengurus.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_kelurahan_pengurus](mapplets/r_nindv_kelurahan_pengurus.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_kewarganegaraan](mapplets/r_nindv_kewarganegaraan.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 | F-26 |
| [r_nindv_kewarganegaraan_bo](mapplets/r_nindv_kewarganegaraan_bo.md) | MDM_DQ_Reusable_Rules | 4 | 1 | 2 | F-26 |
| [r_nindv_kewarganegaraan_pengurus_penanggungjawab](mapplets/r_nindv_kewarganegaraan_pengurus_penanggungjawab.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 |  |
| [r_nindv_kode_pos](mapplets/r_nindv_kode_pos.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_kode_pos_pengurus](mapplets/r_nindv_kode_pos_pengurus.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_kota_kabupaten](mapplets/r_nindv_kota_kabupaten.md) | MDM_DQ_Reusable_Rules | 4 | 2 | 2 | F-26 |
| [r_nindv_kota_pengurus_penanggungjawab](mapplets/r_nindv_kota_pengurus_penanggungjawab.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo](mapplets/r_nindv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 |  |
| [r_nindv_nama_lengkap](mapplets/r_nindv_nama_lengkap.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_namapengurus_namapenanggungjawab](mapplets/r_nindv_namapengurus_namapenanggungjawab.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_negara](mapplets/r_nindv_negara.md) | MDM_DQ_Reusable_Rules | 4 | 2 | 2 | F-26 |
| [r_nindv_negara_pengurus_penanggungjawab](mapplets/r_nindv_negara_pengurus_penanggungjawab.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_no_akta](mapplets/r_nindv_no_akta.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_no_hp_pengurus](mapplets/r_nindv_no_hp_pengurus.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_no_identitas_bo](mapplets/r_nindv_no_identitas_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 |  |
| [r_nindv_no_telp_seluler_bo](mapplets/r_nindv_no_telp_seluler_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_no_tlp_kantor](mapplets/r_nindv_no_tlp_kantor.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_no_tlp_tempat_kerja_bo](mapplets/r_nindv_no_tlp_tempat_kerja_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_nomor_identitas_pengurus_penanggungjawab](mapplets/r_nindv_nomor_identitas_pengurus_penanggungjawab.md) | MDM_DQ_Reusable_Rules | 5 | 2 | 2 |  |
| [r_nindv_nosiup_nolegalitas](mapplets/r_nindv_nosiup_nolegalitas.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_npwp](mapplets/r_nindv_npwp.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_npwp_pengurus](mapplets/r_nindv_npwp_pengurus.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_pekerjaan_bo](mapplets/r_nindv_pekerjaan_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 | F-26 |
| [r_nindv_propinsi](mapplets/r_nindv_propinsi.md) | MDM_DQ_Reusable_Rules | 4 | 2 | 2 | F-26 |
| [r_nindv_provinsi_pengurus](mapplets/r_nindv_provinsi_pengurus.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_status_pernikahan_bo](mapplets/r_nindv_status_pernikahan_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 | F-26 |
| [r_nindv_sumber_dana](mapplets/r_nindv_sumber_dana.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_sumber_dana_bo](mapplets/r_nindv_sumber_dana_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 | F-26 |
| [r_nindv_tanggal_lahir_bo](mapplets/r_nindv_tanggal_lahir_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_tanggal_lahir_pengurus_penanggungjawab](mapplets/r_nindv_tanggal_lahir_pengurus_penanggungjawab.md) | MDM_DQ_Reusable_Rules | 4 | 2 | 2 |  |
| [r_nindv_tempat_lahir_bo](mapplets/r_nindv_tempat_lahir_bo.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_tempat_lahir_pengurus_penanggungjawab](mapplets/r_nindv_tempat_lahir_pengurus_penanggungjawab.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |
| [r_nindv_tempat_pendirian](mapplets/r_nindv_tempat_pendirian.md) | MDM_DQ_Reusable_Rules | 2 | 1 | 2 |  |
| [r_nindv_tgl_akta](mapplets/r_nindv_tgl_akta.md) | MDM_DQ_Reusable_Rules | 3 | 2 | 2 |  |
| [r_nindv_tgl_expired_id_yyyymmdd_bo](mapplets/r_nindv_tgl_expired_id_yyyymmdd_bo.md) | MDM_DQ_Reusable_Rules | 3 | 1 | 2 |  |
| [r_nindv_tglterbitsiup_legalitas](mapplets/r_nindv_tglterbitsiup_legalitas.md) | MDM_DQ_Reusable_Rules | 2 | 2 | 2 |  |

---
_MDM_BSI-DOC-04 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
