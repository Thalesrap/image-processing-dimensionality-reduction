import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import numpy as np
import os

def load_image(path):
    """Carrega a imagem usando matplotlib."""
    return mpimg.imread(path)

def to_grayscale(img_rgb):
    """
    Converte uma imagem RGB para tons de cinza manualmente.
    Fórmula de Luminância: Y = 0.299R + 0.587G + 0.114B
    """
    # Se a imagem já for cinza ou tiver canal alpha, lidamos com isso
    if len(img_rgb.shape) < 3:
        return img_rgb
    
    # Extrair canais
    r = img_rgb[:, :, 0]
    g = img_rgb[:, :, 1]
    b = img_rgb[:, :, 2]
    
    # Aplicar pesos de luminância
    img_gray = 0.299 * r + 0.587 * g + 0.114 * b
    
    return img_gray

def to_binary(img_gray, threshold=128):
    """
    Converte uma imagem em tons de cinza para binária manualmente.
    Valores acima do threshold tornam-se 255 (branco), abaixo tornam-se 0 (preto).
    """
    # Normalizar para 0-255 se necessário (matplotlib as vezes carrega 0-1)
    if img_gray.max() <= 1.0:
        img_gray = img_gray * 255
        
    # Criar matriz de zeros com mesmo formato
    img_binary = np.zeros_like(img_gray)
    
    # Aplicar limiarização
    img_binary[img_gray >= threshold] = 255
    img_binary[img_gray < threshold] = 0
    
    return img_binary

def save_and_show(original, gray, binary, output_dir):
    """Salva os resultados e exibe a comparação."""
    os.makedirs(output_dir, exist_ok=True)
    
    # Salvar arquivos
    plt.imsave(os.path.join(output_dir, 'gray_apple.jpg'), gray, cmap='gray')
    plt.imsave(os.path.join(output_dir, 'binary_apple.jpg'), binary, cmap='gray')
    
    # Criar visualização comparativa
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    axes[0].imshow(original)
    axes[0].set_title('Original (RGB)')
    axes[0].axis('off')
    
    axes[1].imshow(gray, cmap='gray')
    axes[1].set_title('Tons de Cinza')
    axes[1].axis('off')
    
    axes[2].imshow(binary, cmap='gray')
    axes[2].set_title('Binária (P&B)')
    axes[2].axis('off')
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'comparison.png'))
    print(f"Imagens salvas em: {output_dir}")

if __name__ == "__main__":
    input_path = "/home/ubuntu/upload/Red_Apple.jpg"
    output_dir = "/home/ubuntu/output_images"
    
    # 1. Carregar
    img = load_image(input_path)
    
    # 2. Processar para Cinza
    gray = to_grayscale(img)
    
    # 3. Processar para Binário (usando a imagem em cinza como base para facilitar)
    binary = to_binary(gray, threshold=150) # Ajustado threshold para a maçã
    
    # 4. Salvar e Mostrar
    save_and_show(img, gray, binary, output_dir)
