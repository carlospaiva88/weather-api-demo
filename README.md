
##  Instalação

```bash
git clone https://github.com/carlospaiva88/weather-api-demo.git
cd weather-api-demo

python3 -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt
```

##  Executar com Docker

### Build da imagem

```bash
docker build -t weather-api .
```

### Rodar Container

```bash
docker run -d -p 8000:8000 weather-api

```
### A API estará disponível em:

```
http://127.0.0.1:8000

```

## Executar com Docker Compose

- Com o projeto clonado, pode rodar usando o docker compose (ou docker-compose, dependendo da instalação):

```bash
# subir a aplicação
docker compose up --build

# ou em background
docker compose up --build -d

# parar os containers
docker compose down
```

#### A API estará disponível em:

```
 http://127.0.0.1:8000

```

##  Executar a aplicação(local)
```
uvicorn main:app --reload

```
#### A API estará disponível em:

```
 http://127.0.0.1:8000

```

## Exemplos de Chamadas

#### Ping

```
GET /ping
{"message": "pong"}

```

#### Listar localidades

```
GET /locations?limit=5&offset=0

```

#### Previsão crua (raw)

```
GET /forecast/raw?localId=1110600

```

#### Previsão formatada por localId

```
GET /forecast?localId=1110600

```

#### Previsão por distrito e localidade

```
GET /forecast?district=Lisboa&locality=Lisboa

```

## Notas

- Fonte dos dados: [IPMA Open Data](https://api.ipma.pt)

- Os dados são atualizados periodicamente pelo IPMA

- Este projeto é apenas para fins de estudo/desafio técnico

## Evidencias

![Evidencia 1](/Evidencias/evidencia-forecast.png)
![Evidencia 1](/Evidencias/evidencia-localid.png)
![Evidencia 1](/Evidencias/evidencia-locations-limit.png)
![Evidencia 1](/Evidencias/evidencias-district.png)
![Evidencia 1](/Evidencias/evidencias-locality.png)