import requests

payload = {
    "input": [
        'DU-4475',
        'BRCA',
        2037,
        'GSK343',
        'EZH2',
        'Chromatin histone methylation',
        0.010005,
        10.0,
        0.85065,
        0.135214,
        -2.172142
    ]
}

res = requests.post("http://localhost:5000/predict", json=payload)
print(res.json())
