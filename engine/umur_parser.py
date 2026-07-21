import re


class UmurParser:

    @staticmethod
    def classify(umur):

        """
        Mengembalikan kategori umur LB1.

        Contoh input:
        5 Hr
        20 Hr
        8 Bln
        11 Bln
        2 Th
        71 Th
        """

        if umur is None:
            return None

        text = str(umur).strip().lower()

        angka = re.findall(r"\d+", text)

        if not angka:
            return None

        nilai = int(angka[0])

        # ------------------------
        # Hari
        # ------------------------
        if "hr" in text or "hari" in text:

            if nilai <= 7:
                return "0_7"

            if nilai <= 28:
                return "8_28"

            return "LT1"

        # ------------------------
        # Bulan
        # ------------------------
        if "bl" in text or "bulan" in text:
            return "LT1"

        # ------------------------
        # Tahun
        # ------------------------
        if "th" in text or "tahun" in text:

            if nilai <= 4:
                return "1_4"

            elif nilai <= 9:
                return "5_9"

            elif nilai <= 14:
                return "10_14"

            elif nilai <= 19:
                return "15_19"

            elif nilai <= 44:
                return "20_44"

            elif nilai <= 59:
                return "45_59"

            else:
                return "GT59"

        return None