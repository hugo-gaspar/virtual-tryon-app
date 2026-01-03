import { useState } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [personImage, setPersonImage] = useState(null)
  const [clothingImage, setClothingImage] = useState(null)
  const [personPreview, setPersonPreview] = useState(null)
  const [clothingPreview, setClothingPreview] = useState(null)
  const [resultImage, setResultImage] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handlePersonImageChange = (e) => {
    const file = e.target.files[0]
    if (file) {
      setPersonImage(file)
      setPersonPreview(URL.createObjectURL(file))
      setError(null)
    }
  }

  const handleClothingImageChange = (e) => {
    const file = e.target.files[0]
    if (file) {
      setClothingImage(file)
      setClothingPreview(URL.createObjectURL(file))
      setError(null)
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    
    if (!personImage || !clothingImage) {
      setError('Veuillez télécharger les deux images')
      return
    }

    setLoading(true)
    setError(null)
    setResultImage(null)

    const formData = new FormData()
    formData.append('person_image', personImage)
    formData.append('clothing_image', clothingImage)
    
    console.log('📦 FormData créé:', {
      person: personImage.name,
      clothing: clothingImage.name
    })

    try {
      console.log('🚀 Envoi de la requête au backend sur http://localhost:8001/api/tryon')
      const response = await axios.post('http://localhost:8001/api/tryon', formData, {
        responseType: 'blob'
      })
      console.log('✅ Réponse reçue du backend!', response.status)

      const imageUrl = URL.createObjectURL(response.data)
      setResultImage(imageUrl)
      console.log('✅ Image affichée avec succès!')
    } catch (err) {
      console.error('❌ Erreur complète:', err)
      console.error('❌ Response:', err.response)
      setError(err.response?.data?.detail || err.message || 'Une erreur est survenue lors du traitement')
    } finally {
      setLoading(false)
    }
  }

  const handleReset = () => {
    setPersonImage(null)
    setClothingImage(null)
    setPersonPreview(null)
    setClothingPreview(null)
    setResultImage(null)
    setError(null)
  }

  return (
    <div className="App">
      <div className="container">
        <header>
          <h1>👕 Virtual Try-On</h1>
          <p>Essayez virtuellement des vêtements avec l'IA</p>
        </header>

        <form onSubmit={handleSubmit} className="upload-section">
          <div className="upload-grid">
            <div className="upload-card">
              <h3>📸 Votre Photo</h3>
              <div className="image-preview">
                {personPreview ? (
                  <img src={personPreview} alt="Preview" />
                ) : (
                  <div className="placeholder">
                    <span>Cliquez pour télécharger</span>
                  </div>
                )}
              </div>
              <input
                type="file"
                accept="image/*"
                onChange={handlePersonImageChange}
                id="person-upload"
                className="file-input"
              />
              <label htmlFor="person-upload" className="upload-btn">
                Choisir une photo
              </label>
            </div>

            <div className="upload-card">
              <h3>👔 Vêtement</h3>
              <div className="image-preview">
                {clothingPreview ? (
                  <img src={clothingPreview} alt="Preview" />
                ) : (
                  <div className="placeholder">
                    <span>Cliquez pour télécharger</span>
                  </div>
                )}
              </div>
              <input
                type="file"
                accept="image/*"
                onChange={handleClothingImageChange}
                id="clothing-upload"
                className="file-input"
              />
              <label htmlFor="clothing-upload" className="upload-btn">
                Choisir un vêtement
              </label>
            </div>
          </div>

          {error && (
            <div className="error-message">
              ⚠️ {error}
            </div>
          )}

          <div className="action-buttons">
            <button 
              type="submit" 
              className="btn-primary"
              disabled={loading || !personImage || !clothingImage}
            >
              {loading ? '⏳ Traitement en cours...' : '✨ Essayer le vêtement'}
            </button>
            {(personImage || clothingImage) && (
              <button 
                type="button" 
                className="btn-secondary"
                onClick={handleReset}
              >
                🔄 Recommencer
              </button>
            )}
          </div>
        </form>

        {resultImage && (
          <div className="result-section">
            <h2>🎉 Résultat</h2>
            <div className="result-image">
              <img src={resultImage} alt="Try-on result" />
            </div>
            <a 
              href={resultImage} 
              download="virtual-tryon-result.png"
              className="download-btn"
            >
              ⬇️ Télécharger l'image
            </a>
          </div>
        )}

        <footer>
          <p>Propulsé par Google Nano Banana Pro & Gemini AI</p>
        </footer>
      </div>
    </div>
  )
}

export default App

