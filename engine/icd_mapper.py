from master.lb1_master import LB1_MASTER


class ICDMapper:

    @staticmethod
    def map(icd):

        if icd is None:
            return None

        icd = str(icd).strip().upper()

        # ==========================
        # Cari exact di daftar kode
        # ==========================
        for master in LB1_MASTER.values():

            if icd in master["kode"]:
                return {
                    "nomor": master["nomor"],
                    "nama": master["nama"],
                    "icd10": master["kode"][0]
                }

        # ==========================
        # Cari prefix
        # contoh J06.8 -> J06
        # ==========================

        prefix = icd.split(".")[0]

        for master in LB1_MASTER.values():

            for kode in master["kode"]:

                if kode.startswith(prefix):

                    return {
                        "nomor": master["nomor"],
                        "nama": master["nama"],
                        "icd10": master["kode"][0]
                    }

        return {
            "nomor": 999,
            "nama": "LAIN-LAIN",
            "icd10": icd
        }