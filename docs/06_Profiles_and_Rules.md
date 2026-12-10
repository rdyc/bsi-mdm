# 06 Profiles and data-quality rules

> Profiles, their rule bindings and the data-quality rule mapplets.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-06 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

Profiles (`PRF_*`) are column profiles with embedded rule bindings. Each is fed by a `m_prf_*` mapping that reads `HIST_*` and writes `PRF_*` using the `r_indv_*` / `r_nindv_*` rule mapplets (48 individual, 55 non-individual).

| Profile | Description (start) | Profiled object | Fields | Profile task name | Saved |
|---|---|---|---|---|---|
| PRF_APPEL_IKURMA | Profilling untuk surrounding Appel iKurma. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-Indiv | HIST_APPEL | 262 | PRF_APPEL_IKURMA | 09/21/2026:04:18:52.495 |
| PRF_BSI_SMART | Profilling untuk surrounding BSI Smart. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-Individu | HIST_BSI_SMART | 262 | PRF_APPEL_IKURMA | 11/11/2026:08:28:29.407 |
| PRF_BYOND | Profilling untuk surrounding BYOND. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-Individu: 10 | HIST_BYOND | 262 | PRF_APPEL_IKURMA | 09/21/2026:04:18:52.495 |
| PRF_CORE_BANKING | Profilling untuk surrounding Core Banking. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-Individ | HIST_CORE_BANKING | 265 | PRF_CORE_BANKING | 09/21/2026:04:18:52.495 |
| PRF_EXA | Profilling untuk surrounding EXA. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-Individu: 100 | HIST_EXA | 262 | PRF_APPEL_IKURMA | 09/21/2026:04:18:52.495 |
| PRF_HC_ASSCEND | Profilling untuk surrounding HC Asscend. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-Individ | HIST_HC_ASSCEND | 262 | PRF_APPEL_IKURMA | 09/21/2026:04:18:52.495 |
| PRF_HC_FCOS | Profilling untuk surrounding HC FCOS. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-Individu: | HIST_HC_FCOS | 262 | PRF_APPEL_IKURMA | 09/21/2026:04:18:52.495 |
| PRF_JFAST | Profilling untuk surrounding JFAST. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-Individu: 10 | HIST_JFAST | 262 | PRF_APPEL_IKURMA | 09/21/2026:04:18:52.495 |
| PRF_NOS_CILEM | Profilling untuk surrounding NOS Classic Cilem. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-In | HIST_APPEL | 262 | PRF_APPEL_IKURMA | 11/25/2026:07:41:58.492 |
| PRF_NOS_GADAI | Profilling untuk surrounding NOS Classic Gadai. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non- | HIST_NOS_GADAI | 262 | PRF_APPEL_IKURMA | 11/25/2026:07:40:24.297 |
| PRF_NOS_MEDINA | Profilling untuk surrounding NOS Medina. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-Individ | HIST_NOS_MEDINA | 262 | PRF_APPEL_IKURMA | 11/25/2026:07:38:09.704 |
| PRF_NOS_MIGOL | Profilling untuk surrounding NOS Classic Migol. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non- | HIST_NOS_MIGOL | 262 | PRF_APPEL_IKURMA | 11/25/2026:07:36:15.979 |
| PRF_NOS_MIGOL_TOPUP | Profilling untuk surrounding NOS Classic Migol Top Up. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. ( | HIST_NOS_MIGOL_TOPUP | 262 | PRF_APPEL_IKURMA | 11/25/2026:07:34:31.262 |
| PRF_NOS_PRAPEN | Profilling untuk surrounding NOS Classic Prapen. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non | HIST_NOS_PRAPEN | 262 | PRF_APPEL_IKURMA | 11/25/2026:07:33:33.908 |
| PRF_NOS_SLA_REALTIME | Profilling untuk surrounding NOS Classic SLA. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-In | HIST_NOS_SLA_REALTIME | 262 | PRF_APPEL_IKURMA | 09/21/2026:04:18:52.495 |
| PRF_VIEW_CUSTOMER360 |  | VIEW_CUSTOMER360 | 284 | PRF_PL | 12/04/2026:08:26:48.998 |
| PRF_VIEW_CUSTOMER361 |  | VIEW_CUSTOMER360 | 284 | PRF_PL | 09/21/2026:04:18:52.495 |
| PRF_WISE | Profilling untuk surrounding WISE. Validasi kualitas data Nasabah: (1) Individu: 93 Rule Audit + 200 Rule Regulator. (2) Non-Individu: 100 | HIST_WISE | 262 | PRF_APPEL_IKURMA | 11/25/2026:07:29:18.835 |

## Rule mapplets

| Mapplet | Inputs | Outputs | Used by (#) |
|---|---|---|---|
| [r_indv_alamat](mapplets/r_indv_alamat.md) | alamat, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_indv_alamat_perusahaan](mapplets/r_indv_alamat_perusahaan.md) | Status_Pekerjaan, Alamat_Perusahaan, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_indv_alamat_sesuai_domisili_bo](mapplets/r_indv_alamat_sesuai_domisili_bo.md) | Alamat_sesuai_domisili_bo, Tipe_Nasabah, Jenis_Pekerjaan | Output | 2 |
| [r_indv_alamat_tempat_kerja_bo](mapplets/r_indv_alamat_tempat_kerja_bo.md) | Alamat_Tempat_Kerja_Bo, Status_Pekerjaan, Tipe_Nasabah | Output | 2 |
| [r_indv_desa_kelurahan](mapplets/r_indv_desa_kelurahan.md) | Desa_Kelurahan, Tipe_Nasabah | Output, Output_Lama | 0 |
| [r_indv_gol_nasabah_lbus](mapplets/r_indv_gol_nasabah_lbus.md) | Gol_Nasabah_Lbus, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_indv_hubungan_nasabah_siswa_nasabah_exa](mapplets/r_indv_hubungan_nasabah_siswa_nasabah_exa.md) | Jenis_Pekerjaan, Tipe_Nasabah, HUBUNGAN_NASABAH_SISWA_EXA | Output | 2 |
| [r_indv_jenis_identitas](mapplets/r_indv_jenis_identitas.md) | Jenis_Identitas, Warga_Negara, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_indv_jenis_identitas_bo](mapplets/r_indv_jenis_identitas_bo.md) | Jenis_Pekerjaan, Jenis_Identitas_BO, Tipe_Nasabah | Output | 2 |
| [r_indv_jenis_kelamin](mapplets/r_indv_jenis_kelamin.md) | Jenis_Kelamin, Jenis_Identitas, Nomor_Identitas, Tgl_Lahir, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_indv_jenis_kelamin_bo](mapplets/r_indv_jenis_kelamin_bo.md) | Jenis_Pekerjaan, Jenis_Kelamin_BO, Tipe_Nasabah | Output | 2 |
| [r_indv_jenis_pekerjaan](mapplets/r_indv_jenis_pekerjaan.md) | Jenis_Pekerjaan, Tipe_Nasabah, Jenis_Identitas | Output, Output_lama | 2 |
| [r_indv_jumlah_sumber_dana](mapplets/r_indv_jumlah_sumber_dana.md) | Jumlah_Sumber_Dana, Tipe_Nasabah, Jenis_Identitas | Output, Output_lama | 2 |
| [r_indv_jumlah_tanggungan](mapplets/r_indv_jumlah_tanggungan.md) | Jumlah_Tanggungan, CIF, Status_Perkawinan, Tipe_Nasabah, Jenis_Identitas | Output | 2 |
| [r_indv_kabupaten](mapplets/r_indv_kabupaten.md) | Kabupaten, Provinsi, Negara, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_indv_kecamatan](mapplets/r_indv_kecamatan.md) | Kecamatan, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_indv_kelurahan](mapplets/r_indv_kelurahan.md) | Desa_Kelurahan, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_indv_kewarganegaraan_bo](mapplets/r_indv_kewarganegaraan_bo.md) | Kewarganegaraan_BO, Jenis_Pekerjaan, Jenis_Identitas_BO, Tipe_Nasabah | Output | 2 |
| [r_indv_kodepos](mapplets/r_indv_kodepos.md) | Kodepos, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_indv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo](mapplets/r_indv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo.md) | Jenis_Pekerjaan, Nama_Identitas, Tipe_Nasabah, Tempat_Lahir_BO | Output | 2 |
| [r_indv_nama_ibu_kandung](mapplets/r_indv_nama_ibu_kandung.md) | nama_ibu_kandung, nama_identitas, nama_lengkap, tempat_lahir, Tipe_Nasabah | output, output_lama | 2 |
| [r_indv_nama_lengkap](mapplets/r_indv_nama_lengkap.md) | nama_lengkap, nama_ibu_kandung, Tipe_Nasabah | output, output_lama | 2 |
| [r_indv_nama_pasangan](mapplets/r_indv_nama_pasangan.md) | CIF, Status_Perkawinan, Nama_Pasangan, Nama_Lengkap, Nama_Identitas, Tempat_Lahir, Tipe_Nasabah, Jenis_Identitas | Output | 2 |
| [r_indv_nama_perusahaan_atau_nama_sekolah](mapplets/r_indv_nama_perusahaan_atau_nama_sekolah.md) | Nama_Perusahaan_1, Status_Pekerjaan, Tipe_nasabah | Output, Output_lama | 2 |
| [r_indv_nama_sesuai_identitas](mapplets/r_indv_nama_sesuai_identitas.md) | Nama_Identitas, TIpe_Nasabah | Output | 2 |
| [r_indv_negara](mapplets/r_indv_negara.md) | Kabupaten, Provinsi, Negara, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_indv_no_identitas_bo](mapplets/r_indv_no_identitas_bo.md) | No_Identitas_Bo, Tipe_Nasabah, Jenis_identitas, Jenis_Pekerjaan | Output | 2 |
| [r_indv_no_telp_seluler_bo](mapplets/r_indv_no_telp_seluler_bo.md) | NO_TELP_SELULER_BO, Jenis_Pekerjaan, Tipe_Nasabah | Output | 2 |
| [r_indv_no_tlp](mapplets/r_indv_no_tlp.md) | No_telp_1, Tipe_Nasabah, Jenis_Identitas | Output, Output_Lama | 2 |
| [r_indv_no_tlp_hp](mapplets/r_indv_no_tlp_hp.md) | no_tlp_hp, Tipe_Nasabah, Jenis_Identitas | Output, Output_Lama | 2 |
| [r_indv_no_tlp_tempat_kerja_bo](mapplets/r_indv_no_tlp_tempat_kerja_bo.md) | No_Tlp_Tempat_Kerja_BO, Jenis_Pekerjaan, Tipe_Nasabah | Output | 2 |
| [r_indv_nomor_identitas](mapplets/r_indv_nomor_identitas.md) | Nomor_Identitas, Jenis_identitas, Tipe_Nasabah | Output, output_lama | 2 |
| [r_indv_nomor_identitas_pasangan](mapplets/r_indv_nomor_identitas_pasangan.md) | CIF, Status_Perkawinan, Nomor_Identitas_Pasangan, Nomor_Identitas, Tipe_Nasabah, Jenis_identitas | Output | 2 |
| [r_indv_npwp](mapplets/r_indv_npwp.md) | NPWP, Tipe_Nasabah, CIF, Jenis_identitas | output, output_lama | 2 |
| [r_indv_pekerjaan_bo](mapplets/r_indv_pekerjaan_bo.md) | Pekerjaan_BO, Tipe_Nasabah, Jenis_Pekerjaan | Output | 2 |
| [r_indv_pendidikan](mapplets/r_indv_pendidikan.md) | Pendidikan, Nama_Identitas, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_indv_provinsi](mapplets/r_indv_provinsi.md) | Kabupaten, Provinsi, Negara, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_indv_status_perkawinan](mapplets/r_indv_status_perkawinan.md) | Status_Perkawinan, Tipe_Nasabah, Jenis_Identitas, Tgl_Lahir | Output, Output_lama | 2 |
| [r_indv_status_pernikahan_bo](mapplets/r_indv_status_pernikahan_bo.md) | Status_Pernikahan_BO, Jenis_Pekerjaan, Tipe_Nasabah | Output | 2 |
| [r_indv_sumber_dana](mapplets/r_indv_sumber_dana.md) | Sumber_Dana, Tipe_Nasabah, Jenis_Identitas | Output, Output_Lama | 2 |
| [r_indv_sumber_dana_bo](mapplets/r_indv_sumber_dana_bo.md) | Sumber_Dana_BO, Tipe_Nasabah, Jenis_Pekerjaan | Output | 2 |
| [r_indv_tanggal_lahir_bo](mapplets/r_indv_tanggal_lahir_bo.md) | Pekerjaan_BO, Tipe_Nasabah, Tgl_Lahir | Output | 2 |
| [r_indv_tanggal_lahir_pasangan](mapplets/r_indv_tanggal_lahir_pasangan.md) | Tanggal_Lahir_Pasangan, CIF, Status_Perkawinan, Tipe_Nasabah, Jenis_Identitas | Output | 2 |
| [r_indv_tempat_lahir](mapplets/r_indv_tempat_lahir.md) | tempat_lahir, nama_lengkap, Tipe_Nasabah | output, output_lama | 2 |
| [r_indv_tempat_lahir_bo](mapplets/r_indv_tempat_lahir_bo.md) | Jenis_Pekerjaan, Tipe_nasabah, Tempat_Lahir_bo, Nama_Ibu_Kandung, Nama_Lengkap, Nama_Identitas | Output | 2 |
| [r_indv_tgl_expired_id_yyyymmdd](mapplets/r_indv_tgl_expired_id_yyyymmdd.md) | TGL_EXPIRED_ID_YYYYMMDD, Jenis_Pekerjaan, Jenis_Identitas_BO, Tipe_Nasabah | Output | 2 |
| [r_indv_tgl_lahir](mapplets/r_indv_tgl_lahir.md) | tgl_lahir, jenis_identitas, nomor_identitas, Tipe_Nasabah, jenis_kelamin | output, output_lama | 2 |
| [r_indv_warga_negara](mapplets/r_indv_warga_negara.md) | Warga_Negara, Jenis_Identitas, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_nindv_alamat_perusahaan](mapplets/r_nindv_alamat_perusahaan.md) | ALAMAT_PERUSAHAAN, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_nindv_alamat_sesuai_domisili_bo](mapplets/r_nindv_alamat_sesuai_domisili_bo.md) | alamat_sesuai_domisili_bo, Tipe_Nasabah | Output | 2 |
| [r_nindv_alamat_tempat_kerja_bo](mapplets/r_nindv_alamat_tempat_kerja_bo.md) | Input_Offaddr, Tipe_Nasabah | Output_Offaddr | 2 |
| [r_nindv_alamatpengurus_alamatpenanggungjawab1](mapplets/r_nindv_alamatpengurus_alamatpenanggungjawab1.md) | Alamat_Pengurus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_bentuk_badan_usaha](mapplets/r_nindv_bentuk_badan_usaha.md) | Bentuk_Badan_Usaha, Nama_Perusahaan_1, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_bidangusaha_jenisaktivitas_jeniskegiatan](mapplets/r_nindv_bidangusaha_jenisaktivitas_jeniskegiatan.md) | bidang_usaha_bd, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_desa_kelurahan](mapplets/r_nindv_desa_kelurahan.md) | Desa_kelurahan, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_gol_nasabah_lbus](mapplets/r_nindv_gol_nasabah_lbus.md) | gol_nasabah_lbus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah](mapplets/r_nindv_hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah.md) | Hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah, Tipe_Nasabah | Output | 1 |
| [r_nindv_jabatanpengurus_jabatanpenanggungjawab](mapplets/r_nindv_jabatanpengurus_jabatanpenanggungjawab.md) | Jabatanpengurus_jabatanpenanggungjawab, Tipe_Nasabah | Output | 2 |
| [r_nindv_jenis_identitas_bo](mapplets/r_nindv_jenis_identitas_bo.md) | Jenis_Identitas_bo, Tipe_Nasabah | Output | 2 |
| [r_nindv_jenis_identitas_pengurus_penanggungjawab](mapplets/r_nindv_jenis_identitas_pengurus_penanggungjawab.md) | Jenis_Identitas_pengurus, Kewarganegaraan_Pengurus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_jenis_kelamin_bo](mapplets/r_nindv_jenis_kelamin_bo.md) | Jenis_kelamin_BO, Tipe_Nasabah | Output | 1 |
| [r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab](mapplets/r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab.md) | nomor_identitas_pengurus, jenis_identitas_pengurus, jenis_kelamin_pengurus, tgl_lahir_pengurus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_jenispekerjaan_pengurus](mapplets/r_nindv_jenispekerjaan_pengurus.md) | Jenis_Pekerjaan, Tipe_Nasabah | Output | 2 |
| [r_nindv_jumlah_sumber_dana](mapplets/r_nindv_jumlah_sumber_dana.md) | Tipe_Nasabah, Jumlah_Sumber_Dana | Output, Output_Lama | 2 |
| [r_nindv_kecamatan](mapplets/r_nindv_kecamatan.md) | Kecamatan, Nama_Lengkap, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_kecamatan_pengurus](mapplets/r_nindv_kecamatan_pengurus.md) | Kecamatan_Pengurus, Tipe_Nasabah | Output | 2 |
| [r_nindv_kelurahan_pengurus](mapplets/r_nindv_kelurahan_pengurus.md) | Kelurahan_Pengurus, Tipe_Nasabah | Output | 2 |
| [r_nindv_kewarganegaraan](mapplets/r_nindv_kewarganegaraan.md) | Kewarganegaraan, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_nindv_kewarganegaraan_bo](mapplets/r_nindv_kewarganegaraan_bo.md) | Kewarganegaraan_BO, Jenis_Identitas_bo, Tipe_Nasabah, pekerjaan_bo | Output | 2 |
| [r_nindv_kewarganegaraan_pengurus_penanggungjawab](mapplets/r_nindv_kewarganegaraan_pengurus_penanggungjawab.md) | kewarganegaraan_pengurus, jenis_identitas_pengurus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_kode_pos](mapplets/r_nindv_kode_pos.md) | kode_pos, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_kode_pos_pengurus](mapplets/r_nindv_kode_pos_pengurus.md) | kode_pos_pengurus, Tipe_Nasabah | Output | 2 |
| [r_nindv_kota_kabupaten](mapplets/r_nindv_kota_kabupaten.md) | Provinsi, Kabupaten, Negara, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_nindv_kota_pengurus_penanggungjawab](mapplets/r_nindv_kota_pengurus_penanggungjawab.md) | Kota_pengurus_penanggungjwab, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo](mapplets/r_nindv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo.md) | NAMA_IDENTITAS, Tipe_Nasabah, TEMPAT_LAHIR_BO | Output | 2 |
| [r_nindv_nama_lengkap](mapplets/r_nindv_nama_lengkap.md) | Nama_Lengkap, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_nindv_namapengurus_namapenanggungjawab](mapplets/r_nindv_namapengurus_namapenanggungjawab.md) | Nama_pengurus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_negara](mapplets/r_nindv_negara.md) | Negara, Provinsi, Kabupaten, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_nindv_negara_pengurus_penanggungjawab](mapplets/r_nindv_negara_pengurus_penanggungjawab.md) | Negara_pengurus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_no_akta](mapplets/r_nindv_no_akta.md) | no_akta, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_no_hp_pengurus](mapplets/r_nindv_no_hp_pengurus.md) | No_hp_pengurus, TIpe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_no_identitas_bo](mapplets/r_nindv_no_identitas_bo.md) | No_identitas_bo, Tipe_Nasabah, Jenis_Identitas_BO | Output | 2 |
| [r_nindv_no_telp_seluler_bo](mapplets/r_nindv_no_telp_seluler_bo.md) | NO_TELP_SELULER_BO, Tipe_Nasabah | Output | 2 |
| [r_nindv_no_tlp_kantor](mapplets/r_nindv_no_tlp_kantor.md) | Input, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_no_tlp_tempat_kerja_bo](mapplets/r_nindv_no_tlp_tempat_kerja_bo.md) | NO_TLP_TEMPAT_KERJA_BO, Tipe_Nasabah | Output | 2 |
| [r_nindv_nomor_identitas_pengurus_penanggungjawab](mapplets/r_nindv_nomor_identitas_pengurus_penanggungjawab.md) | nomor_identitas_pengurus, jenis_identitas_pengurus, jenis_kelamin_pengurus, tgl_lahir_pengurus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_nosiup_nolegalitas](mapplets/r_nindv_nosiup_nolegalitas.md) | Input_SIUP, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_nindv_npwp](mapplets/r_nindv_npwp.md) | NOMOR_IDENTITAS_BADAN_USAHA, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_nindv_npwp_pengurus](mapplets/r_nindv_npwp_pengurus.md) | Input_npwp_pengurus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_pekerjaan_bo](mapplets/r_nindv_pekerjaan_bo.md) | Pekerjaan_BO, Tipe_Nasabah | Output | 2 |
| [r_nindv_propinsi](mapplets/r_nindv_propinsi.md) | Provinsi, Kabupaten, Negara, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_nindv_provinsi_pengurus](mapplets/r_nindv_provinsi_pengurus.md) | input_provinsi_pengurus, Tipe_Nasabah | Output | 2 |
| [r_nindv_status_pernikahan_bo](mapplets/r_nindv_status_pernikahan_bo.md) | Status_Pernikahan_BO, Tipe_Nasabah | Output | 2 |
| [r_nindv_sumber_dana](mapplets/r_nindv_sumber_dana.md) | sumber_dana, Tipe_Nasabah | Output, Output_lama | 2 |
| [r_nindv_sumber_dana_bo](mapplets/r_nindv_sumber_dana_bo.md) | Sumber_dana_BO, Tipe_Nasabah | Output | 2 |
| [r_nindv_tanggal_lahir_bo](mapplets/r_nindv_tanggal_lahir_bo.md) | Tanggal_lahir_BO, Tipe_Nasabah | Output | 2 |
| [r_nindv_tanggal_lahir_pengurus_penanggungjawab](mapplets/r_nindv_tanggal_lahir_pengurus_penanggungjawab.md) | Tgl_Lahir_Pengurus, nomor_identitas_pengurus, jenis_identitas_pengurus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_tempat_lahir_bo](mapplets/r_nindv_tempat_lahir_bo.md) | Input, Tipe_Nasabah | Output | 2 |
| [r_nindv_tempat_lahir_pengurus_penanggungjawab](mapplets/r_nindv_tempat_lahir_pengurus_penanggungjawab.md) | Tempat_lahir_pengurus, Tipe_Nasabah | Output, Output_Lama | 2 |
| [r_nindv_tempat_pendirian](mapplets/r_nindv_tempat_pendirian.md) | Tempat_Pendirian, Tipe_Nasabah | Output | 2 |
| [r_nindv_tgl_akta](mapplets/r_nindv_tgl_akta.md) | input, tgl_buka_cif, Tipe_Nasabah | Output, Outpu_Lama | 2 |
| [r_nindv_tgl_expired_id_yyyymmdd_bo](mapplets/r_nindv_tgl_expired_id_yyyymmdd_bo.md) | TGL_EXPIRED_ID_YYYYMMDD, Jenis_Identitas, Tipe_Nasabah | Output | 2 |
| [r_nindv_tglterbitsiup_legalitas](mapplets/r_nindv_tglterbitsiup_legalitas.md) | Input_Tglterbitsiup, Tipe_Nasabah | Output, Output_lama | 2 |

