# Mapping `m_prf_view_customer_360_bak`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_prf_view_customer_360_bak |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | Profilings |
| Layer | P Profiling (HIST_* -> PRF_*) |
| Run by workflow(s) | **none** |
| Transformations | 103 |
| Target columns mapped | 156 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

_Diagram omitted (more than 45 objects, or no explicit links). Object list below._

## Transformations

| Name | Type | Detail |
|---|---|---|
| r_indv_alamat | Mapplet | mapplet `r_indv_alamat` |
| r_indv_alamat_perusahaan | Mapplet | mapplet `r_indv_alamat_perusahaan` |
| r_indv_alamat_sesuai_domisili_bo | Mapplet | mapplet `r_indv_alamat_sesuai_domisili_bo` |
| r_indv_alamat_tempat_kerja_bo | Mapplet | mapplet `r_indv_alamat_tempat_kerja_bo` |
| Expression | Expression | 154 output expressions |
| r_indv_desa_kelurahan | Mapplet | mapplet `r_indv_kelurahan` |
| r_indv_gol_nasabah_lbus | Mapplet | mapplet `r_indv_gol_nasabah_lbus` |
| r_indv_hubungan_nasabah_siswa_nasabah_exa | Mapplet | mapplet `r_indv_hubungan_nasabah_siswa_nasabah_exa` |
| r_indv_jenis_identitas | Mapplet | mapplet `r_indv_jenis_identitas` |
| r_indv_jenis_identitas_bo | Mapplet | mapplet `r_indv_jenis_identitas_bo` |
| r_indv_jenis_kelamin | Mapplet | mapplet `r_indv_jenis_kelamin` |
| r_indv_jenis_kelamin_bo | Mapplet | mapplet `r_indv_jenis_kelamin_bo` |
| r_indv_jenis_pekerjaan | Mapplet | mapplet `r_indv_jenis_pekerjaan` |
| r_indv_jumlah_tanggungan | Mapplet | mapplet `r_indv_jumlah_tanggungan` |
| r_indv_kabupaten | Mapplet | mapplet `r_indv_kabupaten` |
| r_indv_kecamatan | Mapplet | mapplet `r_indv_kecamatan` |
| r_indv_kewarganegaraan_bo | Mapplet | mapplet `r_indv_kewarganegaraan_bo` |
| r_indv_kodepos | Mapplet | mapplet `r_indv_kodepos` |
| r_indv_nama_ibu_kandung | Mapplet | mapplet `r_indv_nama_ibu_kandung` |
| r_indv_nama_lengkap | Mapplet | mapplet `r_indv_nama_lengkap` |
| r_indv_nama_pasangan | Mapplet | mapplet `r_indv_nama_pasangan` |
| r_indv_nama_perusahaan_atau_nama_sekolah | Mapplet | mapplet `r_indv_nama_perusahaan_atau_nama_sekolah` |
| r_indv_jumlah_sumber_dana | Mapplet | mapplet `r_indv_jumlah_sumber_dana` |
| r_indv_nama_sesuai_identitas | Mapplet | mapplet `r_indv_nama_sesuai_identitas` |
| r_indv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo | Mapplet | mapplet `r_indv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo` |
| r_indv_negara | Mapplet | mapplet `r_indv_negara` |
| r_indv_no_identitas_bo | Mapplet | mapplet `r_indv_no_identitas_bo` |
| r_indv_no_telp_seluler_bo | Mapplet | mapplet `r_indv_no_telp_seluler_bo` |
| r_indv_no_tlp | Mapplet | mapplet `r_indv_no_tlp` |
| r_indv_no_tlp_hp | Mapplet | mapplet `r_indv_no_tlp_hp` |
| r_indv_no_tlp_tempat_kerja_bo | Mapplet | mapplet `r_indv_no_tlp_tempat_kerja_bo` |
| r_indv_nomor_identitas | Mapplet | mapplet `r_indv_nomor_identitas` |
| r_indv_npwp | Mapplet | mapplet `r_indv_npwp` |
| r_indv_pekerjaan_bo | Mapplet | mapplet `r_indv_pekerjaan_bo` |
| r_indv_pendidikan | Mapplet | mapplet `r_indv_pendidikan` |
| r_indv_provinsi | Mapplet | mapplet `r_indv_provinsi` |
| r_indv_status_perkawinan | Mapplet | mapplet `r_indv_status_perkawinan` |
| r_indv_status_pernikahan_bo | Mapplet | mapplet `r_indv_status_pernikahan_bo` |
| r_indv_sumber_dana | Mapplet | mapplet `r_indv_sumber_dana` |
| r_indv_sumber_dana_bo | Mapplet | mapplet `r_indv_sumber_dana_bo` |
| r_indv_tanggal_lahir_bo | Mapplet | mapplet `r_indv_tanggal_lahir_bo` |
| r_indv_tanggal_lahir_pasangan | Mapplet | mapplet `r_indv_tanggal_lahir_pasangan` |
| r_indv_tempat_lahir | Mapplet | mapplet `r_indv_tempat_lahir` |
| r_indv_tempat_lahir_bo | Mapplet | mapplet `r_indv_tempat_lahir_bo` |
| r_indv_tgl_expired_id_yyyymmdd | Mapplet | mapplet `r_indv_tgl_expired_id_yyyymmdd` |
| r_indv_tgl_lahir | Mapplet | mapplet `r_indv_tgl_lahir` |
| r_indv_warga_negara | Mapplet | mapplet `r_indv_warga_negara` |
| r_nindv_alamat_perusahaan | Mapplet | mapplet `r_nindv_alamat_perusahaan` |
| r_nindv_alamat_sesuai_domisili_bo | Mapplet | mapplet `r_nindv_alamat_sesuai_domisili_bo` |
| r_nindv_alamat_tempat_kerja_bo | Mapplet | mapplet `r_nindv_alamat_tempat_kerja_bo` |
| r_nindv_alamatpengurus_alamatpenanggungjawab1 | Mapplet | mapplet `r_nindv_alamatpengurus_alamatpenanggungjawab1` |
| r_nindv_bentuk_badan_usaha | Mapplet | mapplet `r_nindv_bentuk_badan_usaha` |
| r_nindv_bidangusaha_jenisaktivitas_jeniskegiatan | Mapplet | mapplet `r_nindv_bidangusaha_jenisaktivitas_jeniskegiatan` |
| r_indv_nomor_identitas_pasangan | Mapplet | mapplet `r_indv_nomor_identitas_pasangan` |
| r_nindv_desa_kelurahan | Mapplet | mapplet `r_nindv_desa_kelurahan` |
| r_nindv_gol_nasabah_lbus | Mapplet | mapplet `r_nindv_gol_nasabah_lbus` |
| r_nindv_jabatanpengurus_jabatanpenanggungjawab | Mapplet | mapplet `r_nindv_jabatanpengurus_jabatanpenanggungjawab` |
| r_nindv_jenis_identitas_bo | Mapplet | mapplet `r_nindv_jenis_identitas_bo` |
| r_nindv_jenis_identitas_pengurus_penanggungjawab | Mapplet | mapplet `r_nindv_jenis_identitas_pengurus_penanggungjawab` |
| r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab | Mapplet | mapplet `r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab` |
| r_nindv_jenispekerjaan_pengurus | Mapplet | mapplet `r_nindv_jenispekerjaan_pengurus` |
| r_nindv_jumlah_sumber_dana | Mapplet | mapplet `r_nindv_jumlah_sumber_dana` |
| r_nindv_kecamatan | Mapplet | mapplet `r_nindv_kecamatan` |
| r_nindv_kecamatan_pengurus | Mapplet | mapplet `r_nindv_kecamatan_pengurus` |
| r_nindv_kelurahan_pengurus | Mapplet | mapplet `r_nindv_kelurahan_pengurus` |
| r_nindv_kewarganegaraan | Mapplet | mapplet `r_nindv_kewarganegaraan` |
| r_nindv_kewarganegaraan_bo | Mapplet | mapplet `r_nindv_kewarganegaraan_bo` |
| r_nindv_kewarganegaraan_pengurus_penanggungjawab | Mapplet | mapplet `r_nindv_kewarganegaraan_pengurus_penanggungjawab` |
| r_nindv_kode_pos | Mapplet | mapplet `r_nindv_kode_pos` |
| r_nindv_kode_pos_pengurus | Mapplet | mapplet `r_nindv_kode_pos_pengurus` |
| r_nindv_kota_kabupaten | Mapplet | mapplet `r_nindv_kota_kabupaten` |
| r_nindv_kota_pengurus_penanggungjawab | Mapplet | mapplet `r_nindv_kota_pengurus_penanggungjawab` |
| r_nindv_nama_lengkap | Mapplet | mapplet `r_nindv_nama_lengkap` |
| r_nindv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo | Mapplet | mapplet `r_nindv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo` |
| r_nindv_namapengurus_namapenanggungjawab | Mapplet | mapplet `r_nindv_namapengurus_namapenanggungjawab` |
| r_nindv_negara | Mapplet | mapplet `r_nindv_negara` |
| r_nindv_negara_pengurus_penanggungjawab | Mapplet | mapplet `r_nindv_negara_pengurus_penanggungjawab` |
| r_nindv_no_akta | Mapplet | mapplet `r_nindv_no_akta` |
| r_nindv_no_hp_pengurus | Mapplet | mapplet `r_nindv_no_hp_pengurus` |
| r_nindv_no_identitas_bo | Mapplet | mapplet `r_nindv_no_identitas_bo` |
| r_nindv_no_telp_seluler_bo | Mapplet | mapplet `r_nindv_no_telp_seluler_bo` |
| r_nindv_no_tlp_kantor | Mapplet | mapplet `r_nindv_no_tlp_kantor` |
| r_nindv_no_tlp_tempat_kerja_bo | Mapplet | mapplet `r_nindv_no_tlp_tempat_kerja_bo` |
| r_nindv_nomor_identitas_pengurus_penanggungjawab | Mapplet | mapplet `r_nindv_nomor_identitas_pengurus_penanggungjawab` |
| r_nindv_nosiup_nolegalitas | Mapplet | mapplet `r_nindv_nosiup_nolegalitas` |
| r_nindv_npwp | Mapplet | mapplet `r_nindv_npwp` |
| r_nindv_npwp_pengurus | Mapplet | mapplet `r_nindv_npwp_pengurus` |
| r_nindv_pekerjaan_bo | Mapplet | mapplet `r_nindv_pekerjaan_bo` |
| r_nindv_propinsi | Mapplet | mapplet `r_nindv_propinsi` |
| r_nindv_provinsi_pengurus | Mapplet | mapplet `r_nindv_provinsi_pengurus` |
| r_nindv_status_pernikahan_bo | Mapplet | mapplet `r_nindv_status_pernikahan_bo` |
| r_nindv_sumber_dana | Mapplet | mapplet `r_nindv_sumber_dana` |
| r_nindv_sumber_dana_bo | Mapplet | mapplet `r_nindv_sumber_dana_bo` |
| r_nindv_tanggal_lahir_bo | Mapplet | mapplet `r_nindv_tanggal_lahir_bo` |
| r_nindv_tanggal_lahir_pengurus_penanggungjawab | Mapplet | mapplet `r_nindv_tanggal_lahir_pengurus_penanggungjawab` |
| r_nindv_tempat_lahir_bo | Mapplet | mapplet `r_nindv_tempat_lahir_bo` |
| r_nindv_tempat_lahir_pengurus_penanggungjawab | Mapplet | mapplet `r_nindv_tempat_lahir_pengurus_penanggungjawab` |
| r_nindv_tempat_pendirian | Mapplet | mapplet `r_nindv_tempat_pendirian` |
| r_nindv_tgl_akta | Mapplet | mapplet `r_nindv_tgl_akta` |
| r_nindv_tgl_expired_id_yyyymmdd_bo | Mapplet | mapplet `r_nindv_tgl_expired_id_yyyymmdd_bo` |
| r_nindv_tglterbitsiup_legalitas | Mapplet | mapplet `r_nindv_tglterbitsiup_legalitas` |
| Read_VIEW_CUSTOMER360 | Source | `VIEW_CUSTOMER360` @ CMX_ORS, 125 ports |
| Write_PRF_CUSTOMER360 | Target | `PRF_CUSTOMER360` @ Stg_Connection; load=Normal; truncate |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | R_ALMT_SESUAI_DMSLI_BARU | string(10) | `R_ALMT_SESUAI_DMSLI_BARU` |
| Expression | R_ALMT_PERUSH_BARU | string(10) | `R_ALMT_PERUSH_BARU` |
| Expression | R_ALMT_TEMPAT_KRJ_BARU | string(10) | `R_ALMT_TEMPAT_KRJ_BARU` |
| Expression | R_INDV_ALMT_BARU | string(10) | `R_INDV_ALMT_BARU` |
| Expression | R_INDV_ALMT_LAMA | string(10) | `R_INDV_ALMT_LAMA` |
| Expression | R_DESA_KEL_LAMA | string(10) | `R_DESA_KEL_LAMA` |
| Expression | R_DESA_KEL_BARU | string(10) | `R_DESA_KEL_BARU` |
| Expression | R_INDV_GOL_NSBH_LBUS_BARU | string(19) | `R_INDV_GOL_NSBH_LBUS_BARU` |
| Expression | R_INDV_GOL_NSBH_LBUS_LAMA | string(10) | `R_INDV_GOL_NSBH_LBUS_LAMA` |
| Expression | R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU | string(10) | `R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU` |
| Expression | R_INDV_JNS_ID_BARU | string(10) | `R_INDV_JNS_ID_BARU` |
| Expression | R_INDV_JNS_ID_LAMA | string(10) | `R_INDV_JNS_ID_LAMA` |
| Expression | R_INDV_JNS_IDENTITAS_BO_BARU | string(10) | `R_INDV_JNS_IDENTITAS_BO_BARU` |
| Expression | R_INDV_JNS_KLMN_BARU | string(10) | `R_INDV_JNS_KLMN_BARU` |
| Expression | R_INDV_JNS_KLMN_LAMA | string(10) | `R_INDV_JNS_KLMN_LAMA` |
| Expression | R_INDV_JNS_KEL_BO | string(10) | `R_INDV_JNS_KEL_BO` |
| Expression | R_INDV_JNS_PKRJN_BARU | string(10) | `R_INDV_JNS_PKRJN_BARU` |
| Expression | R_INDV_JNS_PKRJN_LAMA | string(10) | `R_INDV_JNS_PKRJN_LAMA` |
| Expression | R_INDV_JML_SB_DANA_BARU | string(50) | `R_INDV_JML_SB_DANA_BARU` |
| Expression | R_INDV_JML_SB_DANA_LAMA | string(50) | `R_INDV_JML_SB_DANA_LAMA` |
| Expression | R_INDV_JML_TGGNG | string(10) | `R_INDV_JML_TGGNG` |
| Expression | R_INDV_KAB_BARU | string(10) | `R_INDV_KAB_BARU` |
| Expression | R_INDV_KAB_LAMA | string(10) | `R_INDV_KAB_LAMA` |
| Expression | R_INDV_KEC_BARU | string(10) | `R_INDV_KEC_BARU` |
| Expression | R_INDV_KEC_LAMA | string(10) | `R_INDV_KEC_LAMA` |
| Expression | R_INDV_KEWARGANEGARAAN_BO_BARU | string(10) | `R_INDV_KEWARGANEGARAAN_BO_BARU` |
| Expression | R_INDV_KODEPOS_BARU | string(10) | `R_INDV_KODEPOS_BARU` |
| Expression | R_INDV_KODEPOS_LAMA | string(10) | `R_INDV_KODEPOS_LAMA` |
| Expression | R_INDV_NM_IBU_KNDNG_BARU | string(10) | `R_INDV_NM_IBU_KNDNG_BARU` |
| Expression | R_INDV_NM_IBU_KNDNG_LAMA | string(10) | `R_INDV_NM_IBU_KNDNG_LAMA` |
| Expression | R_INDV_NM_LNGKP_BARU | string(10) | `R_INDV_NM_LNGKP_BARU` |
| Expression | R_INDV_NM_LNGKP_LAMA | string(10) | `R_INDV_NM_LNGKP_LAMA` |
| Expression | R_INDV_NM_PSNGN_BARU | string(10) | `R_INDV_NM_PSNGN_BARU` |
| Expression | R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU | string(10) | `R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU` |
| Expression | R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA | string(10) | `R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA` |
| Expression | R_INDV_NM_SS_IDENTITAS | string(10) | `R_INDV_NM_SS_IDENTITAS` |
| Expression | R_INDV_NM1_NM_ORTU1 | string(10) | `R_INDV_NM1_NM_ORTU1` |
| Expression | R_INDV_NEGARA_BARU | string(10) | `R_INDV_NEGARA_BARU` |
| Expression | R_INDV_NEGARA_LAMA | string(10) | `R_INDV_NEGARA_LAMA` |
| Expression | R_INDV_NO_IDENTITAS_BO | string(10) | `R_INDV_NO_IDENTITAS_BO` |
| Expression | R_INDV_NO_TLP_SLR_BO | string(10) | `R_INDV_NO_TLP_SLR_BO` |
| Expression | R_INDV_NO_TLP_BARU | string(10) | `R_INDV_NO_TLP_BARU` |
| Expression | R_INDV_NO_TLP_LAMA | string(10) | `R_INDV_NO_TLP_LAMA` |
| Expression | R_INDV_NO_TLP_HP_BARU | string(10) | `R_INDV_NO_TLP_HP_BARU` |
| Expression | R_INDV_NO_TLP_HP_LAMA | string(10) | `R_INDV_NO_TLP_HP_LAMA` |
| Expression | R_INDV_NO_TLP_TMP_KRJ_BO | string(10) | `R_INDV_NO_TLP_TMP_KRJ_BO` |
| Expression | R_INDV_NMR_IDENTITAS | string(10) | `R_INDV_NMR_IDENTITAS` |
| Expression | R_INDV_NMR_IDENTITAS_PSNGN | string(10) | `R_INDV_NMR_IDENTITAS_PSNGN` |
| Expression | R_INDV_NPWP_BARU | string(10) | `R_INDV_NPWP_BARU` |
| Expression | R_INDV_NPWP_LAMA | string(10) | `R_INDV_NPWP_LAMA` |
| Expression | R_INDV_PEKERJAAN_BO | string(10) | `R_INDV_PEKERJAAN_BO` |
| Expression | R_INDV_PENDIDIKAN_BARU | string(10) | `R_INDV_PENDIDIKAN_BARU` |
| Expression | R_INDV_PENDIDIKAN_LAMA | string(10) | `R_INDV_PENDIDIKAN_LAMA` |
| Expression | R_INDV_PROVINSI_BARU | string(10) | `R_INDV_PROVINSI_BARU` |
| Expression | R_INDV_PROVINSI_LAMA | string(10) | `R_INDV_PROVINSI_LAMA` |
| Expression | R_INDV_STATUS_PRKWN_BARU | string(10) | `R_INDV_STATUS_PRKWN_BARU` |
| Expression | R_INDV_STATUS_PRKWN_LAMA | string(10) | `R_INDV_STATUS_PRKWN_LAMA` |
| Expression | R_INDV_STATUS_PERNIKAHAN_BO_BARU | string(10) | `R_INDV_STATUS_PERNIKAHAN_BO_BARU` |
| Expression | R_INDV_SUMBER_DANA_BARU | string(10) | `R_INDV_SUMBER_DANA_BARU` |
| Expression | R_INDV_SUMBER_DANA_BO_BARU | string(10) | `R_INDV_SUMBER_DANA_BO_BARU` |
| Expression | R_INDV_TGL_LAHIR_BO_BARU | string(10) | `R_INDV_TGL_LAHIR_BO_BARU` |
| Expression | R_INDV_TGL_LHR_PSGN_BARU | string(10) | `R_INDV_TGL_LHR_PSGN_BARU` |
| Expression | R_INDV_TMPT_LHR_BARU | string(10) | `R_INDV_TMPT_LHR_BARU` |
| Expression | R_INDV_TMPT_LHR_BO_BARU | string(10) | `R_INDV_TMPT_LHR_BO_BARU` |
| Expression | R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU | string(10) | `R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU` |
| Expression | R_INDV_TGL_LHR_BARU | string(10) | `R_INDV_TGL_LHR_BARU` |
| Expression | R_INDV_TGL_LHR_LAMA | string(10) | `R_INDV_TGL_LHR_LAMA` |
| Expression | R_INDV_WRG_NGR_BARU | string(10) | `R_INDV_WRG_NGR_BARU` |
| Expression | R_INDV_NMR_IDNTTS_PSGN_BARU | string(10) | `R_INDV_NMR_IDNTTS_PSGN_BARU` |
| Expression | R_INDV_WRG_NGR_LAMA | string(10) | `R_INDV_WRG_NGR_LAMA` |
| Expression | R_NINDV_ALMT_PRSHAAN_BARU | string(100) | `R_NINDV_ALMT_PRSHAAN_BARU` |
| Expression | R_NINDV_ALMT_PRSHAAN_LAMA | string(100) | `R_NINDV_ALMT_PRSHAAN_LAMA` |
| Expression | R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU | string(100) | `R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU` |
| Expression | R_NINDV_ALMT_TMPT_KRJA_BO_BARU | string(100) | `R_NINDV_ALMT_TMPT_KRJA_BO_BARU` |
| Expression | R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU | string(10) | `R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU` |
| Expression | R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA | string(10) | `R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA` |
| Expression | R_NINDV_BNTK_BDN_USH_BARU | string(20) | `R_NINDV_BNTK_BDN_USH_BARU` |
| Expression | R_NINDV_BNTK_BDN_USH_LAMA | string(10) | `R_NINDV_BNTK_BDN_USH_LAMA` |
| Expression | R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU | string(10) | `R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU` |
| Expression | R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA | string(10) | `R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA` |
| Expression | R_NINDV_DS_KLRHN_BARU | string(20) | `R_NINDV_DS_KLRHN_BARU` |
| Expression | R_NINDV_DS_KLRHN_LAMA | string(10) | `R_NINDV_DS_KLRHN_LAMA` |
| Expression | R_NINDV_GOL_NSBH_LBUS_BARU | string(10) | `R_NINDV_GOL_NSBH_LBUS_BARU` |
| Expression | R_NINDV_GOL_NSBH_LBUS_LAMA | string(10) | `R_NINDV_GOL_NSBH_LBUS_LAMA` |
| Expression | R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU | string(10) | `R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU` |
| Expression | R_NINDV_JNS_IDNTTS_BO_BARU | string(10) | `R_NINDV_JNS_IDNTTS_BO_BARU` |
| Expression | R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU | string(10) | `R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU` |
| Expression | R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA | string(10) | `R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA` |
| Expression | R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU | string(10) | `R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU` |
| Expression | R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA | string(10) | `R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA` |
| Expression | R_NINDV_JNSPKRJAAN_PNGRS_BARU | string(10) | `R_NINDV_JNSPKRJAAN_PNGRS_BARU` |
| Expression | R_NINDV_JMLH_SMBR_DN_BARU | string(10) | `R_NINDV_JMLH_SMBR_DN_BARU` |
| Expression | R_NINDV_JMLH_SMBR_DN_LAMA | string(10) | `R_NINDV_JMLH_SMBR_DN_LAMA` |
| Expression | R_NINDV_KCMTN_BARU | string(20) | `R_NINDV_KCMTN_BARU` |
| Expression | R_NINDV_KCMTN_LAMA | string(10) | `R_NINDV_KCMTN_LAMA` |
| Expression | R_NINDV_KCMTN_PNGRS_BARU | string(10) | `R_NINDV_KCMTN_PNGRS_BARU` |
| Expression | R_NINDV_KLRHN_PNGRS_BARU | string(10) | `R_NINDV_KLRHN_PNGRS_BARU` |
| Expression | R_NINDV_KWRGNGRAAN_BARU | string(10) | `R_NINDV_KWRGNGRAAN_BARU` |
| Expression | R_NINDV_KWRGNGRAAN_LAMA | string(10) | `R_NINDV_KWRGNGRAAN_LAMA` |
| Expression | R_NINDV_KWRGNGRAAN_BO_BARU | string(6) | `R_NINDV_KWRGNGRAAN_BO_BARU` |
| Expression | R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU | string(10) | `R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU` |
| Expression | R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA | string(10) | `R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA` |
| Expression | R_NINDV_KODE_POS_BARU | string(10) | `R_NINDV_KODE_POS_BARU` |
| Expression | R_NINDV_KODE_POS_LAMA | string(10) | `R_NINDV_KODE_POS_LAMA` |
| Expression | R_NINDV_KODE_POS_PNGRS_BARU | string(10) | `R_NINDV_KODE_POS_PNGRS_BARU` |
| Expression | R_NINDV_KT_KBPTN_BARU | string(10) | `R_NINDV_KT_KBPTN_BARU` |
| Expression | R_NINDV_KT_KBPTN_LAMA | string(10) | `R_NINDV_KT_KBPTN_LAMA` |
| Expression | R_NINDV_KT_PNGRS_PNGGNGJWB_BARU | string(10) | `R_NINDV_KT_PNGRS_PNGGNGJWB_BARU` |
| Expression | R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA | string(10) | `R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA` |
| Expression | R_NINDV_NM_LNGKP_BARU | string(50) | `R_NINDV_NM_LNGKP_BARU` |
| Expression | R_NINDV_NM_LNGKP_LAMA | string(50) | `R_NINDV_NM_LNGKP_LAMA` |
| Expression | R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU | string(10) | `R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU` |
| Expression | R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU | string(10) | `R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU` |
| Expression | R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA | string(10) | `R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA` |
| Expression | R_NINDV_NGR_BARU | string(10) | `R_NINDV_NGR_BARU` |
| Expression | R_NINDV_NGR_LAMA | string(10) | `R_NINDV_NGR_LAMA` |
| Expression | R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU | string(20) | `R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU` |
| Expression | R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA | string(20) | `R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA` |
| Expression | R_NINDV_NO_AKTA_BARU | string(10) | `R_NINDV_NO_AKTA_BARU` |
| Expression | R_NINDV_NO_AKTA_LAMA | string(10) | `R_NINDV_NO_AKTA_LAMA` |
| Expression | R_NINDV_NO_HP_PNGRS_BARU | string(20) | `R_NINDV_NO_HP_PNGRS_BARU` |
| Expression | R_NINDV_NO_HP_PNGRS_LAMA | string(20) | `R_NINDV_NO_HP_PNGRS_LAMA` |
| Expression | R_NINDV_NO_IDENTITAS_BO_BARU | string(10) | `R_NINDV_NO_IDENTITAS_BO_BARU` |
| Expression | R_NINDV_NO_TLP_SELULER_BO_BARU | string(14) | `R_NINDV_NO_TLP_SELULER_BO_BARU` |
| Expression | R_NINDV_NO_TLP_KANTOR_BARU | string(20) | `R_NINDV_NO_TLP_KANTOR_BARU` |
| Expression | R_NINDV_NO_TLP_KANTOR_LAMA | string(20) | `R_NINDV_NO_TLP_KANTOR_LAMA` |
| Expression | R_NINDV_NO_TLP_TMP_KERJA_BO_BARU | string(12) | `R_NINDV_NO_TLP_TMP_KERJA_BO_BARU` |
| Expression | R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU | string(10) | `R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU` |
| Expression | R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA | string(10) | `R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA` |
| Expression | R_NINDV_NOSIUP_NOLEGALITAS_BARU | string(10) | `R_NINDV_NOSIUP_NOLEGALITAS_BARU` |
| Expression | R_NINDV_NOSIUP_NOLEGALITAS_LAMA | string(10) | `R_NINDV_NOSIUP_NOLEGALITAS_LAMA` |
| Expression | R_NINDV_NPWP_BARU | string(20) | `R_NINDV_NPWP_BARU` |
| Expression | R_NINDV_NPWP_LAMA | string(10) | `R_NINDV_NPWP_LAMA` |
| Expression | R_NINDV_NPWP_PENGURUS_BARU | string(20) | `R_NINDV_NPWP_PENGURUS_BARU` |
| Expression | R_NINDV_NPWP_PENGURUS_LAMA | string(20) | `R_NINDV_NPWP_PENGURUS_LAMA` |
| Expression | R_NINDV_PEKERJAAN_BO_BARU | string(10) | `R_NINDV_PEKERJAAN_BO_BARU` |
| Expression | R_NINDV_PROPINSI_BARU | string(10) | `R_NINDV_PROPINSI_BARU` |
| Expression | R_NINDV_PROVINSI_PENGURUS_BARU | string(30) | `R_NINDV_PROVINSI_PENGURUS_BARU` |
| Expression | R_NINDV_STATUS_PERNIKAHAN_BO_BARU | string(10) | `R_NINDV_STATUS_PERNIKAHAN_BO_BARU` |
| Expression | R_NINDV_SUMBER_DANA_BARU | string(10) | `R_NINDV_SUMBER_DANA_BARU` |
| Expression | R_NINDV_SUMBER_DANA_BO_BARU | string(10) | `R_NINDV_SUMBER_DANA_BO_BARU` |
| Expression | R_NINDV_TANGGAL_LHR_BO_BARU | string(10) | `R_NINDV_TANGGAL_LHR_BO_BARU` |
| Expression | R_NINDV_TGL_LHR_PENGURUS_BARU | string(10) | `R_NINDV_TGL_LHR_PENGURUS_BARU` |
| Expression | R_NINDV_TGL_LHR_PENGURUS_LAMA | string(10) | `R_NINDV_TGL_LHR_PENGURUS_LAMA` |
| Expression | R_NINDV_TEMPAT_LHR_BO_BARU | string(10) | `R_NINDV_TEMPAT_LHR_BO_BARU` |
| Expression | R_NINDV_TMPT_LHR_PENGURUS_BARU | string(10) | `R_NINDV_TMPT_LHR_PENGURUS_BARU` |
| Expression | R_NINDV_TMPT_LHR_PENGURUS_LAMA | string(10) | `R_NINDV_TMPT_LHR_PENGURUS_LAMA` |
| Expression | R_NINDV_TEMPAT_PENDIRIAN_BARU | string(10) | `R_NINDV_TEMPAT_PENDIRIAN_BARU` |
| Expression | R_NINDV_TGL_AKTA_BARU | string(10) | `R_NINDV_TGL_AKTA_BARU` |
| Expression | R_NINDV_TGL_AKTA_LAMA | string(10) | `R_NINDV_TGL_AKTA_LAMA` |
| Expression | R_NINDV_TGL_EXPIRED_BO_BARU | string(100) | `R_NINDV_TGL_EXPIRED_BO_BARU` |
| Expression | R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU | string(10) | `R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU` |
| Expression | R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA | string(10) | `R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA` |
| Expression | PROCESSED_DATE | date/time(29) | `SYSTIMESTAMP()` |

