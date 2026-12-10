# Mapplet `mpl_rules`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_rules |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | Profilings |
| Used by | m_prf_appel, m_prf_bsi_smart, m_prf_byond, m_prf_core_banking, m_prf_exa, m_prf_hc_asscend, m_prf_hc_fcos, m_prf_jfast, m_prf_nos_classic_cilem, m_prf_nos_classic_gadai, m_prf_nos_classic_migol, m_prf_nos_classic_migol_topup ... |
| Inputs | alamat, Tipe_Nasabah, status_pekerjaan, alamat_perusahaan, alamat_sesuai_domisili_bo, jenis_pekerjaan, alamat_tempat_kerja_bo, desa_kelurahan, gol_nasabah_lbus, hubungan_nasabah_siswa_exa, warga_negara, jenis_identitas_bo, jenis_identitas, nomor_identitas, jenis_kelamin, tgl_lahir, jenis_kelamin_bo, jumlah_tanggungan, cif, status_perkawinan, kabupaten, provinsi, negara, kecamatan, kewarganegaraan_bo, nama_ibu_kandung, nama_identitas, nama_lengkap, tempat_lahir, nama_pasangan, nama_perusahaan_1, jumlah_sumber_dana, tempat_lahir_bo, no_identitas_bo, no_telp_seluler_bo, no_telp_1, no_tlp_hp, no_tlp_tempat_kerja_bo, npwp, pekerjaan_bo, pendidikan, status_pernikahan_bo, sumber_dana, sumber_dana_bo, tanggal_lahir_pasangan, tgl_expired_id_yyyymmdd, alamat_pengurus, bentuk_badan_usaha, bidang_usaha_bd, nomor_identitas_pasangan, jabatan_pengurus, jenis_identitas_pengurus, kewarganegaraan_pengurus, nomor_identitas_pengurus, jenis_kelamin_pengurus, tgl_lahir_pengurus, kecamatan_pengurus, kelurahan_pengurus, kode_pos, kode_pos_pengurus, kota_pengurus, nama_pengurus, negara_pengurus, no_akta, no_hp_pengurus, no_telp_kantor, no_siup_no_legalitas, npwp_pengurus, provinsi_pengurus, tanggal_lahir_bo, tempat_lahir_pengurus, tempat_pendirian, tgl_akta, tgl_terbit_siup_legalitas, kode_cabang |
| Outputs | CIF, KODE_CABANG, R_INDV_ALMT_SESUAI_DMSLI_BARU, R_INDV_ALMT_PERUSH_BARU, R_INDV_ALMT_PERUSH_LAMA, R_INDV_ALMT_TEMPAT_KRJ_BARU, R_INDV_ALMT_BARU, R_INDV_ALMT_LAMA, R_INDV_DESA_KEL_LAMA, R_INDV_DESA_KEL_BARU, R_INDV_GOL_NSBH_LBUS_BARU, R_INDV_GOL_NSBH_LBUS_LAMA, R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU, R_INDV_JNS_ID_BARU, R_INDV_JNS_ID_LAMA, R_INDV_JNS_IDENTITAS_BO_BARU, R_INDV_JNS_KLMN_BARU, R_INDV_JNS_KLMN_LAMA, R_INDV_JNS_KEL_BO, R_INDV_JNS_PKRJN_BARU, R_INDV_JNS_PKRJN_LAMA, R_INDV_JML_SB_DANA_BARU, R_INDV_JML_SB_DANA_LAMA, R_INDV_JML_TGGNG, R_INDV_KAB_BARU, R_INDV_KAB_LAMA, R_INDV_KEC_BARU, R_INDV_KEC_LAMA, R_INDV_KEWARGANEGARAAN_BO_BARU, R_INDV_KODEPOS_BARU, R_INDV_KODEPOS_LAMA, R_INDV_NM_IBU_KNDNG_BARU, R_INDV_NM_IBU_KNDNG_LAMA, R_INDV_NM_LNGKP_BARU, R_INDV_NM_LNGKP_LAMA, R_INDV_NM_PSNGN_BARU, R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU, R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA, R_INDV_NM_SS_IDENTITAS, R_INDV_NM1_NM_ORTU1, R_INDV_NEGARA_BARU, R_INDV_NEGARA_LAMA, R_INDV_NO_IDENTITAS_BO, R_INDV_NO_TLP_SLR_BO, R_INDV_NO_TLP_BARU, R_INDV_NO_TLP_LAMA, R_INDV_NO_TLP_HP_BARU, R_INDV_NO_TLP_HP_LAMA, R_INDV_NO_TLP_TMP_KRJ_BO, R_INDV_NMR_IDENTITAS_BARU, R_INDV_NMR_IDENTITAS_LAMA, R_INDV_NPWP_BARU, R_INDV_NPWP_LAMA, R_INDV_PEKERJAAN_BO, R_INDV_PENDIDIKAN_BARU, R_INDV_PENDIDIKAN_LAMA, R_INDV_PROVINSI_BARU, R_INDV_PROVINSI_LAMA, R_INDV_STATUS_PRKWN_BARU, R_INDV_STATUS_PRKWN_LAMA, R_INDV_STATUS_PERNIKAHAN_BO_BARU, R_INDV_SUMBER_DANA_BARU, R_INDV_SUMBER_DANA_LAMA, R_INDV_SUMBER_DANA_BO_BARU, R_INDV_TGL_LAHIR_BO_BARU, R_INDV_TGL_LHR_PSGN_BARU, R_INDV_TMPT_LHR_BARU, R_INDV_TMPT_LHR_LAMA, R_INDV_TMPT_LHR_BO_BARU, R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU, R_INDV_TGL_LHR_BARU, R_INDV_TGL_LHR_LAMA, R_INDV_WRG_NGR_BARU, R_INDV_NMR_IDNTTS_PSGN_BARU, R_INDV_WRG_NGR_LAMA, R_NINDV_ALMT_PRSHAAN_BARU, R_NINDV_ALMT_PRSHAAN_LAMA, R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU, R_NINDV_ALMT_TMPT_KRJA_BO_BARU, R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU, R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA, R_NINDV_BNTK_BDN_USH_BARU, R_NINDV_BNTK_BDN_USH_LAMA, R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU, R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA, R_NINDV_DS_KLRHN_BARU, R_NINDV_DS_KLRHN_LAMA, R_NINDV_GOL_NSBH_LBUS_BARU, R_NINDV_GOL_NSBH_LBUS_LAMA, R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU, R_NINDV_JNS_IDNTTS_BO_BARU, R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU, R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA, R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU, R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA, R_NINDV_JNSPKRJAAN_PNGRS_BARU, R_NINDV_JMLH_SMBR_DN_BARU, R_NINDV_JMLH_SMBR_DN_LAMA, R_NINDV_KCMTN_BARU, R_NINDV_KCMTN_LAMA, R_NINDV_KCMTN_PNGRS_BARU, R_NINDV_KLRHN_PNGRS_BARU, R_NINDV_KWRGNGRAAN_BARU, R_NINDV_KWRGNGRAAN_LAMA, R_NINDV_KWRGNGRAAN_BO_BARU, R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU, R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA, R_NINDV_KODE_POS_BARU, R_NINDV_KODE_POS_LAMA, R_NINDV_KODE_POS_PNGRS_BARU, R_NINDV_KT_KBPTN_BARU, R_NINDV_KT_KBPTN_LAMA, R_NINDV_KT_PNGRS_PNGGNGJWB_BARU, R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA, R_NINDV_NM_LNGKP_BARU, R_NINDV_NM_LNGKP_LAMA, R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU, R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU, R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA, R_NINDV_NGR_BARU, R_NINDV_NGR_LAMA, R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU, R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA, R_NINDV_NO_AKTA_BARU, R_NINDV_NO_AKTA_LAMA, R_NINDV_NO_HP_PNGRS_BARU, R_NINDV_NO_HP_PNGRS_LAMA, R_NINDV_NO_IDENTITAS_BO_BARU, R_NINDV_NO_TLP_SELULER_BO_BARU, R_NINDV_NO_TLP_KANTOR_BARU, R_NINDV_NO_TLP_KANTOR_LAMA, R_NINDV_NO_TLP_TMP_KERJA_BO_BARU, R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU, R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA, R_NINDV_NOSIUP_NOLEGALITAS_BARU, R_NINDV_NOSIUP_NOLEGALITAS_LAMA, R_NINDV_NPWP_BARU, R_NINDV_NPWP_LAMA, R_NINDV_NPWP_PENGURUS_BARU, R_NINDV_NPWP_PENGURUS_LAMA, R_NINDV_PEKERJAAN_BO_BARU, R_NINDV_PROPINSI_BARU, R_NINDV_PROPINSI_LAMA, R_NINDV_PROVINSI_PENGURUS_BARU, R_NINDV_STATUS_PERNIKAHAN_BO_BARU, R_NINDV_SUMBER_DANA_BARU, R_NINDV_SUMBER_DANA_LAMA, R_NINDV_SUMBER_DANA_BO_BARU, R_NINDV_TANGGAL_LHR_BO_BARU, R_NINDV_TGL_LHR_PENGURUS_BARU, R_NINDV_TGL_LHR_PENGURUS_LAMA, R_NINDV_TEMPAT_LHR_BO_BARU, R_NINDV_TMPT_LHR_PENGURUS_BARU, R_NINDV_TMPT_LHR_PENGURUS_LAMA, R_NINDV_TEMPAT_PENDIRIAN_BARU, R_NINDV_TGL_AKTA_BARU, R_NINDV_TGL_AKTA_LAMA, R_NINDV_TGL_EXPIRED_BO_BARU, R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU, R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA, R_NINDV_HUB_DG_NASABAH_HUB_DG_SISWA, R_NINDV_JNS_KEL_BO, PROCESSED_DATE |

## Data flow

_Diagram omitted._

## Transformations

