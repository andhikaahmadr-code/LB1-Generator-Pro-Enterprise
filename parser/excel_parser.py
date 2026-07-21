from openpyxl import load_workbook

from models.raw_patient import RawPatient


class ExcelParser:

    def __init__(self, filename):
        self.filename = filename

    def parse(self):

        wb = load_workbook(self.filename, data_only=True)
        ws = wb.active

        patients = []

        for row in ws.iter_rows(min_row=2):

            if row[0].value is None:
                continue

            no_rm = str(row[1].value or "").strip()
            nama = str(row[3].value or "").strip()
            alamat = str(row[6].value or "").strip()
            icd10 = str(row[7].value or "").strip().upper()
            diagnosa = str(row[8].value or "").strip()
            dokter = str(row[9].value or "").strip()

            jk = ""
            umur = 0

            if row[4].value not in ("", None):
                jk = "L"
                umur = row[4].value

            elif row[5].value not in ("", None):
                jk = "P"
                umur = row[5].value

            try:
                umur = int(float(umur))
            except:
                umur = 0

            status = "LAMA"

            if row[2].value not in ("", None):
                status = "BARU"

            patient = RawPatient()

            patient.no_rm = no_rm
            patient.nama = nama
            patient.jk = jk
            patient.umur = umur
            patient.umur_group = self.get_kelompok_umur(umur)
            patient.alamat = alamat
            patient.status = status
            patient.icd10 = icd10
            patient.diagnosa = diagnosa
            patient.dokter = dokter

            patients.append(patient)

        print("=" * 60)
        print("Jumlah pasien berhasil dibaca :", len(patients))
        print("=" * 60)

        return patients

    def get_kelompok_umur(self, umur):

        try:
            umur = int(float(umur))
        except:
            umur = 0

        if umur < 1:
            return "<1"
        elif umur <= 4:
            return "1-4"
        elif umur <= 9:
            return "5-9"
        elif umur <= 14:
            return "10-14"
        elif umur <= 19:
            return "15-19"
        elif umur <= 44:
            return "20-44"
        elif umur <= 54:
            return "45-54"
        elif umur <= 59:
            return "55-59"
        elif umur <= 69:
            return "60-69"
        else:
            return "70+"