def search_by_disease(patients, disease):
    result = []
    for patient in patients:
        if patient["Disease"].lower() == disease.lower():
            result.append(patient["Name"])
    return result