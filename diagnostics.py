from probability4e import *

T, F = True, False


class Diagnostics:
    """ Use a Bayesian network to diagnose between three lung diseases """

    def __init__(self):
        self.net = BayesNet([
            ('Asia', '', 0.01),
            ('Smoking', '', 0.5),
            ('Tuberculosis', 'Asia', {T: 0.05, F: 0.01}),
            ('LungCancer', 'Smoking', {T: 0.1, F: 0.01}),
            ('Bronchitis', 'Smoking', {T: 0.6, F: 0.3}),
            ('TBorCancer', 'Tuberculosis LungCancer',
             {(T, T): 1.0, (T, F): 1.0, (F, T): 1.0, (F, F): 0.0}),
            ('XrayResult', 'TBorCancer', {T: 0.99, F: 0.05}),
            ('Dyspnea', 'TBorCancer Bronchitis',
             {(T, T): 0.9, (T, F): 0.7, (F, T): 0.8, (F, F): 0.1}),
        ])

    def diagnose(self, asia, smoking, xray, dyspnea):
        evidence = {}
        if asia != "NA":
            evidence['Asia'] = (asia == "Yes")
        if smoking != "NA":
            evidence['Smoking'] = (smoking == "Yes")
        if xray != "NA":
            evidence['XrayResult'] = (xray == "Abnormal")
        if dyspnea != "NA":
            evidence['Dyspnea'] = (dyspnea == "Present")

        diseases = {
            'TB': 'Tuberculosis',
            'Cancer': 'LungCancer',
            'Bronchitis': 'Bronchitis',
        }

        best_name = None
        best_prob = -1.0
        for label, var in diseases.items():
            dist = enumeration_ask(var, evidence, self.net)
            prob = dist[T]
            if prob > best_prob:
                best_prob = prob
                best_name = label

        return [best_name, best_prob]
