import requests

url = "http://127.0.0.1:5000/predict"

# coloque o caminho de uma imagem sua aqui
file_path = "dataset/carro/carro2.jpg"

with open(file_path, "rb") as f:
    files = {"file": f}
    response = requests.post(url, files=files)

print(response.json())