| Name | Type | Detail |
|---|---|---|
| r_indv_alamat | Mapplet | mapplet 'r_indv_alamat' |
| r_indv_alamat_perusahaan | Mapplet | mapplet 'r_indv_alamat_perusahaan' |
| r_indv_alamat_sesuai_domisili_bo | Mapplet | mapplet 'r_indv_alamat_sesuai_domisili_bo' |
| r_indv_alamat_tempat_kerja_bo | Mapplet | mapplet 'r_indv_alamat_tempat_kerja_bo' |
| Expression | Expression | 161 output expressions |
| r_indv_desa_kelurahan | Mapplet | mapplet 'r_indv_kelurahan' |
| r_indv_gol_nasabah_lbus | Mapplet | mapplet 'r_indv_gol_nasabah_lbus' |
| r_indv_hubungan_nasabah_siswa_nasabah_exa | Mapplet | mapplet 'r_indv_hubungan_nasabah_siswa_nasabah_exa' |
| r_indv_jenis_identitas | Mapplet | mapplet 'r_indv_jenis_identitas' |
| r_indv_jenis_identitas_bo | Mapplet | mapplet 'r_indv_jenis_identitas_bo' |
| r_indv_jenis_kelamin | Mapplet | mapplet 'r_indv_jenis_kelamin' |
| r_indv_jenis_kelamin_bo | Mapplet | mapplet 'r_indv_jenis_kelamin_bo' |
| r_indv_jenis_pekerjaan | Mapplet | mapplet 'r_indv_jenis_pekerjaan' |
| r_indv_jumlah_tanggungan | Mapplet | mapplet 'r_indv_jumlah_tanggungan' |
| r_indv_kabupaten | Mapplet | mapplet 'r_indv_kabupaten' |
| r_indv_kecamatan | Mapplet | mapplet 'r_indv_kecamatan' |
| r_indv_kewarganegaraan_bo | Mapplet | mapplet 'r_indv_kewarganegaraan_bo' |
| r_indv_kodepos | Mapplet | mapplet 'r_indv_kodepos' |
| r_indv_nama_ibu_kandung | Mapplet | mapplet 'r_indv_nama_ibu_kandung' |
| r_indv_nama_lengkap | Mapplet | mapplet 'r_indv_nama_lengkap' |
| r_indv_nama_pasangan | Mapplet | mapplet 'r_indv_nama_pasangan' |
| r_indv_nama_perusahaan_atau_nama_sekolah | Mapplet | mapplet 'r_indv_nama_perusahaan_atau_nama_sekolah' |
| r_indv_jumlah_sumber_dana | Mapplet | mapplet 'r_indv_jumlah_sumber_dana' |
| r_indv_nama_sesuai_identitas | Mapplet | mapplet 'r_indv_nama_sesuai_identitas' |
| r_indv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo | Mapplet | mapplet 'r_indv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo' |
| r_indv_negara | Mapplet | mapplet 'r_indv_negara' |
| r_indv_no_identitas_bo | Mapplet | mapplet 'r_indv_no_identitas_bo' |
| r_indv_no_telp_seluler_bo | Mapplet | mapplet 'r_indv_no_telp_seluler_bo' |
| r_indv_no_tlp | Mapplet | mapplet 'r_indv_no_tlp' |
| r_indv_no_tlp_hp | Mapplet | mapplet 'r_indv_no_tlp_hp' |
| r_indv_no_tlp_tempat_kerja_bo | Mapplet | mapplet 'r_indv_no_tlp_tempat_kerja_bo' |
| r_indv_nomor_identitas | Mapplet | mapplet 'r_indv_nomor_identitas' |
| r_indv_npwp | Mapplet | mapplet 'r_indv_npwp' |
| r_indv_pekerjaan_bo | Mapplet | mapplet 'r_indv_pekerjaan_bo' |
| r_indv_pendidikan | Mapplet | mapplet 'r_indv_pendidikan' |
| r_indv_provinsi | Mapplet | mapplet 'r_indv_provinsi' |
| r_indv_status_perkawinan | Mapplet | mapplet 'r_indv_status_perkawinan' |
| r_indv_status_pernikahan_bo | Mapplet | mapplet 'r_indv_status_pernikahan_bo' |
| r_indv_sumber_dana | Mapplet | mapplet 'r_indv_sumber_dana' |
| r_indv_sumber_dana_bo | Mapplet | mapplet 'r_indv_sumber_dana_bo' |
| r_indv_tanggal_lahir_bo | Mapplet | mapplet 'r_indv_tanggal_lahir_bo' |
| r_indv_tanggal_lahir_pasangan | Mapplet | mapplet 'r_indv_tanggal_lahir_pasangan' |
| r_indv_tempat_lahir | Mapplet | mapplet 'r_indv_tempat_lahir' |
| r_indv_tempat_lahir_bo | Mapplet | mapplet 'r_indv_tempat_lahir_bo' |
| r_indv_tgl_expired_id_yyyymmdd | Mapplet | mapplet 'r_indv_tgl_expired_id_yyyymmdd' |
| r_indv_tgl_lahir | Mapplet | mapplet 'r_indv_tgl_lahir' |
| r_indv_warga_negara | Mapplet | mapplet 'r_indv_warga_negara' |
| r_nindv_alamat_perusahaan | Mapplet | mapplet 'r_nindv_alamat_perusahaan' |
| r_nindv_alamat_sesuai_domisili_bo | Mapplet | mapplet 'r_nindv_alamat_sesuai_domisili_bo' |
| r_nindv_alamat_tempat_kerja_bo | Mapplet | mapplet 'r_nindv_alamat_tempat_kerja_bo' |
| r_nindv_alamatpengurus_alamatpenanggungjawab1 | Mapplet | mapplet 'r_nindv_alamatpengurus_alamatpenanggungjawab1' |
| r_nindv_bentuk_badan_usaha | Mapplet | mapplet 'r_nindv_bentuk_badan_usaha' |
| r_nindv_bidangusaha_jenisaktivitas_jeniskegiatan | Mapplet | mapplet 'r_nindv_bidangusaha_jenisaktivitas_jeniskegiatan' |
| r_indv_nomor_identitas_pasangan | Mapplet | mapplet 'r_indv_nomor_identitas_pasangan' |
| r_nindv_desa_kelurahan | Mapplet | mapplet 'r_nindv_desa_kelurahan' |
| r_nindv_gol_nasabah_lbus | Mapplet | mapplet 'r_nindv_gol_nasabah_lbus' |
| r_nindv_jabatanpengurus_jabatanpenanggungjawab | Mapplet | mapplet 'r_nindv_jabatanpengurus_jabatanpenanggungjawab' |
| r_nindv_jenis_identitas_bo | Mapplet | mapplet 'r_nindv_jenis_identitas_bo' |
| r_nindv_jenis_identitas_pengurus_penanggungjawab | Mapplet | mapplet 'r_nindv_jenis_identitas_pengurus_penanggungjawab' |
| r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab | Mapplet | mapplet 'r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab' |
| r_nindv_jenispekerjaan_pengurus | Mapplet | mapplet 'r_nindv_jenispekerjaan_pengurus' |
| r_nindv_jumlah_sumber_dana | Mapplet | mapplet 'r_nindv_jumlah_sumber_dana' |
| r_nindv_kecamatan | Mapplet | mapplet 'r_nindv_kecamatan' |
| r_nindv_kecamatan_pengurus | Mapplet | mapplet 'r_nindv_kecamatan_pengurus' |
| r_nindv_kelurahan_pengurus | Mapplet | mapplet 'r_nindv_kelurahan_pengurus' |
| r_nindv_kewarganegaraan | Mapplet | mapplet 'r_nindv_kewarganegaraan' |
| r_nindv_kewarganegaraan_bo | Mapplet | mapplet 'r_nindv_kewarganegaraan_bo' |
| r_nindv_kewarganegaraan_pengurus_penanggungjawab | Mapplet | mapplet 'r_nindv_kewarganegaraan_pengurus_penanggungjawab' |
| r_nindv_kode_pos | Mapplet | mapplet 'r_nindv_kode_pos' |
| r_nindv_kode_pos_pengurus | Mapplet | mapplet 'r_nindv_kode_pos_pengurus' |
| r_nindv_kota_kabupaten | Mapplet | mapplet 'r_nindv_kota_kabupaten' |
| r_nindv_kota_pengurus_penanggungjawab | Mapplet | mapplet 'r_nindv_kota_pengurus_penanggungjawab' |
| r_nindv_nama_lengkap | Mapplet | mapplet 'r_nindv_nama_lengkap' |
| r_nindv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo | Mapplet | mapplet 'r_nindv_nama1_nama_orang_tua1_nama_sesuai_identitas_bo' |
| r_nindv_namapengurus_namapenanggungjawab | Mapplet | mapplet 'r_nindv_namapengurus_namapenanggungjawab' |
| r_nindv_negara | Mapplet | mapplet 'r_nindv_negara' |
| r_nindv_negara_pengurus_penanggungjawab | Mapplet | mapplet 'r_nindv_negara_pengurus_penanggungjawab' |
| r_nindv_no_akta | Mapplet | mapplet 'r_nindv_no_akta' |
| r_nindv_no_hp_pengurus | Mapplet | mapplet 'r_nindv_no_hp_pengurus' |
| r_nindv_no_identitas_bo | Mapplet | mapplet 'r_nindv_no_identitas_bo' |
| r_nindv_no_telp_seluler_bo | Mapplet | mapplet 'r_nindv_no_telp_seluler_bo' |
| r_nindv_no_tlp_kantor | Mapplet | mapplet 'r_nindv_no_tlp_kantor' |
| r_nindv_no_tlp_tempat_kerja_bo | Mapplet | mapplet 'r_nindv_no_tlp_tempat_kerja_bo' |
| r_nindv_nomor_identitas_pengurus_penanggungjawab | Mapplet | mapplet 'r_nindv_nomor_identitas_pengurus_penanggungjawab' |
| r_nindv_nosiup_nolegalitas | Mapplet | mapplet 'r_nindv_nosiup_nolegalitas' |
| r_nindv_npwp | Mapplet | mapplet 'r_nindv_npwp' |
| r_nindv_npwp_pengurus | Mapplet | mapplet 'r_nindv_npwp_pengurus' |
| r_nindv_pekerjaan_bo | Mapplet | mapplet 'r_nindv_pekerjaan_bo' |
| r_nindv_propinsi | Mapplet | mapplet 'r_nindv_propinsi' |
| r_nindv_provinsi_pengurus | Mapplet | mapplet 'r_nindv_provinsi_pengurus' |
| r_nindv_status_pernikahan_bo | Mapplet | mapplet 'r_nindv_status_pernikahan_bo' |
| r_nindv_sumber_dana | Mapplet | mapplet 'r_nindv_sumber_dana' |
| r_nindv_sumber_dana_bo | Mapplet | mapplet 'r_nindv_sumber_dana_bo' |
| r_nindv_tanggal_lahir_bo | Mapplet | mapplet 'r_nindv_tanggal_lahir_bo' |
| r_nindv_tanggal_lahir_pengurus_penanggungjawab | Mapplet | mapplet 'r_nindv_tanggal_lahir_pengurus_penanggungjawab' |
| r_nindv_tempat_lahir_bo | Mapplet | mapplet 'r_nindv_tempat_lahir_bo' |
| r_nindv_tempat_lahir_pengurus_penanggungjawab | Mapplet | mapplet 'r_nindv_tempat_lahir_pengurus_penanggungjawab' |
| r_nindv_tempat_pendirian | Mapplet | mapplet 'r_nindv_tempat_pendirian' |
| r_nindv_tgl_akta | Mapplet | mapplet 'r_nindv_tgl_akta' |
| r_nindv_tgl_expired_id_yyyymmdd_bo | Mapplet | mapplet 'r_nindv_tgl_expired_id_yyyymmdd_bo' |
| r_nindv_tglterbitsiup_legalitas | Mapplet | mapplet 'r_nindv_tglterbitsiup_legalitas' |
| r_nindv_hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah | Mapplet | mapplet 'r_nindv_hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah' |
| r_nindv_jenis_kelamin_bo | Mapplet | mapplet 'r_nindv_jenis_kelamin_bo' |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | R_INDV_ALMT_SESUAI_DMSLI_BARU | 'R_INDV_ALMT_SESUAI_DMSLI_BARU' |
| Expression | R_INDV_ALMT_PERUSH_BARU | 'R_INDV_ALMT_PERUSH_BARU' |
| Expression | R_INDV_ALMT_PERUSH_LAMA | 'R_INDV_ALMT_PERUSH_LAMA' |
| Expression | R_INDV_ALMT_TEMPAT_KRJ_BARU | 'R_INDV_ALMT_TEMPAT_KRJ_BARU' |
| Expression | R_INDV_ALMT_BARU | 'R_INDV_ALMT_BARU' |
| Expression | R_INDV_ALMT_LAMA | 'R_INDV_ALMT_LAMA' |
| Expression | R_INDV_DESA_KEL_LAMA | 'R_INDV_DESA_KEL_LAMA' |
| Expression | R_INDV_DESA_KEL_BARU | 'R_INDV_DESA_KEL_BARU' |
| Expression | R_INDV_GOL_NSBH_LBUS_BARU | 'R_INDV_GOL_NSBH_LBUS_BARU' |
| Expression | R_INDV_GOL_NSBH_LBUS_LAMA | 'R_INDV_GOL_NSBH_LBUS_LAMA' |
| Expression | R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU | 'R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU' |
| Expression | R_INDV_JNS_ID_BARU | 'R_INDV_JNS_ID_BARU' |
| Expression | R_INDV_JNS_ID_LAMA | 'R_INDV_JNS_ID_LAMA' |
| Expression | R_INDV_JNS_IDENTITAS_BO_BARU | 'R_INDV_JNS_IDENTITAS_BO_BARU' |
| Expression | R_INDV_JNS_KLMN_BARU | 'R_INDV_JNS_KLMN_BARU' |
| Expression | R_INDV_JNS_KLMN_LAMA | 'R_INDV_JNS_KLMN_LAMA' |
| Expression | R_INDV_JNS_KEL_BO | 'R_INDV_JNS_KEL_BO' |
| Expression | R_INDV_JNS_PKRJN_BARU | 'R_INDV_JNS_PKRJN_BARU' |
| Expression | R_INDV_JNS_PKRJN_LAMA | 'R_INDV_JNS_PKRJN_LAMA' |
| Expression | R_INDV_JML_SB_DANA_BARU | 'R_INDV_JML_SB_DANA_BARU' |
| Expression | R_INDV_JML_SB_DANA_LAMA | 'R_INDV_JML_SB_DANA_LAMA' |
| Expression | R_INDV_JML_TGGNG | 'R_INDV_JML_TGGNG' |
| Expression | R_INDV_KAB_BARU | 'R_INDV_KAB_BARU' |
| Expression | R_INDV_KAB_LAMA | 'R_INDV_KAB_LAMA' |
| Expression | R_INDV_KEC_BARU | 'R_INDV_KEC_BARU' |
| Expression | R_INDV_KEC_LAMA | 'R_INDV_KEC_LAMA' |
| Expression | R_INDV_KEWARGANEGARAAN_BO_BARU | 'R_INDV_KEWARGANEGARAAN_BO_BARU' |
| Expression | R_INDV_KODEPOS_BARU | 'R_INDV_KODEPOS_BARU' |
| Expression | R_INDV_KODEPOS_LAMA | 'R_INDV_KODEPOS_LAMA' |
| Expression | R_INDV_NM_IBU_KNDNG_BARU | 'R_INDV_NM_IBU_KNDNG_BARU' |
| Expression | R_INDV_NM_IBU_KNDNG_LAMA | 'R_INDV_NM_IBU_KNDNG_LAMA' |
| Expression | R_INDV_NM_LNGKP_BARU | 'R_INDV_NM_LNGKP_BARU' |
| Expression | R_INDV_NM_LNGKP_LAMA | 'R_INDV_NM_LNGKP_LAMA' |
| Expression | R_INDV_NM_PSNGN_BARU | 'R_INDV_NM_PSNGN_BARU' |
| Expression | R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU | 'R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU' |
| Expression | R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA | 'R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA' |
| Expression | R_INDV_NM_SS_IDENTITAS | 'R_INDV_NM_SS_IDENTITAS' |
| Expression | R_INDV_NM1_NM_ORTU1 | 'R_INDV_NM1_NM_ORTU1' |
| Expression | R_INDV_NEGARA_BARU | 'R_INDV_NEGARA_BARU' |
| Expression | R_INDV_NEGARA_LAMA | 'R_INDV_NEGARA_LAMA' |
| Expression | R_INDV_NO_IDENTITAS_BO | 'R_INDV_NO_IDENTITAS_BO' |
| Expression | R_INDV_NO_TLP_SLR_BO | 'R_INDV_NO_TLP_SLR_BO' |
| Expression | R_INDV_NO_TLP_BARU | 'R_INDV_NO_TLP_BARU' |
| Expression | R_INDV_NO_TLP_LAMA | 'R_INDV_NO_TLP_LAMA' |
| Expression | R_INDV_NO_TLP_HP_BARU | 'R_INDV_NO_TLP_HP_BARU' |
| Expression | R_INDV_NO_TLP_HP_LAMA | 'R_INDV_NO_TLP_HP_LAMA' |
| Expression | R_INDV_NO_TLP_TMP_KRJ_BO | 'R_INDV_NO_TLP_TMP_KRJ_BO' |
| Expression | R_INDV_NMR_IDENTITAS_BARU | 'R_INDV_NMR_IDENTITAS_BARU' |
| Expression | R_INDV_NMR_IDENTITAS_LAMA | 'R_INDV_NMR_IDENTITAS_LAMA' |
| Expression | R_INDV_NPWP_BARU | 'R_INDV_NPWP_BARU' |
| Expression | R_INDV_NPWP_LAMA | 'R_INDV_NPWP_LAMA' |
| Expression | R_INDV_PEKERJAAN_BO | 'R_INDV_PEKERJAAN_BO' |
| Expression | R_INDV_PENDIDIKAN_BARU | 'R_INDV_PENDIDIKAN_BARU' |
| Expression | R_INDV_PENDIDIKAN_LAMA | 'R_INDV_PENDIDIKAN_LAMA' |
| Expression | R_INDV_PROVINSI_BARU | 'R_INDV_PROVINSI_BARU' |
| Expression | R_INDV_PROVINSI_LAMA | 'R_INDV_PROVINSI_LAMA' |
| Expression | R_INDV_STATUS_PRKWN_BARU | 'R_INDV_STATUS_PRKWN_BARU' |
| Expression | R_INDV_STATUS_PRKWN_LAMA | 'R_INDV_STATUS_PRKWN_LAMA' |
| Expression | R_INDV_STATUS_PERNIKAHAN_BO_BARU | 'R_INDV_STATUS_PERNIKAHAN_BO_BARU' |
| Expression | R_INDV_SUMBER_DANA_BARU | 'R_INDV_SUMBER_DANA_BARU' |
| Expression | R_INDV_SUMBER_DANA_LAMA | 'R_INDV_SUMBER_DANA_LAMA' |
| Expression | R_INDV_SUMBER_DANA_BO_BARU | 'R_INDV_SUMBER_DANA_BO_BARU' |
| Expression | R_INDV_TGL_LAHIR_BO_BARU | 'R_INDV_TGL_LAHIR_BO_BARU' |
| Expression | R_INDV_TGL_LHR_PSGN_BARU | 'R_INDV_TGL_LHR_PSGN_BARU' |
| Expression | R_INDV_TMPT_LHR_BARU | 'R_INDV_TMPT_LHR_BARU' |
| Expression | R_INDV_TMPT_LHR_LAMA | 'R_INDV_TMPT_LHR_LAMA' |
| Expression | R_INDV_TMPT_LHR_BO_BARU | 'R_INDV_TMPT_LHR_BO_BARU' |
| Expression | R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU | 'R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU' |
| Expression | R_INDV_TGL_LHR_BARU | 'R_INDV_TGL_LHR_BARU' |
| Expression | R_INDV_TGL_LHR_LAMA | 'R_INDV_TGL_LHR_LAMA' |
| Expression | R_INDV_WRG_NGR_BARU | 'R_INDV_WRG_NGR_BARU' |
| Expression | R_INDV_NMR_IDNTTS_PSGN_BARU | 'R_INDV_NMR_IDNTTS_PSGN_BARU' |
| Expression | R_INDV_WRG_NGR_LAMA | 'R_INDV_WRG_NGR_LAMA' |
| Expression | R_NINDV_ALMT_PRSHAAN_BARU | 'R_NINDV_ALMT_PRSHAAN_BARU' |
| Expression | R_NINDV_ALMT_PRSHAAN_LAMA | 'R_NINDV_ALMT_PRSHAAN_LAMA' |
| Expression | R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU | 'R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU' |
| Expression | R_NINDV_ALMT_TMPT_KRJA_BO_BARU | 'R_NINDV_ALMT_TMPT_KRJA_BO_BARU' |
| Expression | R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU | 'R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU' |
| Expression | R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA | 'R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA' |
| Expression | R_NINDV_BNTK_BDN_USH_BARU | 'R_NINDV_BNTK_BDN_USH_BARU' |
| Expression | R_NINDV_BNTK_BDN_USH_LAMA | 'R_NINDV_BNTK_BDN_USH_LAMA' |
| Expression | R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU | 'R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU' |
| Expression | R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA | 'R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA' |
| Expression | R_NINDV_DS_KLRHN_BARU | 'R_NINDV_DS_KLRHN_BARU' |
| Expression | R_NINDV_DS_KLRHN_LAMA | 'R_NINDV_DS_KLRHN_LAMA' |
| Expression | R_NINDV_GOL_NSBH_LBUS_BARU | 'R_NINDV_GOL_NSBH_LBUS_BARU' |
| Expression | R_NINDV_GOL_NSBH_LBUS_LAMA | 'R_NINDV_GOL_NSBH_LBUS_LAMA' |
| Expression | R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU | 'R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU' |
| Expression | R_NINDV_JNS_IDNTTS_BO_BARU | 'R_NINDV_JNS_IDNTTS_BO_BARU' |
| Expression | R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU | 'R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU' |
| Expression | R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA | 'R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA' |
| Expression | R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU | 'R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU' |
| Expression | R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA | 'R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA' |
| Expression | R_NINDV_JNSPKRJAAN_PNGRS_BARU | 'R_NINDV_JNSPKRJAAN_PNGRS_BARU' |
| Expression | R_NINDV_JMLH_SMBR_DN_BARU | 'R_NINDV_JMLH_SMBR_DN_BARU' |
| Expression | R_NINDV_JMLH_SMBR_DN_LAMA | 'R_NINDV_JMLH_SMBR_DN_LAMA' |
| Expression | R_NINDV_KCMTN_BARU | 'R_NINDV_KCMTN_BARU' |
| Expression | R_NINDV_KCMTN_LAMA | 'R_NINDV_KCMTN_LAMA' |
| Expression | R_NINDV_KCMTN_PNGRS_BARU | 'R_NINDV_KCMTN_PNGRS_BARU' |
| Expression | R_NINDV_KLRHN_PNGRS_BARU | 'R_NINDV_KLRHN_PNGRS_BARU' |
| Expression | R_NINDV_KWRGNGRAAN_BARU | 'R_NINDV_KWRGNGRAAN_BARU' |
| Expression | R_NINDV_KWRGNGRAAN_LAMA | 'R_NINDV_KWRGNGRAAN_LAMA' |
| Expression | R_NINDV_KWRGNGRAAN_BO_BARU | 'R_NINDV_KWRGNGRAAN_BO_BARU' |
| Expression | R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU | 'R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU' |
| Expression | R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA | 'R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA' |
| Expression | R_NINDV_KODE_POS_BARU | 'R_NINDV_KODE_POS_BARU' |
| Expression | R_NINDV_KODE_POS_LAMA | 'R_NINDV_KODE_POS_LAMA' |
| Expression | R_NINDV_KODE_POS_PNGRS_BARU | 'R_NINDV_KODE_POS_PNGRS_BARU' |
| Expression | R_NINDV_KT_KBPTN_BARU | 'R_NINDV_KT_KBPTN_BARU' |
| Expression | R_NINDV_KT_KBPTN_LAMA | 'R_NINDV_KT_KBPTN_LAMA' |
| Expression | R_NINDV_KT_PNGRS_PNGGNGJWB_BARU | 'R_NINDV_KT_PNGRS_PNGGNGJWB_BARU' |
| Expression | R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA | 'R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA' |
| Expression | R_NINDV_NM_LNGKP_BARU | 'R_NINDV_NM_LNGKP_BARU' |
| Expression | R_NINDV_NM_LNGKP_LAMA | 'R_NINDV_NM_LNGKP_LAMA' |
| Expression | R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU | 'R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU' |
| Expression | R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU | 'R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU' |
| Expression | R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA | 'R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA' |
| Expression | R_NINDV_NGR_BARU | 'R_NINDV_NGR_BARU' |
| Expression | R_NINDV_NGR_LAMA | 'R_NINDV_NGR_LAMA' |
| Expression | R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU | 'R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU' |
| Expression | R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA | 'R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA' |
| Expression | R_NINDV_NO_AKTA_BARU | 'R_NINDV_NO_AKTA_BARU' |
| Expression | R_NINDV_NO_AKTA_LAMA | 'R_NINDV_NO_AKTA_LAMA' |
| Expression | R_NINDV_NO_HP_PNGRS_BARU | 'R_NINDV_NO_HP_PNGRS_BARU' |
| Expression | R_NINDV_NO_HP_PNGRS_LAMA | 'R_NINDV_NO_HP_PNGRS_LAMA' |
| Expression | R_NINDV_NO_IDENTITAS_BO_BARU | 'R_NINDV_NO_IDENTITAS_BO_BARU' |
| Expression | R_NINDV_NO_TLP_SELULER_BO_BARU | 'R_NINDV_NO_TLP_SELULER_BO_BARU' |
| Expression | R_NINDV_NO_TLP_KANTOR_BARU | 'R_NINDV_NO_TLP_KANTOR_BARU' |
| Expression | R_NINDV_NO_TLP_KANTOR_LAMA | 'R_NINDV_NO_TLP_KANTOR_LAMA' |
| Expression | R_NINDV_NO_TLP_TMP_KERJA_BO_BARU | 'R_NINDV_NO_TLP_TMP_KERJA_BO_BARU' |
| Expression | R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU | 'R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU' |
| Expression | R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA | 'R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA' |
| Expression | R_NINDV_NOSIUP_NOLEGALITAS_BARU | 'R_NINDV_NOSIUP_NOLEGALITAS_BARU' |
| Expression | R_NINDV_NOSIUP_NOLEGALITAS_LAMA | 'R_NINDV_NOSIUP_NOLEGALITAS_LAMA' |
| Expression | R_NINDV_NPWP_BARU | 'R_NINDV_NPWP_BARU' |
| Expression | R_NINDV_NPWP_LAMA | 'R_NINDV_NPWP_LAMA' |
| Expression | R_NINDV_NPWP_PENGURUS_BARU | 'R_NINDV_NPWP_PENGURUS_BARU' |
| Expression | R_NINDV_NPWP_PENGURUS_LAMA | 'R_NINDV_NPWP_PENGURUS_LAMA' |
| Expression | R_NINDV_PEKERJAAN_BO_BARU | 'R_NINDV_PEKERJAAN_BO_BARU' |
| Expression | R_NINDV_PROPINSI_BARU | 'R_NINDV_PROPINSI_BARU' |
| Expression | R_NINDV_PROPINSI_LAMA | 'R_NINDV_PROPINSI_LAMA' |
| Expression | R_NINDV_PROVINSI_PENGURUS_BARU | 'R_NINDV_PROVINSI_PENGURUS_BARU' |
| Expression | R_NINDV_STATUS_PERNIKAHAN_BO_BARU | 'R_NINDV_STATUS_PERNIKAHAN_BO_BARU' |
| Expression | R_NINDV_SUMBER_DANA_BARU | 'R_NINDV_SUMBER_DANA_BARU' |
| Expression | R_NINDV_SUMBER_DANA_LAMA | 'R_NINDV_SUMBER_DANA_LAMA' |
| Expression | R_NINDV_SUMBER_DANA_BO_BARU | 'R_NINDV_SUMBER_DANA_BO_BARU' |
| Expression | R_NINDV_TANGGAL_LHR_BO_BARU | 'R_NINDV_TANGGAL_LHR_BO_BARU' |
| Expression | R_NINDV_TGL_LHR_PENGURUS_BARU | 'R_NINDV_TGL_LHR_PENGURUS_BARU' |
| Expression | R_NINDV_TGL_LHR_PENGURUS_LAMA | 'R_NINDV_TGL_LHR_PENGURUS_LAMA' |
| Expression | R_NINDV_TEMPAT_LHR_BO_BARU | 'R_NINDV_TEMPAT_LHR_BO_BARU' |
| Expression | R_NINDV_TMPT_LHR_PENGURUS_BARU | 'R_NINDV_TMPT_LHR_PENGURUS_BARU' |
| Expression | R_NINDV_TMPT_LHR_PENGURUS_LAMA | 'R_NINDV_TMPT_LHR_PENGURUS_LAMA' |
| Expression | R_NINDV_TEMPAT_PENDIRIAN_BARU | 'R_NINDV_TEMPAT_PENDIRIAN_BARU' |
| Expression | R_NINDV_TGL_AKTA_BARU | 'R_NINDV_TGL_AKTA_BARU' |
| Expression | R_NINDV_TGL_AKTA_LAMA | 'R_NINDV_TGL_AKTA_LAMA' |
| Expression | R_NINDV_TGL_EXPIRED_BO_BARU | 'R_NINDV_TGL_EXPIRED_BO_BARU' |
| Expression | R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU | 'R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU' |
| Expression | R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA | 'R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA' |
| Expression | R_NINDV_HUB_DG_NASABAH_HUB_DG_SISWA | 'R_NINDV_HUB_DG_NASABAH_HUB_DG_SISWA' |
| Expression | R_NINDV_JNS_KEL_BO | 'R_NINDV_JNS_KEL_BO' |
| Expression | PROCESSED_DATE | 'SYSTIMESTAMP()' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| CIF | (from mapplet input ports) |  |
| KODE_CABANG | (from mapplet input ports) |  |
| R_INDV_ALMT_SESUAI_DMSLI_BARU | (from mapplet input ports) | Expression.R_INDV_ALMT_SESUAI_DMSLI_BARU = R_INDV_ALMT_SESUAI_DMSLI_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNULL(Alamat_Sesuai_Domisili_BO) = 0 AND LENGTH(LTRIM(RTRIM(Alamat_Sesuai_Domisili_BO))) >= 3, 'TRUE', 'FALSE' ), 'OTHE... |
| R_INDV_ALMT_PERUSH_BARU | (from mapplet input ports) | Expression.R_INDV_ALMT_PERUSH_BARU = R_INDV_ALMT_PERUSH_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'EMPLOYED' AND UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'SELF-EMPLOYED' AND ISNULL(Alamat_Perusahaan) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_alamat_perusahaan |
| R_INDV_ALMT_PERUSH_LAMA | (from mapplet input ports) | Expression.R_INDV_ALMT_PERUSH_LAMA = R_INDV_ALMT_PERUSH_LAMA; Expression.Output_lama = IIF( Tipe_Nasabah = 'R', IIF( UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'EMPLOYED' AND UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'SELF-EMPLOYED' AND ISNULL(Alamat_Perusahaan) = 0 , 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_alamat_perusahaan |
| R_INDV_ALMT_TEMPAT_KRJ_BARU | (from mapplet input ports) | Expression.R_INDV_ALMT_TEMPAT_KRJ_BARU = R_INDV_ALMT_TEMPAT_KRJ_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( (UPPER(STATUS_PEKERJAAN) = 'PELAJAR/MAHASISWA' OR UPPER(STATUS_PEKERJAAN) = 'IBU RUMAH TANGGA' OR UPPER(STATUS_PEKERJAAN) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNULL(Alamat_Tempat_Kerja_Bo) = 0 AND ISNULL(LTRIM(RTRIM(Alamat_Tempat_Kerja_Bo))) =0, 'TRUE', 'FALSE' ), 'OTHERS' ); map... |
| R_INDV_ALMT_BARU | (from mapplet input ports) | Expression.R_INDV_ALMT_BARU = R_INDV_ALMT_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(alamat) = 0 AND LENGTH(alamat) >= 3 AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(alamat))), '^ALAMAT.*') AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(alamat))), '^PT.*') , 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_alamat |
| R_INDV_ALMT_LAMA | (from mapplet input ports) | Expression.R_INDV_ALMT_LAMA = R_INDV_ALMT_LAMA; Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(alamat) = 0 AND LENGTH(alamat) > 3, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_alamat |
| R_INDV_DESA_KEL_LAMA | (from mapplet input ports) | Expression.R_INDV_DESA_KEL_LAMA = R_INDV_DESA_KEL_LAMA; Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Desa_Kelurahan) = 0 AND LENGTH(LTRIM(RTRIM(Desa_Kelurahan))) > 2, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_kelurahan |
| R_INDV_DESA_KEL_BARU | (from mapplet input ports) | Expression.R_INDV_DESA_KEL_BARU = R_INDV_DESA_KEL_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Desa_Kelurahan) = 1 OR LENGTH(LTRIM(RTRIM(Desa_Kelurahan))) < 2 OR UPPER(LTRIM(RTRIM(Desa_Kelurahan))) = 'KELURAHAN' OR REG_MATCH(UPPER(Desa_Kelurahan),'^[A-Za-z ]+$') = 0, 'FALSE', 'TRUE' ), 'OTHERS' ); mapplet:r_indv_kelurahan |
| R_INDV_GOL_NSBH_LBUS_BARU | (from mapplet input ports) | Expression.R_INDV_GOL_NSBH_LBUS_BARU = R_INDV_GOL_NSBH_LBUS_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(GOL_NASABAH_LBUS) = 0 AND IN(UPPER(ltrim(rtrim(GOL_NASABAH_LBUS))),'PERSEORANGAN', 'BUKAN PENDUDUK (NON RESIDEN)-PERSEORANGAN') , 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_gol_nasabah_lbus |
| R_INDV_GOL_NSBH_LBUS_LAMA | (from mapplet input ports) | Expression.R_INDV_GOL_NSBH_LBUS_LAMA = R_INDV_GOL_NSBH_LBUS_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(GOL_NASABAH_LBUS) = 0 AND IN(UPPER(LTRIM(RTRIM(GOL_NASABAH_LBUS))), 'PERSEORANGAN', 'BUKAN PENDUDUK (NON RESIDEN)-PERSEORANGAN'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_gol_nasabah_lbus |
| R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU | (from mapplet input ports) | Expression.R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU = R_INDV_HUB_NSBH_SISWA_NSBH_EXA_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) AND ISNULL(HUBUNGAN_NASABAH_SISWA_EXA) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_hubungan_nasabah_siswa_nas... |
| R_INDV_JNS_ID_BARU | (from mapplet input ports) | Expression.R_INDV_JNS_ID_BARU = R_INDV_JNS_ID_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(Jenis_Identitas) = 0 AND INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ( (UPPER(LTRIM(RTRIM(Warga_Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'KTP') OR (UPPER(LTRIM(RTRIM(Warga_Negara))) <> 'ID' AND UPPER(LTRIM(RTRIM(Jenis_Identitas))... |
| R_INDV_JNS_ID_LAMA | (from mapplet input ports) | Expression.R_INDV_JNS_ID_LAMA = R_INDV_JNS_ID_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Identitas) = 0 AND ( ( UPPER(LTRIM(RTRIM(Warga_Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'KTP' ) OR ( UPPER(LTRIM(RTRIM(Warga_Negara))) <> 'ID' AND UPPER(LTRIM(RTRIM(Jenis_Ide... |
| R_INDV_JNS_IDENTITAS_BO_BARU | (from mapplet input ports) | Expression.R_INDV_JNS_IDENTITAS_BO_BARU = R_INDV_JNS_IDENTITAS_BO_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) AND ISNULL(Jenis_Identitas_BO) = 0 AND ( UPPER(Jenis_Identitas_BO) = 'KTP' OR UPPER(Jenis_Identitas_BO) = 'PASSPORT' ), 'TRUE', 'F... |
| R_INDV_JNS_KLMN_BARU | (from mapplet input ports) | Expression.R_INDV_JNS_KLMN_BARU = R_INDV_JNS_KLMN_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(jenis_identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Kelamin) = 0 AND REG_MATCH(LTRIM(RTRIM(UPPER(nomor_identitas))), '^[0-9]+$') AND IN(UPPER(LTRIM(RTRIM(JENIS_KELAMIN))),'MALE','FEMALE') AND ( UPPER(LTRIM(RTRIM(jenis_identitas))) <> 'KTP' OR ( U... |
| R_INDV_JNS_KLMN_LAMA | (from mapplet input ports) | Expression.R_INDV_JNS_KLMN_LAMA = R_INDV_JNS_KLMN_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Kelamin) = 0 AND ( UPPER(Jenis_Kelamin) = 'MALE' OR UPPER(Jenis_Kelamin) = 'FEMALE' ), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_jenis_kelamin |
| R_INDV_JNS_KEL_BO | (from mapplet input ports) | Expression.R_INDV_JNS_KEL_BO = R_INDV_JNS_KEL_BO; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( (UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNULL(Jenis_Kelamin_BO) = 0 AND ( UPPER(LTRIM(RTRIM(Jenis_Kelamin_BO))) = 'MALE' OR UPPER(LTRIM(RTRIM(Jenis_Kelamin_BO))) = 'FEMALE' ), 'TRUE', ... |
| R_INDV_JNS_PKRJN_BARU | (from mapplet input ports) | Expression.R_INDV_JNS_PKRJN_BARU = R_INDV_JNS_PKRJN_BARU; Expression.Output = IIF ( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R' , IIF ( INSTR( UPPER(LTRIM(RTRIM(Jenis_Identitas))) , 'NOMOR INDU')=0 AND ISNULL(Jenis_Pekerjaan) = 0 AND UPPER(LTRIM(RTRIM(Jenis_Pekerjaan))) <> 'LAINNYA' , 'TRUE', 'FALSE') , 'OTHERS'); mapplet:r_indv_jenis_pekerjaan |
| R_INDV_JNS_PKRJN_LAMA | (from mapplet input ports) | Expression.R_INDV_JNS_PKRJN_LAMA = R_INDV_JNS_PKRJN_LAMA; Expression.Output_lama = IIF ( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Pekerjaan)=0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_jenis_pekerjaan |
| R_INDV_JML_SB_DANA_BARU | (from mapplet input ports) | Expression.R_INDV_JML_SB_DANA_BARU = R_INDV_JML_SB_DANA_BARU; Expression.Output = IIF ( -- selain CIF anak UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R' , IIF ( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jumlah_Sumber_Dana) = 0 , 'TRUE' , 'FALSE') , 'OTHERS'); mapplet:r_indv_jumlah_sumber_dana |
| R_INDV_JML_SB_DANA_LAMA | (from mapplet input ports) | Expression.R_INDV_JML_SB_DANA_LAMA = R_INDV_JML_SB_DANA_LAMA; Expression.Output_lama = IIF ( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF ( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jumlah_Sumber_Dana) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_jumlah_sumber_dana |
| R_INDV_JML_TGGNG | LKP:HIST_LOAN.AMOUNT | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED' AND AMOUNT > 0 AND ISNULL(AMOUNT) = 0 AND ISNULL(Jumlah_Tanggungan) = 0 AND REG_MATCH(UPPER(LTRIM(RTRIM(Jumlah_Tanggungan))), '^[0-9]+$') , 'TRUE', 'FALSE' ), 'OTHERS' ); LOOKUP Lookup_HIST_LOAN [HIST_LOAN] on CI... |
| R_INDV_KAB_BARU | (from mapplet input ports) | Expression.R_INDV_KAB_BARU = R_INDV_KAB_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kabupaten) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Negara) = 0 AND ( -- Luar Indonesia ( UPPER(Negara) <> 'ID' AND Kabupaten = '9999' AND Provinsi = '9999' ) OR -- Indonesia ( UPPER(Negara) = 'ID' AND Kabupaten <> '9999' AND Provinsi <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_ka... |
| R_INDV_KAB_LAMA | (from mapplet input ports) | Expression.R_INDV_KAB_LAMA = R_INDV_KAB_LAMA; Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kabupaten) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Negara) = 0 AND ( -- Luar Indonesia ( UPPER(Negara) <> 'ID' AND Kabupaten = '9999' AND Provinsi = '9999' ) OR -- Indonesia ( UPPER(Negara) = 'ID' AND Kabupaten <> '9999' AND Provinsi <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_in... |
| R_INDV_KEC_BARU | (from mapplet input ports) | Expression.R_INDV_KEC_BARU = R_INDV_KEC_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kecamatan) = 0 AND LENGTH(LTRIM(RTRIM(Kecamatan))) > 2 AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'KECAMATAN' AND REG_MATCH(LTRIM(RTRIM(UPPER(Kecamatan))),'^[a-zA-Z ]+$'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_kecamatan |
| R_INDV_KEC_LAMA | (from mapplet input ports) | Expression.R_INDV_KEC_LAMA = R_INDV_KEC_LAMA; Expression.Output_lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kecamatan) = 0 AND LENGTH(LTRIM(RTRIM(Kecamatan))) > 2, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_kecamatan |
| R_INDV_KEWARGANEGARAAN_BO_BARU | (from mapplet input ports) | Expression.R_INDV_KEWARGANEGARAAN_BO_BARU = R_INDV_KEWARGANEGARAAN_BO_BARU; Expression.Output = IIF (Tipe_Nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNULL(Kewarganegaraan_BO) = 0 AND ISNULL(Jenis_Pekerjaan) = 0 AND ( ( UPPER(LTRIM(RTRIM(Kewarganegaraan_BO))) <> 'ID'... |
| R_INDV_KODEPOS_BARU | (from mapplet input ports) | Expression.R_INDV_KODEPOS_BARU = R_INDV_KODEPOS_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kodepos) = 0 AND LENGTH(Kodepos) = 5 AND REG_MATCH(Kodepos, '^[0-9]{5}$') AND NOT REG_MATCH(Kodepos, '^(.)\1{4}$'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_kodepos |
| R_INDV_KODEPOS_LAMA | (from mapplet input ports) | Expression.R_INDV_KODEPOS_LAMA = R_INDV_KODEPOS_LAMA; Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kodepos) = 0 AND LENGTH(Kodepos) = 5 AND REG_MATCH(Kodepos, '^[0-9]{5}$') AND NOT REG_MATCH(Kodepos, '^(.)\1{4}$'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_kodepos |
| R_INDV_NM_IBU_KNDNG_BARU | (from mapplet input ports) | Expression.R_INDV_NM_IBU_KNDNG_BARU = R_INDV_NM_IBU_KNDNG_BARU; Expression.output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(UPPER(LTRIM(RTRIM(nama_ibu_kandung)))) = 0 AND LENGTH(UPPER(LTRIM(RTRIM(nama_ibu_kandung)))) > 3 AND NOT IN( UPPER(LTRIM(RTRIM(nama_ibu_kandung))), 'IBU','MAMA','MAMI','MAMAH','BUNDA','UMI','UMMU', 'FULAN','FULANAH','SITI HAWA','EMAK','AN','NA', 'KTP','TANTE','AA','AAA','AAAAAA'... |
| R_INDV_NM_IBU_KNDNG_LAMA | (from mapplet input ports) | Expression.R_INDV_NM_IBU_KNDNG_LAMA = R_INDV_NM_IBU_KNDNG_LAMA; Expression.output_lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(nama_ibu_kandung) = 0 AND LENGTH(LTRIM(RTRIM(nama_ibu_kandung))) >= 3 AND NOT IN( UPPER(LTRIM(RTRIM(nama_ibu_kandung))), 'IBU','MAMA','MAMI','MAMAH','BUNDA','UMI','UMMU', 'FULAN','FULANAH','SITI HAWA','EMAK','AN','NA', 'KTP' ) AND UPPER(LTRIM(RTRIM(nama_ibu_kandung))) <> UP... |
| R_INDV_NM_LNGKP_BARU | (from mapplet input ports) | Expression.R_INDV_NM_LNGKP_BARU = R_INDV_NM_LNGKP_BARU; Expression.output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(nama_lengkap) = 0 AND LENGTH(LTRIM(RTRIM(nama_lengkap))) >= 3 AND REG_MATCH(UPPER(nama_lengkap), '^[A-Za-z ]+$') AND UPPER(LTRIM(RTRIM(nama_lengkap))) <> UPPER(LTRIM(RTRIM(nama_ibu_kandung))) AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), '^CIF\s+.*') AND UPPE... |
| R_INDV_NM_LNGKP_LAMA | (from mapplet input ports) | Expression.R_INDV_NM_LNGKP_LAMA = R_INDV_NM_LNGKP_LAMA; Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(nama_lengkap) = 0 AND LENGTH(LTRIM(RTRIM(nama_lengkap))) >= 3 AND REG_MATCH(UPPER(nama_lengkap), '^[A-Za-z ]+$') AND UPPER(LTRIM(RTRIM(nama_lengkap))) <> UPPER(LTRIM(RTRIM(nama_ibu_kandung))) AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), '^CIF\s+.*') AND... |
| R_INDV_NM_PSNGN_BARU | LKP:HIST_LOAN.AMOUNT | Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED' AND ISNULL(AMOUNT) = 0 AND AMOUNT>0 AND ISNULL(Nama_Pasangan) = 0 AND LENGTH(LTRIM(RTRIM(Nama_Pasangan))) > 0 AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> UPPER(LTRIM(RTRIM(Nama_Identitas))) AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> UPP... |
| R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU | (from mapplet input ports) | Expression.R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU = R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'EMPLOYED' AND UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'SELF-EMPLOYED' OR ( ISNULL(Nama_Perusahaan_1) = 0 AND LENGTH(LTRIM(RTRIM(Nama_Perusahaan_1))) >= 3 AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'NA' AND UPPER(LTRIM(... |
| R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA | (from mapplet input ports) | Expression.R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA = R_INDV_NM_PRSHAAN_ATAU_NM_SKLH_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( IN(UPPER(LTRIM(RTRIM(Status_Pekerjaan))), 'EMPLOYED', 'SELF EMPLOYED') AND ISNULL(Nama_Perusahaan_1) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_nama_perusahaan_atau_nama_sekolah |
| R_INDV_NM_SS_IDENTITAS | (from mapplet input ports) | Expression.R_INDV_NM_SS_IDENTITAS = R_INDV_NM_SS_IDENTITAS; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Nama_Identitas) = 0 AND NOT IN( UPPER(Nama_Identitas), 'CIF GANDA', 'CIFGANDA', 'CIF TIDAK DIGUNAKAN' )=1, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_nama_sesuai_identitas |
| R_INDV_NM1_NM_ORTU1 | (from mapplet input ports) | Expression.R_INDV_NM1_NM_ORTU1 = R_INDV_NM1_NM_ORTU1; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNULL(Nama_Identitas) = 0 AND LENGTH(LTRIM(RTRIM(Nama_Identitas))) >= 3 AND REG_MATCH(UPPER(Nama_Identitas), '^[A-Za-z ]+$') AND UPPER(Nama... |
| R_INDV_NEGARA_BARU | (from mapplet input ports) | Expression.R_INDV_NEGARA_BARU = R_INDV_NEGARA_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Negara) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ( -- Luar Indonesia ( UPPER(Negara )<> 'ID' AND Provinsi = '9999' AND Kabupaten = '9999' ) OR -- Indonesia ( UPPER(Negara ) = 'ID' AND Provinsi <> '9999' AND Kabupaten <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_... |
| R_INDV_NEGARA_LAMA | (from mapplet input ports) | Expression.R_INDV_NEGARA_LAMA = R_INDV_NEGARA_LAMA; Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Negara) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ( -- Luar Indonesia ( UPPER(Negara ) <> 'ID' AND Provinsi = '9999' AND Kabupaten = '9999' ) OR -- Indonesia ( UPPER(Negara ) = 'ID' AND Provinsi <> '9999' AND Kabupaten <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTHERS' ); mapp... |
| R_INDV_NO_IDENTITAS_BO | (from mapplet input ports) | Expression.R_INDV_NO_IDENTITAS_BO = R_INDV_NO_IDENTITAS_BO; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( IN(UPPER(LTRIM(RTRIM(Jenis_Pekerjaan))), 'PELAJAR/MAHASISWA', 'IBU RUMAH TANGGA', 'ORANG TANPA PEKERJAAN') AND ISNULL(No_Identitas_Bo) = 0 AND REG_MATCH(UPPER(No_Identitas_Bo), '^[A-Za-z0-9]+$') AND NOT ( INSTR(No_Identitas_Bo,'9999') > 0 OR INSTR(No_Identitas_Bo,'000000000000000') > 0 OR ... |
| R_INDV_NO_TLP_SLR_BO | (from mapplet input ports) | Expression.R_INDV_NO_TLP_SLR_BO = R_INDV_NO_TLP_SLR_BO; Expression.Output = IIF( Tipe_nasabah = 'R', IIF(( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNULL(NO_TELP_SELULER_BO) = 0 AND LENGTH(ltrim(rtrim(NO_TELP_SELULER_BO))) > 0 AND REG_MATCH(ltrim(rtrim(NO_TELP_SELULER_BO)), '^[0-9]+$')... |
| R_INDV_NO_TLP_BARU | (from mapplet input ports) | Expression.R_INDV_NO_TLP_BARU = R_INDV_NO_TLP_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(No_telp_1) = 0 AND LENGTH(No_telp_1) >= 6 AND REG_MATCH(No_telp_1, '^[0-9]+$') AND INSTR(No_telp_1 ,'000000') = 0 AND INSTR(No_telp_1 ,'111111') = 0 AND INSTR(No_telp_1 ,'222222') = 0 AND INSTR(No_telp_1 ... |
| R_INDV_NO_TLP_LAMA | (from mapplet input ports) | Expression.R_INDV_NO_TLP_LAMA = R_INDV_NO_TLP_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(No_telp_1) = 0 AND LENGTH(No_telp_1) >= 6 AND REG_MATCH(No_telp_1, '^[0-9]+$') AND INSTR(No_telp_1 ,'000000') = 0 AND INSTR(No_telp_1 ,'111111') = 0 AND INSTR(No_telp_1 ,'222222') = 0 AND INSTR(No_te... |
| R_INDV_NO_TLP_HP_BARU | (from mapplet input ports) | Expression.R_INDV_NO_TLP_HP_BARU = R_INDV_NO_TLP_HP_BARU; Expression.Output = IIF ( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(no_tlp_hp) = 0 AND LENGTH(no_tlp_hp) >= 10 AND REG_MATCH(no_tlp_hp, '^(62)[0-9]+$') AND NOT REG_MATCH(ltrim(rtrim(no_tlp_hp)), '.*(\d)\1{4,}.*') --AND ( -- INSTR(no_tlp_hp,'000000')>0 OR -- INSTR(n... |
| R_INDV_NO_TLP_HP_LAMA | (from mapplet input ports) | Expression.R_INDV_NO_TLP_HP_LAMA = R_INDV_NO_TLP_HP_LAMA; Expression.Output_Lama = IIF ( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(no_tlp_hp) = 0 AND LENGTH(no_tlp_hp) >= 10 AND REG_MATCH(no_tlp_hp, '^(62)[0-9]+$') AND INSTR(no_tlp_hp,'000000') = 0 AND INSTR(no_tlp_hp,'111111') = 0 AND INSTR(no_tlp_hp,'222222') = 0 AND IN... |
| R_INDV_NO_TLP_TMP_KRJ_BO | (from mapplet input ports) | Expression.R_INDV_NO_TLP_TMP_KRJ_BO = R_INDV_NO_TLP_TMP_KRJ_BO; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( (UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNULL(No_Tlp_Tempat_Kerja_BO) = 0 AND LENGTH(ltrim(rtrim(No_Tlp_Tempat_Kerja_BO))) > 0 AND REG_MATCH(ltrim(rtrim(No_Tlp_Tempat_Ker... |
| R_INDV_NMR_IDENTITAS_BARU | (from mapplet input ports) | Expression.R_INDV_NMR_IDENTITAS_BARU = R_INDV_NMR_IDENTITAS_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Nomor_Identitas) = 0 AND NOT ( INSTR(Nomor_Identitas,'9999') > 0 OR INSTR(Nomor_Identitas,'000000000000000') > 0 OR INSTR(Nomor_Identitas,'12345') > 0 OR INSTR(Nomor_Identitas,'22222') > 0 O... |
| R_INDV_NMR_IDENTITAS_LAMA | (from mapplet input ports) | Expression.R_INDV_NMR_IDENTITAS_LAMA = R_INDV_NMR_IDENTITAS_LAMA; Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ( ( UPPER(LTRIM(RTRIM(Jenis_identitas))) != 'KTP' AND ISNULL(Nomor_Identitas) = 0 ) OR ( UPPER(LTRIM(RTRIM(Jenis_identitas))) = 'KTP' AND ISNULL(Nomor_Identitas) = 0 AND LENGTH(Nomor_Identitas... |
| R_INDV_NPWP_BARU | LKP:HIST_LOAN.AMOUNT | Expression.output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND Amount > 50000000 AND ISNULL(NPWP) = 0 AND LENGTH(LTRIM(RTRIM(NPWP))) > 0 AND REG_MATCH(NPWP, '^[0-9]{15,16}$') AND NOT REG_MATCH(NPWP, '.*([0-9])\1{8}.*') AND NOT REG_MATCH(NPWP, '.*([0-9])\1{5}.*') AND NOT REG_MATCH(NPWP, '^(123123\\|0000000).*') AND NOT REG_MAT... |
| R_INDV_NPWP_LAMA | LKP:HIST_LOAN.AMOUNT | Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND Amount > 50000000 AND -- tidak kosong ISNULL(NPWP) =0 AND LENGTH(LTRIM(RTRIM(NPWP))) > 0 -- hanya angka 15 atau 16 digit AND REG_MATCH(NPWP, '^[0-9]{15,16}$') -- tidak berisi angka berulang 9x AND NOT REG_MATCH(NPWP, '.*([0-9])\1{8}.*') -- tidak berisi angka... |
| R_INDV_PEKERJAAN_BO | (from mapplet input ports) | Expression.R_INDV_PEKERJAAN_BO = R_INDV_PEKERJAAN_BO; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( IN( UPPER(LTRIM(RTRIM(Jenis_Pekerjaan))), 'PELAJAR/MAHASISWA', 'IBU RUMAH TANGGA', 'ORANG TANPA PEKERJAAN' ) AND ISNULL(Pekerjaan_BO) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_pekerjaan_bo |
| R_INDV_PENDIDIKAN_BARU | (from mapplet input ports) | Expression.R_INDV_PENDIDIKAN_BARU = R_INDV_PENDIDIKAN_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( ISNULL(Pendidikan) = 0 AND LENGTH(LTRIM(RTRIM(Pendidikan))) > 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_pendidikan |
| R_INDV_PENDIDIKAN_LAMA | (from mapplet input ports) | Expression.R_INDV_PENDIDIKAN_LAMA = R_INDV_PENDIDIKAN_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(Pendidikan) = 0 AND LENGTH(LTRIM(RTRIM(Pendidikan))) > 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_pendidikan |
| R_INDV_PROVINSI_BARU | (from mapplet input ports) | Expression.R_INDV_PROVINSI_BARU = R_INDV_PROVINSI_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ISNULL(Negara) = 0 AND ( -- Jika Negara bukan ID → harus 9999 ( UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND Provinsi = '9999' AND Kabupaten = '9999' ) OR -- Jika Negara ID → tidak boleh 9999 ( UPPER(LTRIM(RTRIM(Negara))) = 'ID' AND Provinsi <> '99... |
| R_INDV_PROVINSI_LAMA | (from mapplet input ports) | Expression.R_INDV_PROVINSI_LAMA = R_INDV_PROVINSI_LAMA; Expression.Output_Lama = IIF( Tipe_Nasabah = 'R', IIF( ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ISNULL(Negara) = 0 AND ( ( UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND Provinsi = '9999' AND Kabupaten = '9999' ) OR ( UPPER(LTRIM(RTRIM(Negara))) = 'ID' AND Provinsi <> '9999' AND Kabupaten <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTHERS' ); mappl... |
| R_INDV_STATUS_PRKWN_BARU | (from mapplet input ports) | Expression1.out_jenis_identitas = UPPER(jenis_identitas); Expression1.Tgl_Lahir = Tgl_Lahir; mapplet:r_indv_status_perkawinan |
| R_INDV_STATUS_PRKWN_LAMA | (from mapplet input ports) | Expression1.out_tipe_nasabah = UPPER(tipe_nasabah); Expression1.out_jenis_identitas = UPPER(jenis_identitas); mapplet:r_indv_status_perkawinan |
| R_INDV_STATUS_PERNIKAHAN_BO_BARU | (from mapplet input ports) | Expression.R_INDV_STATUS_PERNIKAHAN_BO_BARU = R_INDV_STATUS_PERNIKAHAN_BO_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( (UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNULL(Status_Pernikahan_BO) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_status_pernikahan_bo |
| R_INDV_SUMBER_DANA_BARU | (from mapplet input ports) | Expression.R_INDV_SUMBER_DANA_BARU = R_INDV_SUMBER_DANA_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Sumber_Dana) = 0 AND UPPER(LTRIM(RTRIM(Sumber_Dana))) <> 'LAINNYA', 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_sumber_dana |
| R_INDV_SUMBER_DANA_LAMA | (from mapplet input ports) | Expression.R_INDV_SUMBER_DANA_LAMA = R_INDV_SUMBER_DANA_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Sumber_Dana) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_sumber_dana |
| R_INDV_SUMBER_DANA_BO_BARU | (from mapplet input ports) | Expression.R_INDV_SUMBER_DANA_BO_BARU = R_INDV_SUMBER_DANA_BO_BARU; Expression.Output = IIF (Tipe_Nasabah = 'R', IIF( (UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNULL(Sumber_Dana_BO) = 0 AND ISNULL(Jenis_Pekerjaan) = 0 , 'TRUE' , 'FALSE') , 'OTHERS'); mapplet:r_indv_sumber_dana_bo |
| R_INDV_TGL_LAHIR_BO_BARU | (from mapplet input ports) | Expression.R_INDV_TGL_LAHIR_BO_BARU = R_INDV_TGL_LAHIR_BO_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( ( UPPER(Pekerjaan_BO) = 'PELAJAR/MAHASISWA' OR UPPER(Pekerjaan_BO) = 'IBU RUMAH TANGGA' OR UPPER(Pekerjaan_BO) = 'ORANG TANPA PEKERJAAN' ) AND ISNULL(Tgl_Lahir) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_tanggal_lahir_bo |
| R_INDV_TGL_LHR_PSGN_BARU | LKP:HIST_LOAN.AMOUNT | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R' , IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Tanggal_Lahir_Pasangan) = 0 AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED' AND AMOUNT > 0 AND ISNULL(AMOUNT) = 0, 'TRUE', 'FALSE' ) ,'OTHERS'); LOOKUP Lookup_HIST_LOAN [HIST_LOAN] on CIF = CIF1; mapplet:r_indv_tanggal_lahir_pasangan |
| R_INDV_TMPT_LHR_BARU | (from mapplet input ports) | Expression.R_INDV_TMPT_LHR_BARU = R_INDV_TMPT_LHR_BARU; Expression.output = IIF(Tipe_Nasabah ='R', IIF(ISNULL(tempat_lahir) = 0 AND LENGTH(tempat_lahir) >= 2 AND REG_MATCH(UPPER(tempat_lahir), '[A-Za-z ]+') AND UPPER(LTRIM(RTRIM(tempat_lahir))) <> UPPER(LTRIM(RTRIM(nama_lengkap))) AND UPPER(LTRIM(RTRIM(tempat_lahir))) <> 'CIF TIDAK DIGUNAKAN' , 'TRUE', 'FALSE'),'OTHERS'); mapplet:r_indv_tempat_lah... |
| R_INDV_TMPT_LHR_LAMA | (from mapplet input ports) | Expression.R_INDV_TMPT_LHR_LAMA = R_INDV_TMPT_LHR_LAMA; Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(tempat_lahir) = 0 AND LENGTH(tempat_lahir) >= 2 AND UPPER(LTRIM(RTRIM(tempat_lahir))) <> UPPER(LTRIM(RTRIM(nama_lengkap))) , 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_tempat_lahir |
| R_INDV_TMPT_LHR_BO_BARU | (from mapplet input ports) | Expression.R_INDV_TMPT_LHR_BO_BARU = R_INDV_TMPT_LHR_BO_BARU; Expression.Output = IIF( Tipe_nasabah = 'R', IIF( --( --UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' --OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' --OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' --) = 1 IN (UPPER(Jenis_Pekerjaan), 'PELAJAR/MAHASISWA', 'IBU RUMAH TANGGA', 'ORANG TANPA PEKERJAAN') AND ISNULL(Tempat_Lahir_bo) = 0 ... |
| R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU | (from mapplet input ports) | Expression.R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU = R_INDV_TGL_EXPIRED_ID_YYYYMMDD_BARU; Expression.Output = IIF( Tipe_Nasabah = 'R' AND ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) , IIF( UPPER(Jenis_Identitas_BO) = 'PASSPORT' AND ( ISNULL(TGL_EXPIRED_ID_YYYYMMDD) =0 ), 'TRUE','FALSE' ), 'OTHERS' )... |
| R_INDV_TGL_LHR_BARU | (from mapplet input ports) | Expression.R_INDV_TGL_LHR_BARU = R_INDV_TGL_LHR_BARU; Expression.output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Tgl_Lahir) = 0 AND TO_INTEGER(DATE_DIFF(SYSDATE,Tgl_Lahir,'YY')) >= 10 AND SUBSTR(Nomor_Identitas,11,2) = TO_CHAR(Tgl_Lahir,'YY') AND TO_INTEGER(TO_CHAR(Tgl_Lahir,'YYYY')) >= 1900, 'TRUE', 'FALSE' ), 'O... |
| R_INDV_TGL_LHR_LAMA | (from mapplet input ports) | Expression.R_INDV_TGL_LHR_LAMA = R_INDV_TGL_LHR_LAMA; Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND -- tidak kosong ISNULL(Tgl_Lahir) = 0 -- usia min. 17th AND DATE_DIFF(SYSDATE,Tgl_Lahir,'Y') >10, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_tgl_lahir |
| R_INDV_WRG_NGR_BARU | (from mapplet input ports) | Expression.R_INDV_WRG_NGR_BARU = R_INDV_WRG_NGR_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(Warga_Negara) = 0 AND INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ( UPPER(LTRIM(RTRIM(Warga_Negara))) = 'ID' OR UPPER(LTRIM(RTRIM(Warga_Negara))) = 'INDONESIA' ) AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'KTP', 'TRUE', 'FALSE'), 'OTHERS'); mappl... |
| R_INDV_NMR_IDNTTS_PSGN_BARU | LKP:HIST_LOAN.AMOUNT | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(AMOUNT) = 0 AND AMOUNT>0 AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED' AND ISNULL(Nomor_Identitas_Pasangan) = 0 AND UPPER(LTRIM(RTRIM(Nomor_Identitas_Pasangan))) <> UPPER(LTRIM(RTRIM(Nomor_Identitas))) AND REG_MATCH(UPPER(LTRIM(RTRIM(Nomor_Identit... |
| R_INDV_WRG_NGR_LAMA | (from mapplet input ports) | Expression.R_INDV_WRG_NGR_LAMA = R_INDV_WRG_NGR_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Warga_Negara) = 0 AND UPPER(LTRIM(RTRIM(Warga_Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'KTP', 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_indv_warga_negara |
| R_NINDV_ALMT_PRSHAAN_BARU | (from mapplet input ports) | Expression.R_NINDV_ALMT_PRSHAAN_BARU = R_NINDV_ALMT_PRSHAAN_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(ALAMAT_PERUSAHAAN) = 0 AND LENGTH(LTRIM(RTRIM(ALAMAT_PERUSAHAAN))) >= 3 AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(ALAMAT_PERUSAHAAN))), '^ALAMAT.*') , 'TRUE', 'FALSE' ),'OTHERS'); mapplet:r_nindv_alamat_perusahaan |
| R_NINDV_ALMT_PRSHAAN_LAMA | (from mapplet input ports) | Expression.R_NINDV_ALMT_PRSHAAN_LAMA = R_NINDV_ALMT_PRSHAAN_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(ALAMAT_PERUSAHAAN) = 0 AND LENGTH(LTRIM(RTRIM(ALAMAT_PERUSAHAAN))) > 3, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_alamat_perusahaan |
| R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU = R_NINDV_ALMT_SESUAI_DMSLI_BO_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF(ISNULL(alamat_sesuai_domisili_bo) = 0 AND LENGTH(alamat_sesuai_domisili_bo) >= 3 AND INSTR(UPPER(alamat_sesuai_domisili_bo), 'CLEANSING') = 0, 'TRUE', 'FALSE'),'OTHERS'); mapplet:r_nindv_alamat_sesuai_domisili_bo |
| R_NINDV_ALMT_TMPT_KRJA_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_ALMT_TMPT_KRJA_BO_BARU = R_NINDV_ALMT_TMPT_KRJA_BO_BARU; Expression.Output_Offaddr = IIF(Tipe_Nasabah != 'R', IIF(ISNULL(Input_Offaddr) = 1 , 'FALSE', 'TRUE'),'OTHERS'); mapplet:r_nindv_alamat_tempat_kerja_bo |
| R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU | (from mapplet input ports) | Expression.R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU = R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_BARU; Expression.Output = IIF( Tipe_nasabah != 'R', IIF( ISNULL(Alamat_Pengurus) = 0 AND REG_MATCH(UPPER(Alamat_Pengurus), '^[A-Z ]{3,}$') AND IN(UPPER(Alamat_Pengurus), 'ALAMAT BNIS', 'ALAMAY', 'ALAMAT') = 1, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_alamatpengurus_alamatpenanggungjawab1 |
| R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA | (from mapplet input ports) | Expression.R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA = R_NINDV_ALMT_PNGRS_ALMT_PNGGNGJWB1_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(Alamat_Pengurus) = 0 AND LENGTH(RTRIM(LTRIM(Alamat_Pengurus))) > 3 AND NOT IN(UPPER(RTRIM(LTRIM(Alamat_Pengurus))), 'NN', 'JL', 'ALAMAT BNIS', 'ALAMAY'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_alamatpengurus_alamat... |
| R_NINDV_BNTK_BDN_USH_BARU | (from mapplet input ports) | Expression.R_NINDV_BNTK_BDN_USH_BARU = R_NINDV_BNTK_BDN_USH_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Bentuk_Badan_Usaha) = 0 AND ( (Bentuk_Badan_Usaha = '202' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*CV.*')) OR (Bentuk_Badan_Usaha = '218' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*PT.*')) OR (Bentuk_Badan_Usaha = '208' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*(KOPERASI\\|... |
| R_NINDV_BNTK_BDN_USH_LAMA | (from mapplet input ports) | Expression.R_NINDV_BNTK_BDN_USH_LAMA = R_NINDV_BNTK_BDN_USH_LAMA; Expression.Output_Lama = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Bentuk_Badan_Usaha) = 0 AND ( (Bentuk_Badan_Usaha = '202' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*CV.*')) OR (Bentuk_Badan_Usaha = '218' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*PT.*')) OR (Bentuk_Badan_Usaha = '208' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*(KOPER... |
| R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU | (from mapplet input ports) | Expression.R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU = R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_BARU; Expression.Output = IIF(Tipe_Nasabah != 'R', IIF( ISNULL(bidang_usaha_bd) = 1 OR (bidang_usaha_bd <> '9999' AND bidang_usaha_bd <> '1390'), 'FALSE', 'TRUE'),'OTHERS'); mapplet:r_nindv_bidangusaha_jenisaktivitas_jeniskegiatan |
| R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA | (from mapplet input ports) | Expression.R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA = R_NINDV_BDGUSH_JNSAKTVTS_JNSKGIATAN_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(bidang_usaha_bd) = 0 AND NOT IN(UPPER(LTRIM(RTRIM(bidang_usaha_bd))), 'SARANA LAINNYA', 'LAINNYA'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_bidangusaha_jenisaktivitas_jeniskegiatan |
| R_NINDV_DS_KLRHN_BARU | (from mapplet input ports) | Expression.R_NINDV_DS_KLRHN_BARU = R_NINDV_DS_KLRHN_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Desa_kelurahan) = 0 AND LENGTH(LTRIM(RTRIM(Desa_kelurahan))) >= 2 AND REG_MATCH(UPPER(Desa_kelurahan), '^[A-Za-z]+( [A-Za-z]+)*$') = 1 AND UPPER(LTRIM(RTRIM(Desa_kelurahan))) <> 'BRIS' AND UPPER(LTRIM(RTRIM(Desa_kelurahan))) <> 'BNIS' AND UPPER(LTRIM(RTRIM(Desa_kelurahan))) <> 'KELUR... |
| R_NINDV_DS_KLRHN_LAMA | (from mapplet input ports) | Expression.R_NINDV_DS_KLRHN_LAMA = R_NINDV_DS_KLRHN_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Desa_kelurahan) = 0 AND LENGTH(LTRIM(RTRIM(Desa_kelurahan))) > 2 AND REG_MATCH(UPPER(Desa_kelurahan), '^[A-Za-z ]+$') AND NOT IN(UPPER(LTRIM(RTRIM(Desa_kelurahan))), 'BRIS', 'BNIS'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_desa_kelurahan |
| R_NINDV_GOL_NSBH_LBUS_BARU | (from mapplet input ports) | Expression.R_NINDV_GOL_NSBH_LBUS_BARU = R_NINDV_GOL_NSBH_LBUS_BARU; Expression.Output = IIF(Tipe_Nasabah != 'R', IIF(ISNULL(gol_nasabah_lbus)=0 AND NOT IN(UPPER(gol_nasabah_lbus), 'PERSEORANGAN', 'BUKAN PENDUDUK (NON RESIDEN)-PERSEORANGAN'), 'TRUE', 'FALSE'), 'OTHERS'); mapplet:r_nindv_gol_nasabah_lbus |
| R_NINDV_GOL_NSBH_LBUS_LAMA | (from mapplet input ports) | Expression.R_NINDV_GOL_NSBH_LBUS_LAMA = R_NINDV_GOL_NSBH_LBUS_LAMA; Expression.Output_Lama = IIF(Tipe_Nasabah != 'R', IIF(ISNULL(gol_nasabah_lbus)=0 AND NOT IN(UPPER(gol_nasabah_lbus), 'PERSEORANGAN', 'BUKAN PENDUDUK (NON RESIDEN)-PERSEORANGAN'), 'TRUE', 'FALSE'), 'OTHERS'); mapplet:r_nindv_gol_nasabah_lbus |
| R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU | (from mapplet input ports) | Expression.R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU = R_NINDV_JBTNPNGRS_JBTNPNGGNGJWB_BARU; Expression.Output = IIF (Tipe_Nasabah !='R', IIF( ISNULL(jabatanpengurus_jabatanpenanggungjawab) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_jabatanpengurus_jabatanpenanggungjawab |
| R_NINDV_JNS_IDNTTS_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_JNS_IDNTTS_BO_BARU = R_NINDV_JNS_IDNTTS_BO_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Jenis_Identitas_BO) = 0 AND ( UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) = 'KTP' OR UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) = 'PASSPORT' ), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_jenis_identitas_bo |
| R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU | (from mapplet input ports) | Expression.R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU = R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Jenis_Identitas_pengurus) = 0 AND ( UPPER(Jenis_Identitas_pengurus) = 'KTP' AND UPPER(Kewarganegaraan_Pengurus) = 'WNA' ) AND ( UPPER(Jenis_Identitas_pengurus) != 'KTP' AND UPPER(Kewarganegaraan_Pengurus) = 'WNI'), 'TRUE', 'FALSE' ),'OTHERS'); mapplet:... |
| R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA | (from mapplet input ports) | Expression.R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA = R_NINDV_JNS_IDNTTSPNGRS_PNGGNGJWB_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(Jenis_Identitas_pengurus) = 0 AND ( ( UPPER(LTRIM(RTRIM(Jenis_Identitas_pengurus))) = 'KTP' AND UPPER(LTRIM(RTRIM(Kewarganegaraan_Pengurus))) = 'WNI' ) OR ( UPPER(LTRIM(RTRIM(Jenis_Identitas_pengurus))) != 'KTP' AND UPPER(LT... |
| R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU | (from mapplet input ports) | Expression.R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU = R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_BARU; Expression.Output = IIF( UPPER(RTRIM(LTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(UPPER(RTRIM(LTRIM(jenis_kelamin_pengurus)))) = 0 AND UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'BADAN USAHA' AND UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'CORP' AND ( UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus)))... |
| R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA | (from mapplet input ports) | Expression.R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA = R_NINDV_JNSKLMNPNGRS_JNSKLMNPNGGNGJWB_LAMA; Expression.Output_Lama = IIF( UPPER(RTRIM(LTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus)))) = 0 AND (UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'CORP' OR UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'BADAN USAHA'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_n... |
| R_NINDV_JNSPKRJAAN_PNGRS_BARU | (from mapplet input ports) | Expression.R_NINDV_JNSPKRJAAN_PNGRS_BARU = R_NINDV_JNSPKRJAAN_PNGRS_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Jenis_Pekerjaan) = 0 ,'TRUE','FALSE'),'OTHERS'); mapplet:r_nindv_jenispekerjaan_pengurus |
| R_NINDV_JMLH_SMBR_DN_BARU | (from mapplet input ports) | Expression.R_NINDV_JMLH_SMBR_DN_BARU = R_NINDV_JMLH_SMBR_DN_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF(ISNULL(Jumlah_Sumber_Dana)=0 AND NOT IN(Jumlah_Sumber_Dana, '25', '10', '11', '12', '30'), 'TRUE', 'FALSE'),'OTHERS'); mapplet:r_nindv_jumlah_sumber_dana |
| R_NINDV_JMLH_SMBR_DN_LAMA | (from mapplet input ports) | Expression.R_NINDV_JMLH_SMBR_DN_LAMA = R_NINDV_JMLH_SMBR_DN_LAMA; Expression.Output_Lama = IIF(Tipe_Nasabah !='R', IIF(ISNULL(Jumlah_Sumber_Dana)=0 AND NOT IN(Jumlah_Sumber_Dana, '25', '10', '11', '12', '30'), 'TRUE', 'FALSE'),'OTHERS'); mapplet:r_nindv_jumlah_sumber_dana |
| R_NINDV_KCMTN_BARU | (from mapplet input ports) | Expression.R_NINDV_KCMTN_BARU = R_NINDV_KCMTN_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Kecamatan) = 0 AND LENGTH(LTRIM(RTRIM(Kecamatan))) >= 2 AND REG_MATCH(UPPER(Kecamatan), '.*[^A-Za-z ].*') = 1 AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'BRIS' AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'BNIS' AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'KECAMATAN' AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'C... |
| R_NINDV_KCMTN_LAMA | (from mapplet input ports) | Expression.R_NINDV_KCMTN_LAMA = R_NINDV_KCMTN_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Kecamatan) = 0 AND LENGTH(LTRIM(RTRIM(Kecamatan))) > 2 AND REG_MATCH(UPPER(Kecamatan), '^[A-Za-z ]+$') AND NOT IN(UPPER(LTRIM(RTRIM(Kecamatan))), 'BRIS', 'BNIS'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_kecamatan |
| R_NINDV_KCMTN_PNGRS_BARU | (from mapplet input ports) | Expression.R_NINDV_KCMTN_PNGRS_BARU = R_NINDV_KCMTN_PNGRS_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Kecamatan_Pengurus) = 0 AND REG_MATCH(UPPER(Kecamatan_Pengurus),'^[A-Za-z]{2,}$') AND NOT REG_MATCH( UPPER(Kecamatan_Pengurus), '^(KECAMATAN\\|INDONESIA\\|KEC\\|CLEANSING)$' ), 'TRUE', 'FALSE' ),'OTHERS'); mapplet:r_nindv_kecamatan_pengurus |
| R_NINDV_KLRHN_PNGRS_BARU | (from mapplet input ports) | Expression.R_NINDV_KLRHN_PNGRS_BARU = R_NINDV_KLRHN_PNGRS_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Kelurahan_Pengurus) = 0 AND REG_MATCH(UPPER(Kelurahan_Pengurus),'^[A-Za-z]{2,}$') AND NOT REG_MATCH( UPPER(Kelurahan_Pengurus), '^(KELURAHAN\\|ALAMAT\\|ALAMAR\\|KEL\\|CLEANSING)$' ), 'TRUE', 'FALSE' ),'OTHERS'); mapplet:r_nindv_kelurahan_pengurus |
| R_NINDV_KWRGNGRAAN_BARU | (from mapplet input ports) | Expression.R_NINDV_KWRGNGRAAN_BARU = R_NINDV_KWRGNGRAAN_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( REG_MATCH(UPPER(Kewarganegaraan), '^(?!\s*$).+'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_kewarganegaraan |
| R_NINDV_KWRGNGRAAN_LAMA | (from mapplet input ports) | Expression.R_NINDV_KWRGNGRAAN_LAMA = R_NINDV_KWRGNGRAAN_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Kewarganegaraan) = 0 , 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_kewarganegaraan |
| R_NINDV_KWRGNGRAAN_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_KWRGNGRAAN_BO_BARU = R_NINDV_KWRGNGRAAN_BO_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Kewarganegaraan_BO) = 0 AND ISNULL(Jenis_Identitas_bo) = 0 AND NOT ( UPPER(Kewarganegaraan_BO )<> 'ID' AND UPPER(Jenis_Identitas_bo) <> 'KTP' ), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_kewarganegaraan_bo |
| R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU | (from mapplet input ports) | Expression.R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU = R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(kewarganegaraan_pengurus) = 1 OR UPPER(RTRIM(LTRIM(kewarganegaraan_pengurus))) = '' OR ((UPPER(RTRIM(LTRIM(kewarganegaraan_pengurus))) = 'WNA' AND UPPER(RTRIM(LTRIM(jenis_identitas_pengurus))) = 'KTP')) OR ((UPPER(RTRIM(LTRIM(kewarganegaraan_pengur... |
| R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA | (from mapplet input ports) | Expression.R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA = R_NINDV_KWRGNGRAAN_PNGRS_PNGGNGJWB_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(jenis_identitas_pengurus) = 0 AND ( ( UPPER(LTRIM(RTRIM(jenis_identitas_pengurus))) = 'KTP' AND UPPER(LTRIM(RTRIM(kewarganegaraan_pengurus))) = 'WNI' ) OR ( UPPER(LTRIM(RTRIM(jenis_identitas_pengurus))) != 'KTP' AND UPPER(... |
| R_NINDV_KODE_POS_BARU | (from mapplet input ports) | Expression.R_NINDV_KODE_POS_BARU = R_NINDV_KODE_POS_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Kode_pos) = 1 OR REG_MATCH(Kode_pos,'^[0-9]+$') = 1 OR LENGTH(Kode_pos) <> 5 OR REG_MATCH(Kode_pos,'^([0-9])\1{4}$') OR REG_MATCH(Kode_pos,'^(01234\\|12345\\|23456\\|34567\\|45678\\|56789\\|98765\\|87654\\|76543\\|65432\\|54321\\|43210)$'), 'FALSE', 'TRUE' ),'OTHERS'); mapplet:r_nindv_kode_pos |
| R_NINDV_KODE_POS_LAMA | (from mapplet input ports) | Expression.R_NINDV_KODE_POS_LAMA = R_NINDV_KODE_POS_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Kode_pos) = 1 AND LENGTH(LTRIM(RTRIM(Kode_pos))) != 5 AND REG_MATCH(Kode_pos, '^[0-9]+$') = 0 AND REG_MATCH(Kode_pos, '^([0-9])\1{4}$') AND REG_MATCH(Kode_pos, '^(01234\\|12345\\|23456\\|34567\\|45678\\|56789\\|98765\\|87654\\|76543\\|65432\\|54321\\|43210)$') = 1, 'FA... |
| R_NINDV_KODE_POS_PNGRS_BARU | (from mapplet input ports) | Expression.R_NINDV_KODE_POS_PNGRS_BARU = R_NINDV_KODE_POS_PNGRS_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF(ISNULL(kode_pos_pengurus) = 0 AND REG_MATCH(kode_pos_pengurus,'^\d{5}$'),'TRUE','FALSE' ),'OTHERS'); mapplet:r_nindv_kode_pos_pengurus |
| R_NINDV_KT_KBPTN_BARU | (from mapplet input ports) | Expression.R_NINDV_KT_KBPTN_BARU = R_NINDV_KT_KBPTN_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( LENGTH(LTRIM(RTRIM(Kabupaten))) >0 AND LENGTH(LTRIM(RTRIM(Provinsi))) >0 AND LENGTH(LTRIM(RTRIM(Negara))) >0 AND ( -- Kasus luar Indonesia ( UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND UPPER(LTRIM(RTRIM(Provinsi))) = 'DI LUAR INDONESIA' AND UPPER(LTRIM(RTRIM(Kabupaten))) = 'DI LUAR INDONESIA' )... |
| R_NINDV_KT_KBPTN_LAMA | (from mapplet input ports) | Expression.R_NINDV_KT_KBPTN_LAMA = R_NINDV_KT_KBPTN_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Kabupaten) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Negara) = 0 AND ( ( -- Kasus luar Indonesia UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND UPPER(LTRIM(RTRIM(Provinsi))) = 'DI LUAR INDONESIA' AND UPPER(LTRIM(RTRIM(Kabupaten))) = 'DI LUAR INDONESIA' ) OR ( -- Kasu... |
| R_NINDV_KT_PNGRS_PNGGNGJWB_BARU | (from mapplet input ports) | Expression.R_NINDV_KT_PNGRS_PNGGNGJWB_BARU = R_NINDV_KT_PNGRS_PNGGNGJWB_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( --not blank ISNULL(kota_pengurus_penanggungjwab)=0 -- tidak terisi BRIS BRIN AND NOT IN(UPPER(kota_pengurus_penanggungjwab), 'BRIS', 'BRIN') , 'TRUE', 'FALSE'),'OTHERS'); mapplet:r_nindv_kota_pengurus_penanggungjawab |
| R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA | (from mapplet input ports) | Expression.R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA = R_NINDV_KT_PNGRS_PNGGNGJWB_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(kota_pengurus_penanggungjwab) = 0 AND NOT IN(UPPER(LTRIM(RTRIM(kota_pengurus_penanggungjwab))), 'BRIS', 'BRIN', 'CLEANSING'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_kota_pengurus_penanggungjawab |
| R_NINDV_NM_LNGKP_BARU | (from mapplet input ports) | Expression.R_NINDV_NM_LNGKP_BARU = R_NINDV_NM_LNGKP_BARU; Expression.Output = IIF( TIPE_NASABAH != 'R', IIF( ISNULL(NAMA_LENGKAP) = 1 OR LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) = 0 OR UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) = 'NN' OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),1,2) = 'PT' OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),1,2) = 'CV' OR REG_MATCH(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), '^(PT\.?\\|CV\.?\\|YAY... |
| R_NINDV_NM_LNGKP_LAMA | (from mapplet input ports) | Expression.R_NINDV_NM_LNGKP_LAMA = R_NINDV_NM_LNGKP_LAMA; Expression.Output_lama = IIF( TIPE_NASABAH != 'R', IIF( ISNULL(NAMA_LENGKAP) = 1 OR LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) = 0 OR UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) = 'NN' OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),1,2) = 'PT' OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),1,2) = 'CV' OR SUBSTR( UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), LENGTH(LTRIM(RTRI... |
| R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU = R_NINDV_NM1_NM_ORTU1_NM_SSUAI_IDNTTS_BO_BARU; Expression.Output = IIF( TIPE_NASABAH != 'R', IIF( ISNULL(NAMA_IDENTITAS) = 0 AND LENGTH(LTRIM(RTRIM(NAMA_IDENTITAS))) >= 3 AND REG_MATCH(UPPER(NAMA_IDENTITAS), '.*[^A-Za-z].*') = 1 AND UPPER(LTRIM(RTRIM(NAMA_IDENTITAS))) <> 'CLEANSING' AND UPPER(LTRIM(RTRIM(NAMA_IDENTITAS))) <> UPPER(LTRIM(RTRI... |
| R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU | (from mapplet input ports) | Expression.R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU = R_NINDV_NM_PNGRS_NM_PNGNG_JWB_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF(ISNULL(LTRIM(RTRIM(Nama_pengurus)))=0 AND LENGTH(LTRIM(RTRIM(Nama_pengurus))) >= 2 AND REG_MATCH(UPPER(Nama_pengurus), '^[A-Za-z ]+$') AND NOT IN(UPPER(Nama_pengurus), 'NAMA_LENGKAP', 'NAMA BRIS', 'NAMA BNIS', 'PENGURUS', 'DIREKTUR', 'KETUA', 'ANGGOTA', 'KOPERASI', 'P... |
| R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA | (from mapplet input ports) | Expression.R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA = R_NINDV_NM_PNGRS_NM_PNGNG_JWB_LAMA; Expression.Output_Lama = IIF(Tipe_Nasabah !='R', IIF(ISNULL(LTRIM(RTRIM(Nama_pengurus)))=0 AND LENGTH(LTRIM(RTRIM(Nama_pengurus))) >= 2 AND REG_MATCH(UPPER(Nama_pengurus), '^[A-Za-z ]+$') , 'TRUE', 'FALSE'),'OTHERS'); mapplet:r_nindv_namapengurus_namapenanggungjawab |
| R_NINDV_NGR_BARU | (from mapplet input ports) | Expression.R_NINDV_NGR_BARU = R_NINDV_NGR_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( LENGTH(LTRIM(RTRIM(Negara))) >0 AND ( ( UPPER(LTRIM(RTRIM(Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Provinsi))) <> 'DI LUAR INDONESIA' AND UPPER(LTRIM(RTRIM(Kabupaten))) <> 'DI LUAR INDONESIA' ) OR ( UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND UPPER(LTRIM(RTRIM(Provinsi))) = 'DI LUAR INDONESIA' AND UPPER(LT... |
| R_NINDV_NGR_LAMA | (from mapplet input ports) | Expression.R_NINDV_NGR_LAMA = R_NINDV_NGR_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Negara) = 0 AND ( ( UPPER(LTRIM(RTRIM(Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Provinsi))) <> 'DI LUAR INDONESIA' AND UPPER(LTRIM(RTRIM(Kabupaten))) <> 'DI LUAR INDONESIA' ) OR ( UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND UPPER(LTRIM(RTRIM(Provinsi))) = 'DI LUAR INDONESIA'... |
| R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU | (from mapplet input ports) | Expression.R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU = R_NINDV_NGR_PNGRS_PNGGNG_JWB_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(negara_pengurus) = 0, 'TRUE', 'FALSE'), 'OTHERS'); mapplet:r_nindv_negara_pengurus_penanggungjawab |
| R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA | (from mapplet input ports) | Expression.R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA = R_NINDV_NGR_PNGRS_PNGGNG_JWB_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(negara_pengurus) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_negara_pengurus_penanggungjawab |
| R_NINDV_NO_AKTA_BARU | (from mapplet input ports) | Expression.R_NINDV_NO_AKTA_BARU = R_NINDV_NO_AKTA_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(no_akta) = 0 AND no_akta <> '0' AND REG_MATCH(no_akta, '.*[0-9].*') AND NOT REG_MATCH(no_akta, '^[^A-Za-z0-9]+$'), 'TRUE', 'FALSE' ),'OTHERS'); mapplet:r_nindv_no_akta |
| R_NINDV_NO_AKTA_LAMA | (from mapplet input ports) | Expression.R_NINDV_NO_AKTA_LAMA = R_NINDV_NO_AKTA_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(no_akta) = 0 AND ltrim(rtrim(no_akta)) <> '0' AND REG_MATCH(no_akta, '.*[0-9].*') AND REG_MATCH(UPPER(no_akta), '^[^A-Za-z0-9]+$') = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_no_akta |
| R_NINDV_NO_HP_PNGRS_BARU | (from mapplet input ports) | Expression.R_NINDV_NO_HP_PNGRS_BARU = R_NINDV_NO_HP_PNGRS_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(no_hp_pengurus) = 0 AND LENGTH(no_hp_pengurus) >= 10 AND REG_MATCH(no_hp_pengurus, '^[0-9]+$') AND INSTR(no_hp_pengurus ,'000000') = 0 AND INSTR(no_hp_pengurus ,'111111') = 0 AND INSTR(no_hp_pengurus ,'222222') = 0 AND INSTR(no_hp_pengurus ,'333333') = 0 AN... |
| R_NINDV_NO_HP_PNGRS_LAMA | (from mapplet input ports) | Expression.R_NINDV_NO_HP_PNGRS_LAMA = R_NINDV_NO_HP_PNGRS_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(no_hp_pengurus) = 0 AND LENGTH(no_hp_pengurus) >= 10 AND REG_MATCH(no_hp_pengurus, '^[0-9]+$') AND INSTR(no_hp_pengurus ,'000000') = 0 AND INSTR(no_hp_pengurus ,'111111') = 0 AND INSTR(no_hp_pengurus ,'222222') = 0 AND INSTR(no_hp_pengurus ,'333333') =... |
| R_NINDV_NO_IDENTITAS_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_NO_IDENTITAS_BO_BARU = R_NINDV_NO_IDENTITAS_BO_BARU; Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(No_Identitas_bo) = 0 AND UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) = 'KTP' AND REG_MATCH(No_Identitas_bo,'^\d{16}$') AND NOT REG_MATCH(No_Identitas_bo, '.*([0-9])\1{8,}.*')AND NOT REG_MATCH(No_Identitas_bo, '.*1234567.*\\|.*2345678.*\\|.*3456789.*')AND IN (SUBSTR(No_Identitas... |
| R_NINDV_NO_TLP_SELULER_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_NO_TLP_SELULER_BO_BARU = R_NINDV_NO_TLP_SELULER_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(NO_TELP_SELULER_BO) = 0 AND REG_MATCH(NO_TELP_SELULER_BO, '^62[0-9]{8,}$') AND NOT REG_MATCH(NO_TELP_SELULER_BO, '([0-9])\1{4,}') , 'TRUE', 'FALSE') , 'OTHERS' ); mapplet:r_nindv_no_telp_seluler_bo |
| R_NINDV_NO_TLP_KANTOR_BARU | (from mapplet input ports) | Expression.R_NINDV_NO_TLP_KANTOR_BARU = R_NINDV_NO_TLP_KANTOR_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(Input) = 1 OR NOT REG_MATCH(Input, '^021[0-9]+$') OR LENGTH(Input) < 6 OR REG_MATCH(Input, '^([0-9])\1{4}$'), 'FALSE', 'TRUE' ) , 'OTHERS' ); mapplet:r_nindv_no_tlp_kantor |
| R_NINDV_NO_TLP_KANTOR_LAMA | (from mapplet input ports) | Expression.R_NINDV_NO_TLP_KANTOR_LAMA = R_NINDV_NO_TLP_KANTOR_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Input) = 0 AND LENGTH(LTRIM(RTRIM(Input))) > 6 AND REG_MATCH(Input, '^021[0-9]+$') AND REG_MATCH(Input, '^([0-9])\1{4}$'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_no_tlp_kantor |
| R_NINDV_NO_TLP_TMP_KERJA_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_NO_TLP_TMP_KERJA_BO_BARU = R_NINDV_NO_TLP_TMP_KERJA_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( -- Jika value tidak null, maka kondisinya True ISNULL(NO_TLP_TEMPAT_KERJA_BO) = 0 AND --AND REG_MATCH(NO_TLP_TEMPAT_KERJA_BO, '^[0-9])+$') REG_MATCH(NO_TLP_TEMPAT_KERJA_BO, '([0-9]){6,}$') AND -- Jika value TIDAK berisi angka berulang sebanyak 5 kali, maka kondisinya Tr... |
| R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU | (from mapplet input ports) | Expression.R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU = R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( UPPER(jenis_identitas_pengurus )= 'KTP' AND ISNULL(nomor_identitas_pengurus)=0 AND REG_MATCH(nomor_identitas_pengurus, '^[0-9]+$') AND LENGTH(nomor_identitas_pengurus) = 16 AND SUBSTR(TO_CHAR(tgl_lahir_pengurus, 'YYYY') , 3, 2) = SUBSTR(nomor_identitas_pengu... |
| R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA | (from mapplet input ports) | Expression.R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA = R_NINDV_NMR_IDENTITAS_PNGRUS_PJWB_LAMA; Expression.Output_Lama = IIF( Tipe_Nasabah !='R', IIF( UPPER(jenis_identitas_pengurus )= 'KTP' --not blank AND ISNULL(nomor_identitas_pengurus)=0 --only number AND REG_MATCH(nomor_identitas_pengurus, '^[0-9]+$') --length = 16 AND LENGTH(nomor_identitas_pengurus) = 16 , 'TRUE' , 'FALSE') , 'OTHERS' ); mapple... |
| R_NINDV_NOSIUP_NOLEGALITAS_BARU | (from mapplet input ports) | Expression.R_NINDV_NOSIUP_NOLEGALITAS_BARU = R_NINDV_NOSIUP_NOLEGALITAS_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(Input_SIUP) = 0 AND LTRIM(RTRIM(Input_SIUP)) != '0' AND REG_MATCH(UPPER(LTRIM(RTRIM(Input_SIUP))), '^[^A-Za-z0-9]+$') = 0 AND REG_MATCH(LTRIM(RTRIM(Input_SIUP)), '.*[0-9].*'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_nosiup_nolegalitas |
| R_NINDV_NOSIUP_NOLEGALITAS_LAMA | (from mapplet input ports) | Expression.R_NINDV_NOSIUP_NOLEGALITAS_LAMA = R_NINDV_NOSIUP_NOLEGALITAS_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Input_SIUP) = 0 AND LTRIM(RTRIM(Input_SIUP)) <> '0' AND REG_MATCH(LTRIM(RTRIM(Input_SIUP)), '^[0-9]+$'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_nosiup_nolegalitas |
| R_NINDV_NPWP_BARU | (from mapplet input ports) | Expression.R_NINDV_NPWP_BARU = R_NINDV_NPWP_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', --not empty --not empty IIF( ISNULL(NOMOR_IDENTITAS_BADAN_USAHA) = 1 OR NOT REG_MATCH(NOMOR_IDENTITAS_BADAN_USAHA, '^[0-9]{15,16}$') OR SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA, 1, 2) = '00' OR SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA, LENGTH(NOMOR_IDENTITAS_BADAN_USAHA) - 3, 4) = '0000' OR REG_MATCH( NOMOR_IDENTITA... |
| R_NINDV_NPWP_LAMA | (from mapplet input ports) | Expression.R_NINDV_NPWP_LAMA = R_NINDV_NPWP_LAMA; Expression.Output_lama = IIF( Tipe_Nasabah !='R', IIF( ISNULL(NOMOR_IDENTITAS_BADAN_USAHA) = 1 OR NOT REG_MATCH(NOMOR_IDENTITAS_BADAN_USAHA, '^[0-9]{15,16}$') OR IN(SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA,1,6), '111111','222222','666666','888888','123456','999999','000000') OR SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA, LENGTH(NOMOR_IDENTITAS_BADAN_USAHA) - 3, ... |
| R_NINDV_NPWP_PENGURUS_BARU | (from mapplet input ports) | Expression.R_NINDV_NPWP_PENGURUS_BARU = R_NINDV_NPWP_PENGURUS_BARU; Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) !='R', IIF( ISNULL(input_npwp_pengurus) = 0 AND (LENGTH(input_npwp_pengurus) = 15 OR LENGTH(input_npwp_pengurus) = 16) AND REG_MATCH(input_npwp_pengurus, '^[0-9]+$') AND NOT REG_MATCH(input_npwp_pengurus, '^([0-9])\1{8}$') -- AND NOT REG_MATCH(input_npwp_pengurus, '(012345... |
| R_NINDV_NPWP_PENGURUS_LAMA | (from mapplet input ports) | Expression.R_NINDV_NPWP_PENGURUS_LAMA = R_NINDV_NPWP_PENGURUS_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) !='R', IIF( ISNULL(input_npwp_pengurus) = 0 AND (LENGTH(input_npwp_pengurus) = 15 OR LENGTH(input_npwp_pengurus) = 16) AND REG_MATCH(input_npwp_pengurus, '^[0-9]+$') AND NOT REG_MATCH(input_npwp_pengurus, '^([0-9])\1{8}$') -- AND NOT REG_MATCH(input_npwp_pengurus, '(0... |
| R_NINDV_PEKERJAAN_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_PEKERJAAN_BO_BARU = R_NINDV_PEKERJAAN_BO_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Pekerjaan_BO) = 0 , 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_pekerjaan_bo |
| R_NINDV_PROPINSI_BARU | (from mapplet input ports) | Expression.R_NINDV_PROPINSI_BARU = R_NINDV_PROPINSI_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( LENGTH(LTRIM(RTRIM(Provinsi))) >0 AND LENGTH(LTRIM(RTRIM(Negara))) >0 AND LENGTH(LTRIM(RTRIM(Kabupaten))) >0 AND ( ( UPPER(LTRIM(RTRIM(Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Provinsi))) <> 'DI LUAR INDONESIA' AND UPPER(LTRIM(RTRIM(Kabupaten))) <> 'DI LUAR INDONESIA' ) OR ( UPPER(LTRIM(RTRIM... |
| R_NINDV_PROPINSI_LAMA | (from mapplet input ports) | Expression.R_NINDV_PROPINSI_LAMA = R_NINDV_PROPINSI_LAMA; Expression.Output_lama = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Provinsi) = 0 AND ISNULL(Negara) = 0 AND ISNULL(Kabupaten) = 0 AND ( ( UPPER(LTRIM(RTRIM(Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Provinsi))) <> 'DI LUAR INDONESIA' AND UPPER(LTRIM(RTRIM(Kabupaten))) <> 'DI LUAR INDONESIA' ) OR ( UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND UPPER(LTRIM... |
| R_NINDV_PROVINSI_PENGURUS_BARU | (from mapplet input ports) | Expression.R_NINDV_PROVINSI_PENGURUS_BARU = R_NINDV_PROVINSI_PENGURUS_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(input_provinsi_pengurus) = 0 , 'TRUE', 'FALSE') , 'OTHERS' ); mapplet:r_nindv_provinsi_pengurus |
| R_NINDV_STATUS_PERNIKAHAN_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_STATUS_PERNIKAHAN_BO_BARU = R_NINDV_STATUS_PERNIKAHAN_BO_BARU; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Status_Pernikahan_BO) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_status_pernikahan_bo |
| R_NINDV_SUMBER_DANA_BARU | (from mapplet input ports) | Expression.R_NINDV_SUMBER_DANA_BARU = R_NINDV_SUMBER_DANA_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(ISNULL(sumber_dana)=0 AND NOT IN(sumber_dana, '25', '10', '11', '12', '30'), 'TRUE', 'FALSE') , 'OTHERS' ); mapplet:r_nindv_sumber_dana |
| R_NINDV_SUMBER_DANA_LAMA | (from mapplet input ports) | Expression.R_NINDV_SUMBER_DANA_LAMA = R_NINDV_SUMBER_DANA_LAMA; Expression.Output_lama = IIF( Tipe_Nasabah !='R', IIF(ISNULL(sumber_dana)=0 AND NOT IN(sumber_dana, '25', '10', '11', '12', '30'), 'TRUE', 'FALSE') , 'OTHERS' ); mapplet:r_nindv_sumber_dana |
| R_NINDV_SUMBER_DANA_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_SUMBER_DANA_BO_BARU = R_NINDV_SUMBER_DANA_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(ISNULL(Sumber_dana_BO) = 1, 'FALSE', 'TRUE') , 'OTHERS' ); mapplet:r_nindv_sumber_dana_bo |
| R_NINDV_TANGGAL_LHR_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_TANGGAL_LHR_BO_BARU = R_NINDV_TANGGAL_LHR_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(ISNULL(Tanggal_lahir_BO)=1,'FALSE','TRUE') , 'OTHERS' ); mapplet:r_nindv_tanggal_lahir_bo |
| R_NINDV_TGL_LHR_PENGURUS_BARU | (from mapplet input ports) | Expression.R_NINDV_TGL_LHR_PENGURUS_BARU = R_NINDV_TGL_LHR_PENGURUS_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( UPPER(jenis_identitas_pengurus )= 'KTP' AND ISNULL(Tgl_Lahir_Pengurus) = 0 AND SUBSTR(TO_CHAR(Tgl_Lahir_Pengurus, 'YYYY'), 3, 2) = SUBSTR(nomor_identitas_pengurus, 11, 2), 'TRUE', 'FALSE' ) , 'OTHERS' ); mapplet:r_nindv_tanggal_lahir_pengurus_penanggungjawab |
| R_NINDV_TGL_LHR_PENGURUS_LAMA | (from mapplet input ports) | Expression.R_NINDV_TGL_LHR_PENGURUS_LAMA = R_NINDV_TGL_LHR_PENGURUS_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(Tgl_Lahir_Pengurus) = 0 AND UPPER(LTRIM(RTRIM(jenis_identitas_pengurus))) = 'KTP' AND SUBSTR(TO_CHAR(Tgl_Lahir_Pengurus, 'YYYY'), 3, 2) = SUBSTR(nomor_identitas_pengurus, 11, 2), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_tanggal_lahir_pe... |
| R_NINDV_TEMPAT_LHR_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_TEMPAT_LHR_BO_BARU = R_NINDV_TEMPAT_LHR_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(ISNULL(Input) = 0 AND REG_MATCH(UPPER(Input),'^[A-Za-z]{2,}$') AND NOT REG_MATCH(UPPER(Input),'^(CLEANSING)$'),'TRUE','FALSE') , 'OTHERS' ); mapplet:r_nindv_tempat_lahir_bo |
| R_NINDV_TMPT_LHR_PENGURUS_BARU | (from mapplet input ports) | Expression.R_NINDV_TMPT_LHR_PENGURUS_BARU = R_NINDV_TMPT_LHR_PENGURUS_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(Tempat_lahir_pengurus)=0 AND REG_MATCH(UPPER(Tempat_lahir_pengurus), '^[A-Za-z ]{2,}$') AND NOT IN(UPPER(Tempat_lahir_pengurus), 'BRIS', 'BRIN', 'CLEANSING') , 'TRUE', 'FALSE') , 'OTHERS' ); mapplet:r_nindv_tempat_lahir_pengurus_penanggungjawab |
| R_NINDV_TMPT_LHR_PENGURUS_LAMA | (from mapplet input ports) | Expression.R_NINDV_TMPT_LHR_PENGURUS_LAMA = R_NINDV_TMPT_LHR_PENGURUS_LAMA; Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) != 'R', IIF( ISNULL(Tempat_lahir_pengurus) = 0 AND LENGTH(LTRIM(RTRIM(Tempat_lahir_pengurus))) > 2 AND NOT IN(UPPER(LTRIM(RTRIM(Tempat_lahir_pengurus))), 'BRIS', 'BRIN', 'CLEANSING'), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_tempat_lahir_pengurus_penangg... |
| R_NINDV_TEMPAT_PENDIRIAN_BARU | (from mapplet input ports) | Expression.R_NINDV_TEMPAT_PENDIRIAN_BARU = R_NINDV_TEMPAT_PENDIRIAN_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(ISNULL(Tempat_Pendirian) = 1, 'FALSE', 'TRUE') , 'OTHERS' ); mapplet:r_nindv_tempat_pendirian |
| R_NINDV_TGL_AKTA_BARU | (from mapplet input ports) | Expression.R_NINDV_TGL_AKTA_BARU = R_NINDV_TGL_AKTA_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(input) = 0 AND input > tgl_buka_cif , 'TRUE' , 'FALSE' ) , 'OTHERS' ); mapplet:r_nindv_tgl_akta |
| R_NINDV_TGL_AKTA_LAMA | (from mapplet input ports) | Expression.R_NINDV_TGL_AKTA_LAMA = R_NINDV_TGL_AKTA_LAMA; Expression.Outpu_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(input) = 0 AND ISNULL(tgl_buka_cif) = 0 AND input > tgl_buka_cif, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_tgl_akta |
| R_NINDV_TGL_EXPIRED_BO_BARU | (from mapplet input ports) | Expression.R_NINDV_TGL_EXPIRED_BO_BARU = R_NINDV_TGL_EXPIRED_BO_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF(UPPER(Jenis_Identitas )= 'PASSPORT' AND ISNULL(TGL_EXPIRED_ID_YYYYMMDD) = 0 AND IS_DATE(TGL_EXPIRED_ID_YYYYMMDD, 'YYYYMMDD') AND DATE_DIFF(SYSDATE, TO_DATE(LTRIM(RTRIM(TGL_EXPIRED_ID_YYYYMMDD)), 'YYYYMMDD'), 'DAY') < 0, 'TRUE', 'FALSE'), 'OTHERS' ); mapplet:r_nindv_tgl_expired_id_... |
| R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU | (from mapplet input ports) | Expression.R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU = R_NINDV_TGLTERBIT_SIUP_LEGALITAS_BARU; Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(Input_Tglterbitsiup) = 0 , 'TRUE' , 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_tglterbitsiup_legalitas |
| R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA | (from mapplet input ports) | Expression.R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA = R_NINDV_TGLTERBIT_SIUP_LEGALITAS_LAMA; Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Input_Tglterbitsiup) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_tglterbitsiup_legalitas |
| R_NINDV_HUB_DG_NASABAH_HUB_DG_SISWA | (from mapplet input ports) | Expression.R_NINDV_HUB_DG_NASABAH_HUB_DG_SISWA = R_NINDV_HUB_DG_NASABAH_HUB_DG_SISWA; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Hubungan_Dengan_Nasabah_Hubungan_Dengan_Siswa_Nasabah) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah |
| R_NINDV_JNS_KEL_BO | (from mapplet input ports) | Expression.R_NINDV_JNS_KEL_BO = R_NINDV_JNS_KEL_BO; Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Jenis_Kelamin_BO) = 0 AND ( UPPER(LTRIM(RTRIM(Jenis_Kelamin_BO))) = 'MALE' OR UPPER(LTRIM(RTRIM(Jenis_Kelamin_BO))) = 'FEMALE' ), 'TRUE', 'FALSE' ), 'OTHERS' ); mapplet:r_nindv_jenis_kelamin_bo |
| PROCESSED_DATE | (from mapplet input ports) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |

---
_MDM_BSI-MPL-mpl_rules | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
