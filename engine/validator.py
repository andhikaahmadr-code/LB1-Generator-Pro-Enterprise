class Validator:

    @staticmethod
    def valid(patient):

        if patient.icd10 == "":
            return False

        if patient.jk == "":
            return False

        return True