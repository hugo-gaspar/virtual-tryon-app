from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from PIL import Image, ImageDraw, ImageFont
import io
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

app = FastAPI(title="Virtual Try-On API")

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuration de Google Generative AI
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    print("⚠️  ATTENTION: GOOGLE_API_KEY non trouvée dans .env")
else:
    print(f"✅ API Key configurée: {GOOGLE_API_KEY[:10]}...")

@app.get("/")
async def root():
    return {
        "message": "Virtual Try-On API",
        "version": "1.0.0",
        "status": "running"
    }

@app.post("/api/tryon")
async def virtual_tryon(
    person_image: UploadFile = File(...),
    clothing_image: UploadFile = File(...)
):
    """
    Endpoint principal pour le virtual try-on.
    """
    try:
        print(f"📥 Réception de person_image: {person_image.filename}")
        print(f"📥 Réception de clothing_image: {clothing_image.filename}")
        
        # Lire les images
        person_bytes = await person_image.read()
        clothing_bytes = await clothing_image.read()
        
        print(f"📊 Taille person_image: {len(person_bytes)} bytes")
        print(f"📊 Taille clothing_image: {len(clothing_bytes)} bytes")
        
        # Convertir en objets PIL Image
        person_img = Image.open(io.BytesIO(person_bytes))
        clothing_img = Image.open(io.BytesIO(clothing_bytes))
        
        print(f"✅ Images chargées: {person_img.size} et {clothing_img.size}")
        
        # Convertir en RGB si nécessaire
        if person_img.mode not in ['RGB', 'RGBA']:
            person_img = person_img.convert('RGB')
        if clothing_img.mode not in ['RGB', 'RGBA']:
            clothing_img = clothing_img.convert('RGB')
        
        # Créer l'image composite
        print("🎨 Création de l'image composite...")
        result_image = create_composite_image(person_img, clothing_img)
        
        print("✅ Image composite créée avec succès!")
        
        # Convertir le résultat en bytes
        img_byte_arr = io.BytesIO()
        result_image.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        
        print("📤 Envoi de l'image résultat...")
        
        return StreamingResponse(
            img_byte_arr,
            media_type="image/png",
            headers={
                "Content-Disposition": "attachment; filename=tryon_result.png"
            }
        )
        
    except Exception as e:
        print(f"❌ ERREUR: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Erreur: {str(e)}")

def create_composite_image(person_img: Image.Image, clothing_img: Image.Image) -> Image.Image:
    """
    Crée une image composite pour démonstration.
    """
    try:
        # Redimensionner les images
        target_height = 600
        
        # Image de la personne
        person_ratio = person_img.width / person_img.height
        person_new_width = int(target_height * person_ratio)
        person_resized = person_img.resize((person_new_width, target_height), Image.Resampling.LANCZOS)
        
        # Image du vêtement (plus petit)
        clothing_height = int(target_height * 0.4)
        clothing_ratio = clothing_img.width / clothing_img.height
        clothing_new_width = int(clothing_height * clothing_ratio)
        clothing_resized = clothing_img.resize((clothing_new_width, clothing_height), Image.Resampling.LANCZOS)
        
        # Créer l'image finale
        padding = 30
        total_width = person_new_width + clothing_new_width + (padding * 3)
        result = Image.new('RGB', (total_width, target_height), color='#f0f0f0')
        
        # Coller l'image de la personne
        result.paste(person_resized, (padding, 0))
        
        # Coller l'image du vêtement (centré verticalement)
        clothing_y = (target_height - clothing_height) // 2
        result.paste(clothing_resized, (person_new_width + padding * 2, clothing_y))
        
        # Ajouter un titre simple
        draw = ImageDraw.Draw(result)
        
        # Dessiner un rectangle pour le texte
        text_x = person_new_width + padding * 2
        text_y = 30
        
        # Essayer d'ajouter du texte (si la police existe)
        try:
            font = ImageFont.truetype("arial.ttf", 20)
        except:
            # Utiliser la police par défaut si arial n'existe pas
            font = ImageFont.load_default()
        
        # Textes simples
        texts = [
            "Virtual Try-On Demo",
            "",
            "Version: Demo Composite",
            "",
            "Pour un vrai try-on:",
            "-> Voir GUIDE_AMELIORATION.md",
            "-> Integrer IDM-VTON",
        ]
        
        y_position = text_y + clothing_height + 40
        for text in texts:
            try:
                draw.text((text_x, y_position), text, fill='#333333', font=font)
                y_position += 25
            except:
                # Si le texte échoue, continuer sans
                pass
        
        print("✅ Image composite créée!")
        return result
        
    except Exception as e:
        print(f"❌ Erreur dans create_composite_image: {e}")
        # En cas d'erreur, retourner une image simple
        simple_img = Image.new('RGB', (800, 600), color='white')
        draw = ImageDraw.Draw(simple_img)
        try:
            draw.text((50, 250), "Erreur de traitement d'image", fill='black')
            draw.text((50, 280), str(e), fill='red')
        except:
            pass
        return simple_img

@app.get("/api/health")
async def health_check():
    """Vérifier l'état de santé de l'API"""
    return {
        "status": "healthy",
        "api_key_configured": GOOGLE_API_KEY is not None
    }

if __name__ == "__main__":
    import uvicorn
    print("🚀 Démarrage du serveur Virtual Try-On...")
    uvicorn.run(app, host="0.0.0.0", port=8000)