## Target `PRF_CUSTOMER360`

DB columns: 156, mapped: 156, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | nvarchar2(255) | VIEW_CUSTOMER360.CIF |  |
| KODE_CABANG | string(255) | nvarchar2(255) | VIEW_CUSTOMER360.KODE_CABANG |  |
| R_ALMT_SESUAI_DMSLI_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.ALAMAT_SESUAI_DOMISILI_BO, VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_ALMT_SESUAI_DMSLI_BARU = R_ALMT_SESUAI_DMSLI_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ... |
| R_ALMT_PERUSH_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.ALAMAT_PERUSAHAAN, VIEW_CUSTOMER360.STATUS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_ALMT_PERUSH_BARU = R_ALMT_PERUSH_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'EMPLOYED' AND UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'SELF-EMPLOYED' AND ISNULL(Alamat_Perusahaan) = 0, 'TRUE', 'F... |
| R_ALMT_TEMPAT_KRJ_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.ALAMAT_TEMPAT_KERJA_BO, VIEW_CUSTOMER360.STATUS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_ALMT_TEMPAT_KRJ_BARU = R_ALMT_TEMPAT_KRJ_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( (UPPER(STATUS_PEKERJAAN) = 'PELAJAR/MAHASISWA' OR UPPER(STATUS_PEKERJAAN) = 'IBU RUMAH TANGGA' OR UPPER(STATUS_PEKERJAAN) = 'ORANG TANPA PEKERJAAN' ) ... |
| R_INDV_ALMT_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.ALAMAT, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_ALMT_BARU = R_INDV_ALMT_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(alamat) = 0 AND LENGTH(alamat) >= 3 AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(alamat))), '^ALAMAT.*') AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(alamat))), '^PT.*') , '... |
| R_INDV_ALMT_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.ALAMAT, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_ALMT_LAMA = R_INDV_ALMT_LAMA; Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(alamat) = 0 AND LENGTH(alamat) > 3, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_alamat |
| R_DESA_KEL_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.DESA_KELURAHAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_DESA_KEL_LAMA = R_DESA_KEL_LAMA; Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Desa_Kelurahan) = 0 AND LENGTH(LTRIM(RTRIM(Desa_Kelurahan))) > 2, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_kelurahan |
| R_DESA_KEL_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.DESA_KELURAHAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_DESA_KEL_BARU = R_DESA_KEL_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Desa_Kelurahan) = 1 OR LENGTH(LTRIM(RTRIM(Desa_Kelurahan))) < 2 OR UPPER(LTRIM(RTRIM(Desa_Kelurahan))) = 'KELURAHAN' OR REG_MATCH(UPPER(Desa_Kelurahan),'^[A-... |
| R_INDV_GOL_NSBH_LBUS_BARU | string(19) | nvarchar2(19) | VIEW_CUSTOMER360.GOL_NASABAH_LBUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_GOL_NSBH_LBUS_BARU = R_INDV_GOL_NSBH_LBUS_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(GOL_NASABAH_LBUS) = 0 AND IN(UPPER(ltrim(rtrim(GOL_NASABAH_LBUS))),'PERSEORANGAN', 'BUKAN PENDUDUK (NON RESIDEN)-PERSEORANGAN') , 'TRUE',... |
| R_INDV_GOL_NSBH_LBUS_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.GOL_NASABAH_LBUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_GOL_NSBH_LBUS_LAMA = R_INDV_GOL_NSBH_LBUS_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(GOL_NASABAH_LBUS) = 0 AND IN(UPPER(LTRIM(RTRIM(GOL_NASABAH_LBUS))), 'PERSEORANGAN', 'BUKAN PENDUDUK (NON RESIDE... |
| R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.HUBUNGAN_NASABAH_SISWA_EXA, VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU = R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'O... |
| R_INDV_JNS_ID_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.TIPE_NASABAH, VIEW_CUSTOMER360.WARGA_NEGARA | Expression.R_INDV_JNS_ID_BARU = R_INDV_JNS_ID_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(Jenis_Identitas) = 0 AND INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ( (UPPER(LTRIM(RTRIM(Warga_Negara))) = ... |
| R_INDV_JNS_ID_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.TIPE_NASABAH, VIEW_CUSTOMER360.WARGA_NEGARA | Expression.R_INDV_JNS_ID_LAMA = R_INDV_JNS_ID_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Identitas) = 0 AND ( ( UPPER(LTRIM(RTRIM(Warga_Negara... |
| R_INDV_JNS_IDENTITAS_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_BO, VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_JNS_IDENTITAS_BO_BARU = R_INDV_JNS_IDENTITAS_BO_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEK... |
| R_INDV_JNS_KLMN_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.JENIS_KELAMIN, VIEW_CUSTOMER360.NOMOR_IDENTITAS, VIEW_CUSTOMER360.TGL_LAHIR (+1) | Expression.R_INDV_JNS_KLMN_BARU = R_INDV_JNS_KLMN_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(jenis_identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Kelamin) = 0 AND REG_MATCH(LTRIM(RTRIM(UPPER(nomor_ide... |
| R_INDV_JNS_KLMN_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.JENIS_KELAMIN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_JNS_KLMN_LAMA = R_INDV_JNS_KLMN_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Kelamin) = 0 AND ( UPPER(Jenis_Kelamin) = 'MALE' ... |
| R_INDV_JNS_KEL_BO | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_KELAMIN_BO, VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_JNS_KEL_BO = R_INDV_JNS_KEL_BO; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( (UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNUL... |
| R_INDV_JNS_PKRJN_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_JNS_PKRJN_BARU = R_INDV_JNS_PKRJN_BARU; Expression.Output = IIF ( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R' , IIF ( INSTR( UPPER(LTRIM(RTRIM(Jenis_Identitas))) , 'NOMOR INDU')=0 AND ISNULL(Jenis_Pekerjaan) = 0 AND UPPER(LTRIM(RTRIM(Jenis_Pekerj... |
| R_INDV_JNS_PKRJN_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_JNS_PKRJN_LAMA = R_INDV_JNS_PKRJN_LAMA; Expression.Output_lama = IIF ( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Pekerjaan)=0, 'TRUE', 'FALSE' ), 'OTHERS' ); m... |
| R_INDV_JML_SB_DANA_BARU | string(50) | nvarchar2(50) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.JUMLAH_SUMBER_DANA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_JML_SB_DANA_BARU = R_INDV_JML_SB_DANA_BARU; Expression.Output = IIF ( -- selain CIF anak UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R' , IIF ( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jumlah_Sumber_Dana) = 0 , 'TRUE'... |
| R_INDV_JML_SB_DANA_LAMA | string(50) | nvarchar2(50) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.JUMLAH_SUMBER_DANA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_JML_SB_DANA_LAMA = R_INDV_JML_SB_DANA_LAMA; Expression.Output_lama = IIF ( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF ( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jumlah_Sumber_Dana) = 0, 'TRUE', 'FALSE' ), 'OT... |
| R_INDV_JML_TGGNG | string(10) | nvarchar2(10) | LKP:HIST_LOAN.AMOUNT, VIEW_CUSTOMER360.CIF, VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.JUMLAH_TANGGUNGAN (+2) | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED' AND AMOUNT > 0 AND ISNULL(AMOUNT) = 0 AND ISNULL(Jumlah_Tanggungan) = 0 ... |
| R_INDV_KAB_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_KAB_BARU = R_INDV_KAB_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kabupaten) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Negara) = 0 AND ( -- Luar Indonesia ( UPPER(Negara) <> 'ID' AND Kabupaten = '9999' AND Provinsi = '9999' )... |
| R_INDV_KAB_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_KAB_LAMA = R_INDV_KAB_LAMA; Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kabupaten) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Negara) = 0 AND ( -- Luar Indonesia ( UPPER(Negara) <> 'ID' AND Kabupaten = '9999' AND Provinsi = '99... |
| R_INDV_KEC_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KECAMATAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_KEC_BARU = R_INDV_KEC_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kecamatan) = 0 AND LENGTH(LTRIM(RTRIM(Kecamatan))) > 2 AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'KECAMATAN' AND REG_MATCH(LTRIM(RTRIM(UPPER(Kecamatan))),'^[a-zA... |
| R_INDV_KEC_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KECAMATAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_KEC_LAMA = R_INDV_KEC_LAMA; Expression.Output_lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kecamatan) = 0 AND LENGTH(LTRIM(RTRIM(Kecamatan))) > 2, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_kecamatan |
| R_INDV_KEWARGANEGARAAN_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_BO, VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.KEWARGANEGARAAN_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_KEWARGANEGARAAN_BO_BARU = R_INDV_KEWARGANEGARAAN_BO_BARU; Expression.Output = IIF (Tipe_Nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA... |
| R_INDV_KODEPOS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KODE_POS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_KODEPOS_BARU = R_INDV_KODEPOS_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kodepos) = 0 AND LENGTH(Kodepos) = 5 AND REG_MATCH(Kodepos, '^[0-9]{5}$') AND NOT REG_MATCH(Kodepos, '^(.)\1{4}$'), 'TRUE', 'FALSE' ), 'OTHERS' ); ma... |
| R_INDV_KODEPOS_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KODE_POS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_KODEPOS_LAMA = R_INDV_KODEPOS_LAMA; Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kodepos) = 0 AND LENGTH(Kodepos) = 5 AND REG_MATCH(Kodepos, '^[0-9]{5}$') AND NOT REG_MATCH(Kodepos, '^(.)\1{4}$'), 'TRUE', 'FALSE' ), 'OTHERS' ... |
| R_INDV_NM_IBU_KNDNG_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_IBU_KANDUNG, VIEW_CUSTOMER360.NAMA_IDENTITAS, VIEW_CUSTOMER360.NAMA_PELAPORAN, VIEW_CUSTOMER360.TEMPAT_LAHIR (+1) | Expression.R_INDV_NM_IBU_KNDNG_BARU = R_INDV_NM_IBU_KNDNG_BARU; Expression.output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(UPPER(LTRIM(RTRIM(nama_ibu_kandung)))) = 0 AND LENGTH(UPPER(LTRIM(RTRIM(nama_ibu_kandung)))) > 3 AND NOT IN( UPPER(LTRIM(RTRIM(nama_ibu_kan... |
| R_INDV_NM_IBU_KNDNG_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_IBU_KANDUNG, VIEW_CUSTOMER360.NAMA_IDENTITAS, VIEW_CUSTOMER360.NAMA_PELAPORAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NM_IBU_KNDNG_LAMA = R_INDV_NM_IBU_KNDNG_LAMA; Expression.output_lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(nama_ibu_kandung) = 0 AND LENGTH(LTRIM(RTRIM(nama_ibu_kandung))) >= 3 AND NOT IN( UPPER(LTRIM(RTRIM(nama_ibu_kandung))), 'IBU','MAMA',... |
| R_INDV_NM_LNGKP_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_IBU_KANDUNG, VIEW_CUSTOMER360.NAMA_PELAPORAN_PASANGAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NM_LNGKP_BARU = R_INDV_NM_LNGKP_BARU; Expression.output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(nama_lengkap) = 0 AND LENGTH(LTRIM(RTRIM(nama_lengkap))) >= 3 AND REG_MATCH(UPPER(nama_lengkap), '^[A-Za-z ]+$') AND UPPER(LTR... |
| R_INDV_NM_LNGKP_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_IBU_KANDUNG, VIEW_CUSTOMER360.NAMA_PELAPORAN_PASANGAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NM_LNGKP_LAMA = R_INDV_NM_LNGKP_LAMA; Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(nama_lengkap) = 0 AND LENGTH(LTRIM(RTRIM(nama_lengkap))) >= 3 AND REG_MATCH(UPPER(nama_lengkap), '^[A-Za-z ]+$') AND UPPE... |
| R_INDV_NM_PSNGN_BARU | string(10) | nvarchar2(10) | LKP:HIST_LOAN.AMOUNT, VIEW_CUSTOMER360.CIF, VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.NAMA_IDENTITAS (+5) | Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED' AND ISNULL(AMOUNT) = 0 AND AMOUNT>0 AND ISNULL(Nama_Pasangan) = 0 AND LENGTH(LTRIM(RTRIM(Nama... |
| R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_PERUSAHAAN_1, VIEW_CUSTOMER360.STATUS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU = R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'EMPLOYED' AND UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'SELF-EMPLOYED' OR ( ISNULL... |
| R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_PERUSAHAAN_1, VIEW_CUSTOMER360.STATUS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA = R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( IN(UPPER(LTRIM(RTRIM(Status_Pekerjaan))), 'EMPLOYED', 'SELF EMPLOYED') AND ISNULL(Nama_Perusahaan_... |
| R_INDV_NM_SS_IDENTITAS | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_IDENTITAS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NM_SS_IDENTITAS = R_INDV_NM_SS_IDENTITAS; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Nama_Identitas) = 0 AND NOT IN( UPPER(Nama_Identitas), 'CIF GANDA', 'CIFGANDA', 'CIF TIDAK DIGUNAKAN' )=1, 'TRUE', 'FALSE' ), 'OTHERS' ); mappl... |
| R_INDV_NM1_NM_ORTU1 | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.NAMA_IDENTITAS, VIEW_CUSTOMER360.TEMPAT_LAHIR_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NM1_NM_ORTU1 = R_INDV_NM1_NM_ORTU1; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ... |
| R_INDV_NEGARA_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NEGARA_BARU = R_INDV_NEGARA_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Negara) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ( -- Luar Indonesia ( UPPER(Negara )<> 'ID' AND Provinsi = '9999' AND Kabupaten = '9... |
| R_INDV_NEGARA_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NEGARA_LAMA = R_INDV_NEGARA_LAMA; Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Negara) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ( -- Luar Indonesia ( UPPER(Negara ) <> 'ID' AND Provinsi = '9999' AND Kabupate... |
| R_INDV_NO_IDENTITAS_BO | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.NO_IDENTITAS_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NO_IDENTITAS_BO = R_INDV_NO_IDENTITAS_BO; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( IN(UPPER(LTRIM(RTRIM(Jenis_Pekerjaan))), 'PELAJAR/MAHASISWA', 'IBU RUMAH TANGGA', 'ORANG TANPA PEKERJAAN') AND ISNULL(No_Identitas_Bo) = 0 AND REG_MAT... |
| R_INDV_NO_TLP_SLR_BO | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.NO_TELP_SELULER_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NO_TLP_SLR_BO = R_INDV_NO_TLP_SLR_BO; Expression.Output = IIF( Tipe_nasabah = 'R', IIF(( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND... |
| R_INDV_NO_TLP_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.NO_TELP_1, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NO_TLP_BARU = R_INDV_NO_TLP_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(No_telp_1) = 0 AND LENGTH(No_telp_1) >= 6 AND REG_MATCH(No_telp_... |
| R_INDV_NO_TLP_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.NO_TELP_1, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NO_TLP_LAMA = R_INDV_NO_TLP_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(No_telp_1) = 0 AND LENGTH(No_telp_1) >= 6 AND REG_MATCH(No_... |
| R_INDV_NO_TLP_HP_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.NO_TELP_HP, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NO_TLP_HP_BARU = R_INDV_NO_TLP_HP_BARU; Expression.Output = IIF ( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(no_tlp_hp) = 0 AND LENGTH(no_tlp_hp) >= 10 AND REG_MATCH(... |
| R_INDV_NO_TLP_HP_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.NO_TELP_HP, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NO_TLP_HP_LAMA = R_INDV_NO_TLP_HP_LAMA; Expression.Output_Lama = IIF ( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(no_tlp_hp) = 0 AND LENGTH(no_tlp_hp) >= 10 AND REG_M... |
| R_INDV_NO_TLP_TMP_KRJ_BO | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.NO_TLP_TEMPAT_KERJA_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NO_TLP_TMP_KRJ_BO = R_INDV_NO_TLP_TMP_KRJ_BO; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( (UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' )... |
| R_INDV_NMR_IDENTITAS | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.NOMOR_IDENTITAS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_NMR_IDENTITAS = R_INDV_NMR_IDENTITAS; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Nomor_Identitas) = 0 AND NOT ( INSTR(Nomor_Identitas,'9999')... |
| R_INDV_NMR_IDENTITAS_PSNGN | string(10) | nvarchar2(10) | (constant / system value) | Expression.R_INDV_NMR_IDENTITAS_PSNGN = R_INDV_NMR_IDENTITAS_PSNGN |
| R_INDV_NPWP_BARU | string(10) | nvarchar2(10) | LKP:HIST_LOAN.AMOUNT, VIEW_CUSTOMER360.CIF, VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.NPWP (+1) | Expression.output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND Amount > 50000000 AND ISNULL(NPWP) = 0 AND LENGTH(LTRIM(RTRIM(NPWP))) > 0 AND REG_MATCH(NPWP, '^[0-9]{15,16}$') AND NOT REG... |
| R_INDV_NPWP_LAMA | string(10) | nvarchar2(10) | LKP:HIST_LOAN.AMOUNT, VIEW_CUSTOMER360.CIF, VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.NPWP (+1) | Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND Amount > 50000000 AND -- tidak kosong ISNULL(NPWP) =0 AND LENGTH(LTRIM(RTRIM(NPWP))) > 0 -- hanya angka 15 atau 16 dig... |
| R_INDV_PEKERJAAN_BO | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_PEKERJAAN_BO = R_INDV_PEKERJAAN_BO; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( IN( UPPER(LTRIM(RTRIM(Jenis_Pekerjaan))), 'PELAJAR/MAHASISWA', 'IBU RUMAH TANGGA', 'ORANG TANPA PEKERJAAN' ) AND ISNULL(Pekerjaan_BO) = 0, 'TRUE', 'FALSE' )... |
| R_INDV_PENDIDIKAN_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.PENDIDIKAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_PENDIDIKAN_BARU = R_INDV_PENDIDIKAN_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( ISNULL(Pendidikan) = 0 AND LENGTH(LTRIM(RTRIM(Pendidikan))) > 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_pendidikan |
| R_INDV_PENDIDIKAN_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.PENDIDIKAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_PENDIDIKAN_LAMA = R_INDV_PENDIDIKAN_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(Pendidikan) = 0 AND LENGTH(LTRIM(RTRIM(Pendidikan))) > 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_pendidikan |
| R_INDV_PROVINSI_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_PROVINSI_BARU = R_INDV_PROVINSI_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ISNULL(Negara) = 0 AND ( -- Jika Negara bukan ID → harus 9999 ( UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND... |
| R_INDV_PROVINSI_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_PROVINSI_LAMA = R_INDV_PROVINSI_LAMA; Expression.Output_Lama = IIF( Tipe_Nasabah = 'R', IIF( ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ISNULL(Negara) = 0 AND ( ( UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND Provinsi = '9999' AND Kabupaten... |
| R_INDV_STATUS_PRKWN_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.STATUS_PERKAWINAN, VIEW_CUSTOMER360.TGL_LAHIR, VIEW_CUSTOMER360.TIPE_NASABAH | Expression1.out_jenis_identitas = UPPER(jenis_identitas); Expression1.Tgl_Lahir = Tgl_Lahir; mapplet:r_indv_status_perkawinan |
| R_INDV_STATUS_PRKWN_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.STATUS_PERKAWINAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression1.out_tipe_nasabah = UPPER(tipe_nasabah); Expression1.out_jenis_identitas = UPPER(jenis_identitas); mapplet:r_indv_status_perkawinan |
| R_INDV_STATUS_PERNIKAHAN_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.STATUS_PERNIKAHAN_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_STATUS_PERNIKAHAN_BO_BARU = R_INDV_STATUS_PERNIKAHAN_BO_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( (UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TA... |
| R_INDV_SUMBER_DANA_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.SUMBER_DANA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_SUMBER_DANA_BARU = R_INDV_SUMBER_DANA_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Sumber_Dana) = 0 AND UPPER(LTRIM(RTRIM(Sumber_Dana))) ... |
| R_INDV_SUMBER_DANA_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.SUMBER_DANA_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_SUMBER_DANA_BO_BARU = R_INDV_SUMBER_DANA_BO_BARU; Expression.Output = IIF (Tipe_Nasabah = 'R', IIF( (UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAA... |
| R_INDV_TGL_LAHIR_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TGL_LAHIR, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_TGL_LAHIR_BO_BARU = R_INDV_TGL_LAHIR_BO_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( ( UPPER(Pekerjaan_BO) = 'PELAJAR/MAHASISWA' OR UPPER(Pekerjaan_BO) = 'IBU RUMAH TANGGA' OR UPPER(Pekerjaan_BO) = 'ORANG TANPA PEKERJAAN' ) AND ISN... |
| R_INDV_TGL_LHR_PSGN_BARU | string(10) | nvarchar2(10) | LKP:HIST_LOAN.AMOUNT, VIEW_CUSTOMER360.CIF, VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.STATUS_PERKAWINAN (+2) | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R' , IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Tanggal_Lahir_Pasangan) = 0 AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED' AND AMOUNT > 0 AND ISNULL(AMOUNT... |
| R_INDV_TMPT_LHR_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_PELAPORAN, VIEW_CUSTOMER360.TEMPAT_LAHIR, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_TMPT_LHR_BARU = R_INDV_TMPT_LHR_BARU; Expression.output = IIF(Tipe_Nasabah ='R', IIF(ISNULL(tempat_lahir) = 0 AND LENGTH(tempat_lahir) >= 2 AND REG_MATCH(UPPER(tempat_lahir), '[A-Za-z ]+') AND UPPER(LTRIM(RTRIM(tempat_lahir))) <> UPPER(LTRIM(... |
| R_INDV_TMPT_LHR_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.NAMA_IBU_KANDUNG, VIEW_CUSTOMER360.NAMA_IDENTITAS, VIEW_CUSTOMER360.NAMA_PELAPORAN (+2) | Expression.R_INDV_TMPT_LHR_BO_BARU = R_INDV_TMPT_LHR_BO_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( --( --UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' --OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' --OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKER... |
| R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_BO, VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.TGL_EXPIRED_ID_YYYYMMDD, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU = R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R' AND ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORA... |
| R_INDV_TGL_LHR_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.NOMOR_IDENTITAS, VIEW_CUSTOMER360.TGL_LAHIR, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_TGL_LHR_BARU = R_INDV_TGL_LHR_BARU; Expression.output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Tgl_Lahir) = 0 AND TO_INTEGER(DATE_DIFF(SYSDATE,Tgl_Lahir,'YY'... |
| R_INDV_TGL_LHR_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.TGL_LAHIR, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_INDV_TGL_LHR_LAMA = R_INDV_TGL_LHR_LAMA; Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND -- tidak kosong ISNULL(Tgl_Lahir) = 0 -- usia min. 17th AND DATE... |
| R_INDV_WRG_NGR_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.TIPE_NASABAH, VIEW_CUSTOMER360.WARGA_NEGARA | Expression.R_INDV_WRG_NGR_BARU = R_INDV_WRG_NGR_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(Warga_Negara) = 0 AND INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ( UPPER(LTRIM(RTRIM(Warga_Negara))) = 'I... |
| R_INDV_NMR_IDNTTS_PSGN_BARU | string(10) | nvarchar2(10) | LKP:HIST_LOAN.AMOUNT, VIEW_CUSTOMER360.CIF, VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.NOMOR_IDENTITAS (+3) | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(AMOUNT) = 0 AND AMOUNT>0 AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED' AND ISNULL(Nomor_Identitas_Pasangan)... |
| R_INDV_WRG_NGR_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.TIPE_NASABAH, VIEW_CUSTOMER360.WARGA_NEGARA | Expression.R_INDV_WRG_NGR_LAMA = R_INDV_WRG_NGR_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Warga_Negara) = 0 AND UPPER(LTRIM(RTRIM(Warga_Negara))) =... |
| R_NINDV_ALMT_PRSHAAN_BARU | string(100) | nvarchar2(100) | VIEW_CUSTOMER360.ALAMAT_PERUSAHAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_ALMT_PRSHAAN_BARU = R_NINDV_ALMT_PRSHAAN_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(ALAMAT_PERUSAHAAN) = 0 AND LENGTH(LTRIM(RTRIM(ALAMAT_PERUSAHAAN))) >= 3 AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(ALAMAT_PERUSAHAAN))), '^ALAMAT... |
| R_NINDV_ALMT_PRSHAAN_LAMA | string(100) | nvarchar2(100) | VIEW_CUSTOMER360.ALAMAT_PERUSAHAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_ALMT_PRSHAAN_LAMA = R_NINDV_ALMT_PRSHAAN_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(ALAMAT_PERUSAHAAN) = 0 AND LENGTH(LTRIM(RTRIM(ALAMAT_PERUSAHAAN))) > 3, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet... |
| R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU | string(100) | nvarchar2(100) | VIEW_CUSTOMER360.ALAMAT_SESUAI_DOMISILI_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU = R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF(ISNULL(alamat_sesuai_domisili_bo) = 0 AND LENGTH(alamat_sesuai_domisili_bo) >= 3 AND INSTR(UPPER(alamat_sesuai_domisili_bo), 'CLEA... |
| R_NINDV_ALMT_TMPT_KRJA_BO_BARU | string(100) | nvarchar2(100) | VIEW_CUSTOMER360.ALAMAT_TEMPAT_KERJA_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_ALMT_TMPT_KRJA_BO_BARU = R_NINDV_ALMT_TMPT_KRJA_BO_BARU; Expression.Output_Offaddr = IIF(Tipe_Nasabah != 'R', IIF(ISNULL(Input_Offaddr) = 1 , 'FALSE', 'TRUE'),'OTHERS'); mapplet:r_nindv_alamat_tempat_kerja_bo |
| R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.ALAMAT_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU = R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU; Expression.Output = IIF( Tipe_nasabah != 'R', IIF( ISNULL(Alamat_Pengurus) = 0 AND REG_MATCH(UPPER(Alamat_Pengurus), '^[A-Z ]{3,}$') AND IN(UPPER(Alamat_Pengurus), 'A... |
| R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.ALAMAT_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA = R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(Alamat_Pengurus) = 0 AND LENGTH(RTRIM(LTRIM(Alamat_Pengurus))) > 3 AND NOT IN(UPPE... |
| R_NINDV_BNTK_BDN_USH_BARU | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.BENTUK_BADAN_USAHA, VIEW_CUSTOMER360.NAMA_PERUSAHAAN_1, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_BNTK_BDN_USH_BARU = R_NINDV_BNTK_BDN_USH_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Bentuk_Badan_Usaha) = 0 AND ( (Bentuk_Badan_Usaha = '202' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*CV.*')) OR (Bentuk_Badan_Usaha = '2... |
| R_NINDV_BNTK_BDN_USH_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.BENTUK_BADAN_USAHA, VIEW_CUSTOMER360.NAMA_PERUSAHAAN_1, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_BNTK_BDN_USH_LAMA = R_NINDV_BNTK_BDN_USH_LAMA; Expression.Output_Lama = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Bentuk_Badan_Usaha) = 0 AND ( (Bentuk_Badan_Usaha = '202' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*CV.*')) OR (Bentuk_Badan_Usaha... |
| R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.BIDANG_USAHA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU = R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU; Expression.Output = IIF(Tipe_Nasabah != 'R', IIF( ISNULL(bidang_usaha_bd) = 1 OR (bidang_usaha_bd <> '9999' AND bidang_usaha_bd <> '1390'), 'FALSE', 'TRUE'),'OTHERS... |
| R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.BIDANG_USAHA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA = R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(bidang_usaha_bd) = 0 AND NOT IN(UPPER(LTRIM(RTRIM(bidang_usaha_bd))), 'SARANA LA... |
| R_NINDV_DS_KLRHN_BARU | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.DESA_KELURAHAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_DS_KLRHN_BARU = R_NINDV_DS_KLRHN_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Desa_kelurahan) = 0 AND LENGTH(LTRIM(RTRIM(Desa_kelurahan))) >= 2 AND REG_MATCH(UPPER(Desa_kelurahan), '^[A-Za-z]+( [A-Za-z]+)*$') = 1 AND UPPER... |
| R_NINDV_DS_KLRHN_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.DESA_KELURAHAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_DS_KLRHN_LAMA = R_NINDV_DS_KLRHN_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Desa_kelurahan) = 0 AND LENGTH(LTRIM(RTRIM(Desa_kelurahan))) > 2 AND REG_MATCH(UPPER(Desa_kelurahan), '^[A-Za-z ]+$') ... |
| R_NINDV_GOL_NSBH_LBUS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.GOL_NASABAH_LBUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_GOL_NSBH_LBUS_BARU = R_NINDV_GOL_NSBH_LBUS_BARU; Expression.Output = IIF(Tipe_Nasabah != 'R', IIF(ISNULL(gol_nasabah_lbus)=0 AND NOT IN(UPPER(gol_nasabah_lbus), 'PERSEORANGAN', 'BUKAN PENDUDUK (NON RESIDEN)-PERSEORANGAN'), 'TRUE', 'FALSE'), ... |
| R_NINDV_GOL_NSBH_LBUS_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.GOL_NASABAH_LBUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_GOL_NSBH_LBUS_LAMA = R_NINDV_GOL_NSBH_LBUS_LAMA; Expression.Output_Lama = IIF(Tipe_Nasabah != 'R', IIF(ISNULL(gol_nasabah_lbus)=0 AND NOT IN(UPPER(gol_nasabah_lbus), 'PERSEORANGAN', 'BUKAN PENDUDUK (NON RESIDEN)-PERSEORANGAN'), 'TRUE', 'FALS... |
| R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JABATAN_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU = R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU; Expression.Output = IIF (Tipe_Nasabah !='R', IIF( ISNULL(jabatanpengurus_jabatanpenanggungjawab) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_jabatanpengurus_jabatan... |
| R_NINDV_JNS_IDNTTS_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_JNS_IDNTTS_BO_BARU = R_NINDV_JNS_IDNTTS_BO_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Jenis_Identitas_BO) = 0 AND ( UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) = 'KTP' OR UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) = 'PASSPORT' ... |
| R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.KEWARGANEGARAAN_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU = R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Jenis_Identitas_pengurus) = 0 AND ( UPPER(Jenis_Identitas_pengurus) = 'KTP' AND UPPER(Kewarganegaraan_Pengurus) ... |
| R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.KEWARGANEGARAAN_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA = R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(Jenis_Identitas_pengurus) = 0 AND ( ( UPPER(LTRIM(RTRIM(Jenis_Identitas_pengurus))) ... |
| R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.JENIS_KELAMIN_PENGURUS, VIEW_CUSTOMER360.NO_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.TGL_LAHIR_PENGURUS (+1) | Expression.R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU = R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU; Expression.Output = IIF( UPPER(RTRIM(LTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(UPPER(RTRIM(LTRIM(jenis_kelamin_pengurus)))) = 0 AND UPPER(LTRIM(RTRIM(jenis_kela... |
| R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_KELAMIN_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA = R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA; Expression.Output_Lama = IIF( UPPER(RTRIM(LTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus)))) = 0 AND (UPPER(LTRIM(RTRIM(jeni... |
| R_NINDV_JNSPKRJAAN_PNGRS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_PEKERJAAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_JNSPKRJAAN_PNGRS_BARU = R_NINDV_JNSPKRJAAN_PNGRS_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Jenis_Pekerjaan) = 0 ,'TRUE','FALSE'),'OTHERS'); mapplet:r_nindv_jenispekerjaan_pengurus |
| R_NINDV_JMLH_SMBR_DN_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JUMLAH_SUMBER_DANA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_JMLH_SMBR_DN_BARU = R_NINDV_JMLH_SMBR_DN_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF(ISNULL(Jumlah_Sumber_Dana)=0 AND NOT IN(Jumlah_Sumber_Dana, '25', '10', '11', '12', '30'), 'TRUE', 'FALSE'),'OTHERS'); mapplet:r_nindv_jumlah_sumb... |
| R_NINDV_JMLH_SMBR_DN_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JUMLAH_SUMBER_DANA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_JMLH_SMBR_DN_LAMA = R_NINDV_JMLH_SMBR_DN_LAMA; Expression.Output_Lama = IIF(Tipe_Nasabah !='R', IIF(ISNULL(Jumlah_Sumber_Dana)=0 AND NOT IN(Jumlah_Sumber_Dana, '25', '10', '11', '12', '30'), 'TRUE', 'FALSE'),'OTHERS'); mapplet:r_nindv_jumlah... |
| R_NINDV_KCMTN_BARU | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.KECAMATAN, VIEW_CUSTOMER360.NAMA_PELAPORAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KCMTN_BARU = R_NINDV_KCMTN_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Kecamatan) = 0 AND LENGTH(LTRIM(RTRIM(Kecamatan))) >= 2 AND REG_MATCH(UPPER(Kecamatan), '.*[^A-Za-z ].*') = 1 AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'B... |
| R_NINDV_KCMTN_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KECAMATAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KCMTN_LAMA = R_NINDV_KCMTN_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Kecamatan) = 0 AND LENGTH(LTRIM(RTRIM(Kecamatan))) > 2 AND REG_MATCH(UPPER(Kecamatan), '^[A-Za-z ]+$') AND NOT IN(UPPER(LTRI... |
| R_NINDV_KCMTN_PNGRS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KECAMATAN_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KCMTN_PNGRS_BARU = R_NINDV_KCMTN_PNGRS_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Kecamatan_Pengurus) = 0 AND REG_MATCH(UPPER(Kecamatan_Pengurus),'^[A-Za-z]{2,}$') AND NOT REG_MATCH( UPPER(Kecamatan_Pengurus), '^(KECAMATAN... |
| R_NINDV_KLRHN_PNGRS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KELURAHAN_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KLRHN_PNGRS_BARU = R_NINDV_KLRHN_PNGRS_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Kelurahan_Pengurus) = 0 AND REG_MATCH(UPPER(Kelurahan_Pengurus),'^[A-Za-z]{2,}$') AND NOT REG_MATCH( UPPER(Kelurahan_Pengurus), '^(KELURAHAN... |
| R_NINDV_KWRGNGRAAN_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TIPE_NASABAH, VIEW_CUSTOMER360.WARGA_NEGARA | Expression.R_NINDV_KWRGNGRAAN_BARU = R_NINDV_KWRGNGRAAN_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( REG_MATCH(UPPER(Kewarganegaraan), '^(?!\s*$).+'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_kewarganegaraan |
| R_NINDV_KWRGNGRAAN_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TIPE_NASABAH, VIEW_CUSTOMER360.WARGA_NEGARA | Expression.R_NINDV_KWRGNGRAAN_LAMA = R_NINDV_KWRGNGRAAN_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Kewarganegaraan) = 0 , 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_kewarganegaraan |
| R_NINDV_KWRGNGRAAN_BO_BARU | string(6) | nvarchar2(6) | VIEW_CUSTOMER360.JENIS_IDENTITAS_BO, VIEW_CUSTOMER360.KEWARGANEGARAAN_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KWRGNGRAAN_BO_BARU = R_NINDV_KWRGNGRAAN_BO_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Kewarganegaraan_BO) = 0 AND ISNULL(Jenis_Identitas_bo) = 0 AND NOT ( UPPER(Kewarganegaraan_BO )<> 'ID' AND UPPER(Jenis_Identitas_bo) <... |
| R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.KEWARGANEGARAAN_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU = R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(kewarganegaraan_pengurus) = 1 OR UPPER(RTRIM(LTRIM(kewarganegaraan_pengurus))) = '' OR ((UPPER(RTRIM(LTRIM(k... |
| R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.KEWARGANEGARAAN_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA = R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(jenis_identitas_pengurus) = 0 AND ( ( UPPER(LTRIM(RTRIM(jenis_identitas_pengurus))... |
| R_NINDV_KODE_POS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KODE_POS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KODE_POS_BARU = R_NINDV_KODE_POS_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Kode_pos) = 1 OR REG_MATCH(Kode_pos,'^[0-9]+$') = 1 OR LENGTH(Kode_pos) <> 5 OR REG_MATCH(Kode_pos,'^([0-9])\1{4}$') OR REG_MATCH(Kode_pos,'^(0123... |
| R_NINDV_KODE_POS_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KODE_POS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KODE_POS_LAMA = R_NINDV_KODE_POS_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Kode_pos) = 1 AND LENGTH(LTRIM(RTRIM(Kode_pos))) != 5 AND REG_MATCH(Kode_pos, '^[0-9]+$') = 0 AND REG_MATCH(Kode_pos, ... |
| R_NINDV_KODE_POS_PNGRS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KODE_POS_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KODE_POS_PNGRS_BARU = R_NINDV_KODE_POS_PNGRS_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF(ISNULL(kode_pos_pengurus) = 0 AND REG_MATCH(kode_pos_pengurus,'^\d{5}$'),'TRUE','FALSE' ),'OTHERS'); mapplet:r_nindv_kode_pos_pengurus |
| R_NINDV_KT_KBPTN_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KT_KBPTN_BARU = R_NINDV_KT_KBPTN_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( LENGTH(LTRIM(RTRIM(Kabupaten))) >0 AND LENGTH(LTRIM(RTRIM(Provinsi))) >0 AND LENGTH(LTRIM(RTRIM(Negara))) >0 AND ( -- Kasus luar Indonesia ( UPPER(LTRI... |
| R_NINDV_KT_KBPTN_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KT_KBPTN_LAMA = R_NINDV_KT_KBPTN_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Kabupaten) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Negara) = 0 AND ( ( -- Kasus luar Indonesia UPPER(LTRIM(RTRIM(Negar... |
| R_NINDV_KT_PNGRS_PNGGNGJWB_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KOTA_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KT_PNGRS_PNGGNGJWB_BARU = R_NINDV_KT_PNGRS_PNGGNGJWB_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( --not blank ISNULL(kota_pengurus_penanggungjwab)=0 -- tidak terisi BRIS BRIN AND NOT IN(UPPER(kota_pengurus_penanggungjwab), 'BRIS', ... |
| R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KOTA_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA = R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(kota_pengurus_penanggungjwab) = 0 AND NOT IN(UPPER(LTRIM(RTRIM(kota_pengurus_penanggungjwab))), 'B... |
| R_NINDV_NM_LNGKP_BARU | string(50) | nvarchar2(50) | VIEW_CUSTOMER360.NAMA_PELAPORAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NM_LNGKP_BARU = R_NINDV_NM_LNGKP_BARU; Expression.Output = IIF( TIPE_NASABAH != 'R', IIF( ISNULL(NAMA_LENGKAP) = 1 OR LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) = 0 OR UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) = 'NN' OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP... |
| R_NINDV_NM_LNGKP_LAMA | string(50) | nvarchar2(50) | VIEW_CUSTOMER360.NAMA_PELAPORAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NM_LNGKP_LAMA = R_NINDV_NM_LNGKP_LAMA; Expression.Output_lama = IIF( TIPE_NASABAH != 'R', IIF( ISNULL(NAMA_LENGKAP) = 1 OR LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) = 0 OR UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) = 'NN' OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LE... |
| R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_IDENTITAS, VIEW_CUSTOMER360.TEMPAT_LAHIR_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU = R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU; Expression.Output = IIF( TIPE_NASABAH != 'R', IIF( ISNULL(NAMA_IDENTITAS) = 0 AND LENGTH(LTRIM(RTRIM(NAMA_IDENTITAS))) >= 3 AND REG_MATCH(UPPER(NAMA_IDENTIT... |
| R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU = R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF(ISNULL(LTRIM(RTRIM(Nama_pengurus)))=0 AND LENGTH(LTRIM(RTRIM(Nama_pengurus))) >= 2 AND REG_MATCH(UPPER(Nama_pengurus), '^[A-Za-z... |
| R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NAMA_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA = R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA; Expression.Output_Lama = IIF(Tipe_Nasabah !='R', IIF(ISNULL(LTRIM(RTRIM(Nama_pengurus)))=0 AND LENGTH(LTRIM(RTRIM(Nama_pengurus))) >= 2 AND REG_MATCH(UPPER(Nama_pengurus), '^[A... |
| R_NINDV_NGR_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NGR_BARU = R_NINDV_NGR_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( LENGTH(LTRIM(RTRIM(Negara))) >0 AND ( ( UPPER(LTRIM(RTRIM(Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Provinsi))) <> 'DI LUAR INDONESIA' AND UPPER(LTRIM(RTRIM(Kabupat... |
| R_NINDV_NGR_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NGR_LAMA = R_NINDV_NGR_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Negara) = 0 AND ( ( UPPER(LTRIM(RTRIM(Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Provinsi))) <> 'DI LUAR INDONESIA' AND UPPER(LTRIM(... |
| R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.NEGARA_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU = R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(negara_pengurus) = 0, 'TRUE', 'FALSE'), 'OTHERS'); mapplet:r_nindv_negara_pengurus_penanggungjawab |
| R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.NEGARA_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA = R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(negara_pengurus) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_negara_pengurus_penanggun... |
| R_NINDV_NO_AKTA_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NO_AKTA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NO_AKTA_BARU = R_NINDV_NO_AKTA_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(no_akta) = 0 AND no_akta <> '0' AND REG_MATCH(no_akta, '.*[0-9].*') AND NOT REG_MATCH(no_akta, '^[^A-Za-z0-9]+$'), 'TRUE', 'FALSE' ),'OTHERS'); mapp... |
| R_NINDV_NO_AKTA_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NO_AKTA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NO_AKTA_LAMA = R_NINDV_NO_AKTA_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(no_akta) = 0 AND ltrim(rtrim(no_akta)) <> '0' AND REG_MATCH(no_akta, '.*[0-9].*') AND REG_MATCH(UPPER(no_akta), '^[^A-Za... |
| R_NINDV_NO_HP_PNGRS_BARU | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.NO_HP_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NO_HP_PNGRS_BARU = R_NINDV_NO_HP_PNGRS_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(no_hp_pengurus) = 0 AND LENGTH(no_hp_pengurus) >= 10 AND REG_MATCH(no_hp_pengurus, '^[0-9]+$') AND INSTR(no_hp_pengur... |
| R_NINDV_NO_HP_PNGRS_LAMA | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.NO_HP_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NO_HP_PNGRS_LAMA = R_NINDV_NO_HP_PNGRS_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(no_hp_pengurus) = 0 AND LENGTH(no_hp_pengurus) >= 10 AND REG_MATCH(no_hp_pengurus, '^[0-9]+$') AND INSTR(no_hp_p... |
| R_NINDV_NO_IDENTITAS_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NO_IDENTITAS_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NO_IDENTITAS_BO_BARU = R_NINDV_NO_IDENTITAS_BO_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(No_Identitas_bo) = 0 AND UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) = 'KTP' AND REG_MATCH(No_Identitas_bo,'^\d{16}$') AND NOT REG_MATCH... |
| R_NINDV_NO_TLP_SELULER_BO_BARU | string(14) | nvarchar2(14) | VIEW_CUSTOMER360.NO_TELP_SELULER_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NO_TLP_SELULER_BO_BARU = R_NINDV_NO_TLP_SELULER_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(NO_TELP_SELULER_BO) = 0 AND REG_MATCH(NO_TELP_SELULER_BO, '^62[0-9]{8,}$') AND NOT REG_MATCH(NO_TELP_SELULER_BO, '([0-9])\1{4,}... |
| R_NINDV_NO_TLP_KANTOR_BARU | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.NO_TELP_KANTOR, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NO_TLP_KANTOR_BARU = R_NINDV_NO_TLP_KANTOR_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(Input) = 1 OR NOT REG_MATCH(Input, '^021[0-9]+$') OR LENGTH(Input) < 6 OR REG_MATCH(Input, '^([0-9])\1{4}$'), 'FALSE', 'TRUE' ) , 'OTHE... |
| R_NINDV_NO_TLP_KANTOR_LAMA | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.NO_TELP_KANTOR, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NO_TLP_KANTOR_LAMA = R_NINDV_NO_TLP_KANTOR_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Input) = 0 AND LENGTH(LTRIM(RTRIM(Input))) > 6 AND REG_MATCH(Input, '^021[0-9]+$') AND REG_MATCH(Input, '^([... |
| R_NINDV_NO_TLP_TMP_KERJA_BO_BARU | string(12) | nvarchar2(12) | VIEW_CUSTOMER360.NO_TLP_TEMPAT_KERJA_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NO_TLP_TMP_KERJA_BO_BARU = R_NINDV_NO_TLP_TMP_KERJA_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( -- Jika value tidak null, maka kondisinya True ISNULL(NO_TLP_TEMPAT_KERJA_BO) = 0 AND --AND REG_MATCH(NO_TLP_TEMPAT_KERJA_BO, '^[0... |
| R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.JENIS_KELAMIN_PENGURUS, VIEW_CUSTOMER360.NO_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.TGL_LAHIR_PENGURUS (+1) | Expression.R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU = R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( UPPER(jenis_identitas_pengurus )= 'KTP' AND ISNULL(nomor_identitas_pengurus)=0 AND REG_MATCH(nomor_identitas_pengurus,... |
| R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.NO_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA = R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA; Expression.Output_Lama = IIF( Tipe_Nasabah !='R', IIF( UPPER(jenis_identitas_pengurus )= 'KTP' --not blank AND ISNULL(nomor_identitas_pengurus)=0 --only number AND REG_... |
| R_NINDV_NOSIUP_NOLEGALITAS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NO_SIUP_NO_LEGALITAS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NOSIUP_NOLEGALITAS_BARU = R_NINDV_NOSIUP_NOLEGALITAS_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(Input_SIUP) = 0 AND LTRIM(RTRIM(Input_SIUP)) != '0' AND REG_MATCH(UPPER(LTRIM(RTRIM(Input_SIUP))), '^[^A-Za-z0-9]+$') = 0 AND... |
| R_NINDV_NOSIUP_NOLEGALITAS_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NO_SIUP_NO_LEGALITAS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NOSIUP_NOLEGALITAS_LAMA = R_NINDV_NOSIUP_NOLEGALITAS_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Input_SIUP) = 0 AND LTRIM(RTRIM(Input_SIUP)) <> '0' AND REG_MATCH(LTRIM(RTRIM(Input_SIUP)), '^[0-9... |
| R_NINDV_NPWP_BARU | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.NPWP, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NPWP_BARU = R_NINDV_NPWP_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', --not empty --not empty IIF( ISNULL(NOMOR_IDENTITAS_BADAN_USAHA) = 1 OR NOT REG_MATCH(NOMOR_IDENTITAS_BADAN_USAHA, '^[0-9]{15,16}$') OR SUBSTR(NOMOR_IDENTITAS_BADAN_... |
| R_NINDV_NPWP_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.NPWP, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NPWP_LAMA = R_NINDV_NPWP_LAMA; Expression.Output_lama = IIF( Tipe_Nasabah !='R', IIF( ISNULL(NOMOR_IDENTITAS_BADAN_USAHA) = 1 OR NOT REG_MATCH(NOMOR_IDENTITAS_BADAN_USAHA, '^[0-9]{15,16}$') OR IN(SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA,1,6), '111... |
| R_NINDV_NPWP_PENGURUS_BARU | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.NPWP_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NPWP_PENGURUS_BARU = R_NINDV_NPWP_PENGURUS_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) !='R', IIF( ISNULL(input_npwp_pengurus) = 0 AND (LENGTH(input_npwp_pengurus) = 15 OR LENGTH(input_npwp_pengurus) = 16) AND REG_MATCH(... |
| R_NINDV_NPWP_PENGURUS_LAMA | string(20) | nvarchar2(20) | VIEW_CUSTOMER360.NPWP_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_NPWP_PENGURUS_LAMA = R_NINDV_NPWP_PENGURUS_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) !='R', IIF( ISNULL(input_npwp_pengurus) = 0 AND (LENGTH(input_npwp_pengurus) = 15 OR LENGTH(input_npwp_pengurus) = 16) AND REG_M... |
| R_NINDV_PEKERJAAN_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.PEKERJAAN_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_PEKERJAAN_BO_BARU = R_NINDV_PEKERJAAN_BO_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Pekerjaan_BO) = 0 , 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_pekerjaan_bo |
| R_NINDV_PROPINSI_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.KABUPATEN, VIEW_CUSTOMER360.NEGARA, VIEW_CUSTOMER360.PROVINSI, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_PROPINSI_BARU = R_NINDV_PROPINSI_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( LENGTH(LTRIM(RTRIM(Provinsi))) >0 AND LENGTH(LTRIM(RTRIM(Negara))) >0 AND LENGTH(LTRIM(RTRIM(Kabupaten))) >0 AND ( ( UPPER(LTRIM(RTRIM(Negara))) = 'ID'... |
| R_NINDV_PROVINSI_PENGURUS_BARU | string(30) | nvarchar2(30) | VIEW_CUSTOMER360.PROVINSI_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_PROVINSI_PENGURUS_BARU = R_NINDV_PROVINSI_PENGURUS_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(input_provinsi_pengurus) = 0 , 'TRUE', 'FALSE') , 'OTHERS' ); mapplet:r_nindv_provinsi_pengurus |
| R_NINDV_STATUS_PERNIKAHAN_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.STATUS_PERNIKAHAN_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_STATUS_PERNIKAHAN_BO_BARU = R_NINDV_STATUS_PERNIKAHAN_BO_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Status_Pernikahan_BO) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_status_pernikahan_bo |
| R_NINDV_SUMBER_DANA_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.SUMBER_DANA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_SUMBER_DANA_BARU = R_NINDV_SUMBER_DANA_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(ISNULL(sumber_dana)=0 AND NOT IN(sumber_dana, '25', '10', '11', '12', '30'), 'TRUE', 'FALSE') , 'OTHERS' ); mapplet:r_nindv_sumber_dana |
| R_NINDV_SUMBER_DANA_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.SUMBER_DANA_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_SUMBER_DANA_BO_BARU = R_NINDV_SUMBER_DANA_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(ISNULL(Sumber_dana_BO) = 1, 'FALSE', 'TRUE') , 'OTHERS' ); mapplet:r_nindv_sumber_dana_bo |
| R_NINDV_TANGGAL_LHR_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TANGGAL_LAHIR_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TANGGAL_LHR_BO_BARU = R_NINDV_TANGGAL_LHR_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(ISNULL(Tanggal_lahir_BO)=1,'FALSE','TRUE') , 'OTHERS' ); mapplet:r_nindv_tanggal_lahir_bo |
| R_NINDV_TGL_LHR_PENGURUS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.NO_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.TGL_LAHIR_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TGL_LHR_PENGURUS_BARU = R_NINDV_TGL_LHR_PENGURUS_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( UPPER(jenis_identitas_pengurus )= 'KTP' AND ISNULL(Tgl_Lahir_Pengurus) = 0 AND SUBSTR(TO_CHAR(Tgl_Lahir_Pengurus, 'YYYY'), 3, 2) = SUBST... |
| R_NINDV_TGL_LHR_PENGURUS_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.JENIS_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.NO_IDENTITAS_PENGURUS, VIEW_CUSTOMER360.TGL_LAHIR_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TGL_LHR_PENGURUS_LAMA = R_NINDV_TGL_LHR_PENGURUS_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(Tgl_Lahir_Pengurus) = 0 AND UPPER(LTRIM(RTRIM(jenis_identitas_pengurus))) = 'KTP' AND SUBSTR(TO_CHAR(T... |
| R_NINDV_TEMPAT_LHR_BO_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TEMPAT_LAHIR_BO, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TEMPAT_LHR_BO_BARU = R_NINDV_TEMPAT_LHR_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(ISNULL(Input) = 0 AND REG_MATCH(UPPER(Input),'^[A-Za-z]{2,}$') AND NOT REG_MATCH(UPPER(Input),'^(CLEANSING)$'),'TRUE','FALSE') , 'OTHERS' ); ma... |
| R_NINDV_TMPT_LHR_PENGURUS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TEMPAT_LAHIR_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TMPT_LHR_PENGURUS_BARU = R_NINDV_TMPT_LHR_PENGURUS_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(Tempat_lahir_pengurus)=0 AND REG_MATCH(UPPER(Tempat_lahir_pengurus), '^[A-Za-z ]{2,}$') AND NOT IN(UPPER(Tempat_lahir_pengurus)... |
| R_NINDV_TMPT_LHR_PENGURUS_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TEMPAT_LAHIR_PENGURUS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TMPT_LHR_PENGURUS_LAMA = R_NINDV_TMPT_LHR_PENGURUS_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(Tempat_lahir_pengurus) = 0 AND LENGTH(LTRIM(RTRIM(Tempat_lahir_pengurus))) > 2 AND NOT IN(UPPER(LTRI... |
| R_NINDV_TEMPAT_PENDIRIAN_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TEMPAT_PENDIRIAN, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TEMPAT_PENDIRIAN_BARU = R_NINDV_TEMPAT_PENDIRIAN_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(ISNULL(Tempat_Pendirian) = 1, 'FALSE', 'TRUE') , 'OTHERS' ); mapplet:r_nindv_tempat_pendirian |
| R_NINDV_TGL_AKTA_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TANGGAL_CIF, VIEW_CUSTOMER360.TGL_AKTA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TGL_AKTA_BARU = R_NINDV_TGL_AKTA_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(input) = 0 AND input > tgl_buka_cif , 'TRUE' , 'FALSE' ) , 'OTHERS' ); mapplet:r_nindv_tgl_akta |
| R_NINDV_TGL_AKTA_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TANGGAL_CIF, VIEW_CUSTOMER360.TGL_AKTA, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TGL_AKTA_LAMA = R_NINDV_TGL_AKTA_LAMA; Expression.Outpu_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(input) = 0 AND ISNULL(tgl_buka_cif) = 0 AND input > tgl_buka_cif, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_tgl_ak... |
| R_NINDV_TGL_EXPIRED_BO_BARU | string(100) | nvarchar2(100) | VIEW_CUSTOMER360.JENIS_IDENTITAS, VIEW_CUSTOMER360.TGL_EXPIRED_ID_YYYYMMDD, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TGL_EXPIRED_BO_BARU = R_NINDV_TGL_EXPIRED_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(UPPER(Jenis_Identitas )= 'PASSPORT' AND ISNULL(TGL_EXPIRED_ID_YYYYMMDD) = 0 AND IS_DATE(TGL_EXPIRED_ID_YYYYMMDD, 'YYYYMMDD') AND DATE_DIFF(SY... |
| R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TGL_TERBIT_SIUP_LEGALITAS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU = R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(Input_Tglterbitsiup) = 0 , 'TRUE' , 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_tglterbitsiup_legalitas |
| R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA | string(10) | nvarchar2(10) | VIEW_CUSTOMER360.TGL_TERBIT_SIUP_LEGALITAS, VIEW_CUSTOMER360.TIPE_NASABAH | Expression.R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA = R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Input_Tglterbitsiup) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_tglterbitsiup... |
| PROCESSED_DATE | date/time(29) | timestamp(29) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-11 | Medium | Profiling column R_INDV_NMR_IDENTITAS_PSNGN has no source in 1 of 18 m_prf_* mappings |
| F-33 | Low | Mappings that no workflow runs (copies / stubs) |
| F-39 | Low | A profiling mapping holds 36 reference lookups |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_prf_view_customer_360_bak | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
