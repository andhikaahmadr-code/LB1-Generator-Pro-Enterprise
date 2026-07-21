import re


class UmurParser:

    @staticmethod
    def classify(text):

        if text is None:
            return None

        text = str(text).strip().lower()

        angka = re.findall(r"\d+", text)

        if not angka:
            return None

        umur = int(angka[0])

        if "hr" in text or "hari" in text:

            if umur <= 7:
                return "0_7"

            return "8_28"

        if "bl" in text:
            return "LT1"

        if "th" in text or "tahun" in text:

            if umur <= 4:
                return "1_4"

            elif umur <= 9:
                return "5_9"

            elif umur <= 14:
                return "10_14"

            elif umur <= 19:
                return "15_19"

            elif umur <= 44:
                return "20_44"

            elif umur <= 59:
                return "45_59"

            return "GT59"

        return None