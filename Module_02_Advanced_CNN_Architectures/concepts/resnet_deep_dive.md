# Deep Dive: La Arquitectura Residual (ResNet)
**Perspectiva para Ingenieros Físicos**

Este documento detalla la lógica matemática y física detrás de las Redes Residuales, diseñado para reconstruir conceptos desde la base teórica hasta la implementación arquitectónica.

---

## 1. El Problema: Degradación vs. Desvanecimiento
En sistemas lineales, apilar operadores es trivial. En sistemas no-lineales (Deep Learning), apilar capas $\sigma(W \cdot x)$ introduce dos problemas críticos:

### A. Desvanecimiento del Gradiente (Vanishing Gradient)
Matemáticamente, durante el entrenamiento usamos la regla de la cadena para calcular el gradiente de la función de pérdida $\mathcal{L}$ respecto a los pesos de la primera capa $W_1$. Aquí entra en juego el **Jacobiano**:

**Recordatorio Técnico: El Jacobiano**
El Jacobiano $\mathbf{J}$ de una función vectorial $\mathbf{f}: \mathbb{R}^n \to \mathbb{R}^m$ es la matriz de todas sus derivadas parciales de primer orden: $J_{ij} = \frac{\partial f_i}{\partial x_j}$. En Deep Learning, cada capa es un operador cuyo Jacobiano mide cómo cambia la salida respecto a la entrada.

La regla de la cadena para $L$ capas se expresa como un producto de Jacobianos:
$$\frac{\partial \mathcal{L}}{\partial h_0} = \frac{\partial \mathcal{L}}{\partial h_L} \prod_{i=0}^{L-1} \mathbf{J}_{i+1,i}$$

Si cada Jacobiano $\mathbf{J}$ tiene autovalores menores a 1, el producto tiende a **cero exponencialmente** con la profundidad $L$. La red deja de aprender.

### B. El Problema de la Degradación (The Soul of ResNet)
Incluso con técnicas para evitar que el gradiente muera (como Batch Normalization), se observó que al aumentar la profundidad, el error de entrenamiento **aumentaba**. 
*   **Intuición Física:** Un sistema con 56 grados de libertad (capas) debería poder representar cualquier función que uno de 20 grados de libertad represente (simplemente haciendo que las 36 capas extra sean la función Identidad). 
*   **Realidad:** Los optimizadores basados en gradiente tienen dificultades extremas para encontrar el estado de "Identidad" en una cadena de funciones no lineales $\sigma(W \cdot x)$.

---

## 2. La Solución: El Mapeo Residual
En lugar de forzar a las capas a aprender el mapeo deseado $H(x)$, las forzamos a aprender el **residuo** $F(x)$:
$$H(x) = F(x) + x$$

### Definiciones:
- **$x$**: Vector de estado de entrada (input tensor).
- **$F(x)$**: Transformación no lineal (generalmente dos convoluciones con ReLU).
- **$+$**: Operador de suma elemental (element-wise addition).
- **$H(x)$**: Estado de salida.

### ¿Por qué es más fácil?
Si la configuración óptima para una capa es no hacer nada (Identidad), es mucho más sencillo para el optimizador llevar los pesos de $F(x)$ hacia cero ($F(x) \rightarrow 0$) que configurar los pesos de una red VGG para que calquen exactamente el input $x$.

---

## 3. Dinámica del Gradiente en ResNet
Veamos qué pasa con la derivada en un bloque residual:
$$\frac{\partial H(x)}{\partial x} = \frac{\partial (F(x) + x)}{\partial x} = \frac{\partial F(x)}{\partial x} + \mathbf{I}$$

Donde $\mathbf{I}$ es la matriz identidad. 
- **Consecuencia:** Incluso si la red residual $F(x)$ se degrada y su gradiente $\frac{\partial F}{\partial x}$ se vuelve nulo, el gradiente total **nunca es cero**, ya que siempre sobrevive el término $+1$ (la identidad). 
- **Flujo:** Esto crea "autopistas" donde la información del gradiente puede viajar desde la última capa hasta la primera sin ser multiplicada destructivamente.

---

## 4. Consistencia de Espacios (Dimension Matching)
Para que la operación $F(x) + x$ sea válida, ambos términos deben pertenecer al mismo espacio vectorial $\mathbb{R}^{C \times H \times W}$.

Si la convolución cambia el número de canales ($C$) o la resolución ($H, W$):
1.  **Identity Shortcut:** Solo se suma si las dimensiones coinciden.
2.  **Projection Shortcut:** Se aplica una matriz de proyección $W_s$ (una convolución de $1 \times 1$):
    $$H(x) = F(x) + W_s x$$

---

## 5. Anatomía de un Bloque Residual (Standard Bottleneck)
1.  **Input ($x$)**
2.  **Bifurcación:**
    -   *Rama Residual ($F(x)$)*:
        -   Conv2D $\rightarrow$ Batch Normalization $\rightarrow$ ReLU
        -   Conv2D $\rightarrow$ Batch Normalization
    -   *Rama de Identidad (Atajo)*:
        -   $x$ (o $W_s x$ si hay cambio de dimensión)
3.  **Suma:** $\mathcal{F}(x) + x$
4.  **Activación final:** ReLU
