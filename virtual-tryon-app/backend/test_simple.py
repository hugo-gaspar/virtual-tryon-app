from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from PIL import Image
import io

app = FastAPI()

# CORS très permissif
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    print("✅ Requête GET / reçue")
    return {"status": "OK", "message": "Serveur Virtual Try-On FONCTIONNE!"}

@app.post("/api/tryon")
async def tryon(person_image: UploadFile, clothing_image: UploadFile):
    print("\n" + "="*60)
    print("🎯 REQUÊTE REÇUE !")
    print("="*60)
    
    try:
        # 1. Lire les fichiers
        print("1️⃣ Lecture des fichiers...")
        person_data = await person_image.read()
        clothing_data = await clothing_image.read()
        print(f"   ✅ Personne: {len(person_data)} bytes")
        print(f"   ✅ Vêtement: {len(clothing_data)} bytes")
        
        # 2. Ouvrir les images
        print("2️⃣ Ouverture des images...")
        img1 = Image.open(io.BytesIO(person_data)).convert('RGB')
        img2 = Image.open(io.BytesIO(clothing_data)).convert('RGB')
        print(f"   ✅ Dimensions: {img1.size} et {img2.size}")
        
        # 3. Redimensionner
        print("3️⃣ Redimensionnement...")
        img1 = img1.resize((400, 500))
        img2 = img2.resize((400, 500))
        print("   ✅ Redimensionnement OK")
        
        # 4. Créer image combinée (côte à côte)
        print("4️⃣ Création de l'image finale...")
        result = Image.new('RGB', (820, 500), color='white')
        result.paste(img1, (10, 0))
        result.paste(img2, (410, 0))
        print("   ✅ Image créée")
        
        # 5. Convertir en bytes
        print("5️⃣ Conversion en bytes...")
        buffer = io.BytesIO()
        result.save(buffer, format='PNG')
        buffer.seek(0)
        print("   ✅ Conversion OK")
        
        print("="*60)
        print("🎉 SUCCÈS ! Envoi de l'image...")
        print("="*60 + "\n")
        
        return Response(content=buffer.getvalue(), media_type="image/png")
        
    except Exception as e:
        print("\n" + "="*60)
        print(f"❌ ERREUR: {e}")
        print("="*60 + "\n")
        import traceback
        traceback.print_exc()
        return Response(content=str(e), status_code=500)

if __name__ == "__main__":
    import uvicorn
    print("="*60)
    print("🚀 SERVEUR TEST DÉMARRÉ SUR PORT 8001")
    print("="*60)
    uvicorn.run(app, host="0.0.0.0", port=8001, log_level="info")

