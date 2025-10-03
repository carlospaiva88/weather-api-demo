import requests 
from cachetools import TTLCache, cached
from typing import List, Dict, Optional

IMPA_LOCATIONS_URL = "https://api.ipma.pt/open-data/distrits-islands.json"

# Cache da lista de localities por 12 horas (43200s)
_locations_cache = TTLCache(maxsize=1, ttl=43200)

def _fetch_json(url: str, timeout: int = 8) -> Dict:
    resp = requests.get(url, timeout=timeout)
    resp.raise_for_status()
    return resp.json()

@cached(_locations_cache)
def fetch_locations() -> List[Dict]:
    """
    Retorna a lista de locais a partir do ficheiro distrits-islands.json
    Cada item tem (entre outros) campos: globalIdLocal, local, idDistrito, idConcelho, latitude, longitude
    """
    j = _fetch_json(IMPA_LOCATIONS_URL)

    if isinstance(j, dict) and "data" in j:
        return j["data"]
    if isinstance(j, list):
        return j
    #fallback: procurando chaves comuns
    return j.get("locations", []) if isinstance(j, dict) else []

def find_location_by_localid(local_id: int) -> Optional[Dict]:
    locs = fetch_locations()
    for it in locs:
        try:
            if int(it.get("globalIdLocal", -1)) == int(local_id):
                return it
        except Exception:
            continue
    return None




def resolve_localid_by_names(district: Optional[str], locality: Optional[str]) -> Optional[int]:
    """
    Resolve localId através de busca por district + locality.
    Estratégia:
      - se district e locality fornecidos: procuramos items onde BOTH sejam substring (case-insensitive)
      - se só locality: procuramos items onde locality seja substring do campo 'local'
      - devolvemos o primeiro match mais "forte" (exact match first)
    """
   
    if not locality and not district:
        return None

    locality_q = (locality or "").strip().lower()
    district_q = (district or "").strip().lower()

    locs = fetch_locations()

    # prioridade: exact match
    if locality_q:
        for it in locs:
            local_name = (it.get("local") or "").strip().lower()
            if local_name == locality_q:
                # valida distrito apenas se fornecido
                if not district_q or district_q in local_name:
                    return int(it["globalIdLocal"])

    # substring match
    for it in locs:
        local_name = (it.get("local") or "").lower()
        if locality_q and locality_q in local_name:
            if not district_q or district_q in local_name:
                return int(it["globalIdLocal"])

    # fallback: só distrito
    if district_q and not locality_q:
        for it in locs:
            if district_q in (it.get("local") or "").lower():
                return int(it["globalIdLocal"])

    return None
   
     
    if not locality and not district:
         return None
     
    locality_q = (locality or "").strip().lower()
    district_q = (district or "").strip().lower()

    locs = fetch_locations()
     # prioridade: exact match em local(case-insensitive)
    if locality_q:
        for it in locs:
            if(it.get("local") or "").strip().lower() == locality_q:
                # se district fornenico validar tambem
                if not district_q or district_q in (it.get("idDistrito")or "") or district_q in (it.get("local")or "").lower():
                    return int(it["globalIdLocal"])
                     

    # agora, both substrings presentes
    for it in locs:
        local_name = (it.get("local") or "").lower()
        # alguns registro mostram "Local, Regiao" -> permitimos substring
        if locality_q and locality_q in local_name:
            if district_q:
                #tentar combinar district com local ou idDistrito se tiver disponivel como nome
                if district_q in local_name:
                    return int(it["globalIdLocal"])
                # se idDistrito for numero, permitimos comparar com string
                if str(it.get("idDistrito", "")).lower() == district_q:
                    return int(it["globalIdLocal"])
                else:
                    return int(it["globalIdLocal"])
                
    # fallback: se só district fornecido procura pelo district substring no campo 'local'
    if district_q and not locality_q:
         for it in locs:
             if district_q in (it.get["local"] or "").lower():
                return int(it["globalIdLocal"])
    return None

def list_locations(limit: int = 100, offset: int = 0) -> List[Dict]:
    locs = fetch_locations()
    return locs[offset: offset + limit]