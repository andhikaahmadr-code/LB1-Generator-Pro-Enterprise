from dataclasses import dataclass


@dataclass
class RawPatient:

    no_rm: str = ""

    nama: str = ""

    jk: str = ""

    umur: int = 0

    umur_group: str = ""

    alamat: str = ""

    status: str = ""

    icd10: str = ""

    diagnosa: str = ""

    dokter: str = ""