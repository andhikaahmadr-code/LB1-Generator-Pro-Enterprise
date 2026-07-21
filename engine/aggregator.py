from collections import defaultdict

from engine.icd_mapper import ICDMapper


class Aggregator:

    def aggregate(self, patients):

        hasil = {}

        for p in patients:

            master = ICDMapper.map(p.icd10)

            if master is None:
                continue

            nomor = master["nomor"]

            if nomor not in hasil:

                hasil[nomor] = {

                    "nomor": nomor,

                    "nama": master["nama"],

                    "icd10": master["icd10"],

                    "umur": defaultdict(int),

                    "baru_l": 0,
                    "baru_p": 0,

                    "lama_l": 0,
                    "lama_p": 0,

                    "jumlah_baru": 0,
                    "jumlah_lama": 0,

                    "total": 0

                }

            row = hasil[nomor]

            row["umur"][p.umur_group] += 1

            if str(p.status).upper() == "BARU":

                if p.jk == "L":
                    row["baru_l"] += 1
                else:
                    row["baru_p"] += 1

            else:

                if p.jk == "L":
                    row["lama_l"] += 1
                else:
                    row["lama_p"] += 1

            row["jumlah_baru"] = row["baru_l"] + row["baru_p"]
            row["jumlah_lama"] = row["lama_l"] + row["lama_p"]
            row["total"] += 1

        return sorted(
            hasil.values(),
            key=lambda x: x["nomor"]
        )