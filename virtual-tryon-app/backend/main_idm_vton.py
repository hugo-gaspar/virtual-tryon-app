from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from PIL import Image
import io
import os
from dotenv import load_dotenv
import replicate
import requests

# Charger les variables d'environnement
load_dotenv()

app = FastAPI(title="Virtual Try-On API with IDM-VTON")

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuration Replicate
REPLICATE_API_TOKEN = os.getenv("REPLICATE_API_TOKEN")

@app.get("/")
def home():
    return {
        "status": "OK",
        "message": "Virtual Try-On avec IDM-VTON",
        "replicate_configured": REPLICATE_API_TOKEN is not None and REPLICATE_API_TOKEN != "votre_token_replicate_ici"
    }

@app.post("/api/tryon")
async def virtual_tryon(person_image: UploadFile, clothing_image: UploadFile):
    print("\n" + "="*70)
    print("🎯 REQUÊTE VIRTUAL TRY-ON AVEC IDM-VTON")
    print("="*70)
    
    try:
        # Vérifier que le token Replicate est configuré
        if not REPLICATE_API_TOKEN or REPLICATE_API_TOKEN == "votre_token_replicate_ici":
            print("❌ Token Replicate non configuré!")
            raise HTTPException(
                status_code=500,
                detail="Token Replicate non configuré. Ajoutez REPLICATE_API_TOKEN dans le fichier .env"
            )
        
        print("✅ Token Replicate configuré")
        
        # Lire les images
        print("1️⃣ Lecture des images...")
        person_bytes = await person_image.read()
        clothing_bytes = await clothing_image.read()
        print(f"   ✅ Personne: {len(person_bytes)} bytes")
        print(f"   ✅ Vêtement: {len(clothing_bytes)} bytes")
        
        # Convertir en objets PIL pour validation
        print("2️⃣ Validation des images...")
        person_img = Image.open(io.BytesIO(person_bytes))
        clothing_img = Image.open(io.BytesIO(clothing_bytes))
        print(f"   ✅ Dimensions: {person_img.size} et {clothing_img.size}")
        
        # Préparer les images pour Replicate (en bytes)
        person_io = io.BytesIO(person_bytes)
        clothing_io = io.BytesIO(clothing_bytes)
        
        print("3️⃣ Envoi à IDM-VTON via Replicate...")
        print("   ⏳ Cela peut prendre 20-60 secondes...")
        
        # Appeler IDM-VTON via Replicate
        output = replicate.run(
            "cuuupid/idm-vton:c871bb9b046607b680449ecbae55fd8c6d945e0a1948644bf2361b3d021d3ff4",
            input={
                "crop": False,
                "seed": 42,
                "steps": 30,
                "category": "upper_body",
                "force_dc": False,
                "garm_img": clothing_io,
                "human_img": person_io,
                "mask_only": False,
                "garment_des": "high quality garment"
            }
        )
        
        print("   ✅ IDM-VTON a terminé le traitement!")
        
        # Télécharger l'image résultat
        print("4️⃣ Téléchargement du résultat...")
        if isinstance(output, list) and len(output) > 0:
            result_url = output[0]
        else:
            result_url = output
            
        print(f"   📥 URL du résultat: {result_url}")
        
        response = requests.get(result_url)
        response.raise_for_status()
        
        result_bytes = response.content
        print(f"   ✅ Image téléchargée: {len(result_bytes)} bytes")
        
        print("="*70)
        print("🎉 SUCCÈS ! Try-on photorealiste créé !")
        print("="*70 + "\n")
        
        return Response(content=result_bytes, media_type="image/png")
        
    except replicate.exceptions.ReplicateError as e:
        print("\n" + "="*70)
        print(f"❌ ERREUR REPLICATE: {e}")
        print("="*70 + "\n")
        raise HTTPException(status_code=500, detail=f"Erreur Replicate: {str(e)}")
        
    except Exception as e:
        print("\n" + "="*70)
        print(f"❌ ERREUR: {e}")
        print("="*70 + "\n")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "replicate_configured": REPLICATE_API_TOKEN is not None and REPLICATE_API_TOKEN != "votre_token_replicate_ici"
    }

if __name__ == "__main__":
    import uvicorn
    print("="*70)
    print("🚀 SERVEUR VIRTUAL TRY-ON AVEC IDM-VTON")
    print("="*70)
    if REPLICATE_API_TOKEN and REPLICATE_API_TOKEN != "votre_token_replicate_ici":
        print("✅ Token Replicate configuré")
    else:
        print("⚠️  ATTENTION: Token Replicate non configuré!")
        print("   Ajoutez REPLICATE_API_TOKEN dans backend/.env")
    print("="*70)
    uvicorn.run(app, host="0.0.0.0", port=8001, log_level="info")