## Rule bindings inside the profiles

Each profile binds the rule mapplets below to a column of its profiled table (`ProfileDefinition/DerivedFieldSet`). Read from the export; the full per-profile list is in the workbook sheet `Profile_Rules`.

| Profile | Rule bindings | Rule outputs | Binding name differs from mapplet | Profile functions (type/policy/enabled: count) | Sampling |
|---|---|---|---|---|---|
| PRF_APPEL_IKURMA | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_BSI_SMART | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_BYOND | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_CORE_BANKING | 102 | 160 | - | CFN_AGGREGATE/-/true: 265; CFN_DATA_DOMAIN_INFERENCE/-/false: 105; CFN_DISTINCT/ALL_ROWS/true: 265; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 265 | No Sampling |
| PRF_EXA | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_HC_ASSCEND | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_HC_FCOS | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_JFAST | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_NOS_CILEM | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_NOS_GADAI | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_NOS_MEDINA | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_NOS_MIGOL | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_NOS_MIGOL_TOPUP | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_NOS_PRAPEN | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_NOS_SLA_REALTIME | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |
| PRF_VIEW_CUSTOMER360 | 102 | 160 | - | CFN_AGGREGATE/-/true: 284; CFN_DATA_DOMAIN_INFERENCE/-/false: 125; CFN_DISTINCT/ALL_ROWS/true: 284; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 284 | No Sampling |
| PRF_VIEW_CUSTOMER361 | 102 | 160 | - | CFN_AGGREGATE/-/true: 284; CFN_DATA_DOMAIN_INFERENCE/-/false: 125; CFN_DISTINCT/ALL_ROWS/true: 284; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 284 | No Sampling |
| PRF_WISE | 102 | 160 | r_indv_desa_kelurahan -> r_indv_kelurahan | CFN_AGGREGATE/-/true: 262; CFN_DATA_DOMAIN_INFERENCE/-/false: 102; CFN_DISTINCT/ALL_ROWS/true: 262; CFN_DOMAIN_INFERENCE/VALID_ROWS/true: 262 | No Sampling |

`Output` is the rule result used by the profile. Several rule mapplets also expose `Output_lama` / `Output_Lama` ("lama" = old in Indonesian) - it looks like a previous version of the rule that was left in place; confirm with the rule owner.

---
_MDM_BSI-DOC-06 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
