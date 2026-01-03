from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from PIL import Image
import io

app = FastAPI(title="Virtual Try-On API - Simple")

# Configuration CORS améliorée
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001", "http://localhost:3000", "http://127.0.0.1:3001", "*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"]
)

@app.get("/")
async def root():
    return {"message": "API fonctionne!", "status": "OK"}

@app.post("/api/tryon")
async def virtual_tryon(
    person_image: UploadFile = File(...),
    clothing_image: UploadFile = File(...)
):
    try:
        print("=" * 50)
        print("DEBUT DU TRAITEMENT")
        print(f"Fichier personne: {person_image.filename}")
        print(f"Fichier vetement: {clothing_image.filename}")
        
        # Lire les images
        person_bytes = await person_image.read()
        clothing_bytes = await clothing_image.read()
        
        print(f"Taille personne: {len(person_bytes)} bytes")
        print(f"Taille vetement: {len(clothing_bytes)} bytes")
        
        # Ouvrir les images
        person_img = Image.open(io.BytesIO(person_bytes))
        clothing_img = Image.open(io.BytesIO(clothing_bytes))
        
        print(f"Dimensions personne: {person_img.size}")
        print(f"Dimensions vetement: {clothing_img.size}")
        
        # Convertir en RGB
        if person_img.mode != 'RGB':
            person_img = person_img.convert('RGB')
        if clothing_img.mode != 'RGB':
            clothing_img = clothing_img.convert('RGB')
        
        print("Conversion RGB OK")
        
        # Créer une image simple (juste mettre les deux côte à côte)
        width1, height1 = person_img.size
        width2, height2 = clothing_img.size
        
        # Redimensionner pour même hauteur
        new_height = 500
        new_width1 = int(width1 * new_height / height1)
        new_width2 = int(width2 * new_height / height2)
        
        person_resized = person_img.resize((new_width1, new_height))
        clothing_resized = clothing_img.resize((new_width2, new_height))
        
        print("Redimensionnement OK")
        
        # Créer image finale
        total_width = new_width1 + new_width2 + 20
        result = Image.new('RGB', (total_width, new_height), color='white')
        
        result.paste(person_resized, (0, 0))
        result.paste(clothing_resized, (new_width1 + 20, 0))
        
        print("Collage OK")
        
        # Sauvegarder en bytes
        img_bytes = io.BytesIO()
        result.save(img_bytes, format='PNG')
        img_bytes.seek(0)
        
        print("Sauvegarde OK")
        print("FIN DU TRAITEMENT")
        print("=" * 50)
        
        return StreamingResponse(
            img_bytes,
            media_type="image/png"
        )
        
    except Exception as e:
        print("=" * 50)
        print(f"ERREUR: {str(e)}")
        print("=" * 50)
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    print("🚀 Serveur SIMPLE démarré sur port 8001")
    uvicorn.run(app, host="0.0.0.0", port=8001)

