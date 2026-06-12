# Deep Dive: VGG vs. ResNet

## 1. La Filosofía VGG
VGG (de Visual Geometry Group) popularizó el uso de filtros pequeños de $3 \times 3$ apilados. 
- **Idea Clave:** Dos capas de $3 \times 3$ tienen el mismo "campo receptivo" que una de $5 \times 5$, pero con menos parámetros y más no-linealidades (más funciones ReLU).
- **Limitación:** Al llegar a 16 o 19 capas, el rendimiento se estanca por la dificultad de transmitir el gradiente.

## 2. El Bloque Residual (ResNet)
En lugar de intentar aprender una función directa $H(x)$, ResNet intenta aprender el **residuo** $F(x) = H(x) - x$.
- **Arquitectura:** $Output = \text{ReLU}(F(x) + x)$.
- **Ventaja:** Si $F(x)$ tiende a cero (la capa no aprende nada), la red se comporta como una identidad, preservando el conocimiento de capas anteriores.

## 3. Comparativa Técnica
| Característica | VGG-Like | ResNet-Like |
| :--- | :--- | :--- |
| **Flujo de datos** | Secuencial (Plain) | Con saltos (Shortcuts) |
| **Filtros** | Aumentan al doble tras cada pooling | Bloques con filtros constantes |
| **Capas** | Limitadas por degradación | Escalables (152+ capas) |
