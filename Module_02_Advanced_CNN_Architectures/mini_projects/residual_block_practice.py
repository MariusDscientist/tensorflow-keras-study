import tensorflow as tf
from tensorflow.keras import layers, Model

def residual_block(input_tensor, filters, stride=1):
    """
    Implementación de un Bloque Residual (ResNet).
    
    Argumentos:
    input_tensor: Tensor de entrada (x).
    filters: Número de filtros de salida para las convoluciones.
    stride: Salto de la convolución (si es > 1, reduce la resolución espacial).
    """
    
    # 1. Rama Residual: F(x)
    # Primera convolución
    x = layers.Conv2D(filters, kernel_size=3, strides=stride, padding='same')(input_tensor)
    x = layers.BatchNormalization()(x)
    x = layers.Activation('relu')(x)
    
    # Segunda convolución
    x = layers.Conv2D(filters, kernel_size=3, strides=1, padding='same')(x)
    x = layers.BatchNormalization()(x)
    
    # 2. Rama de Identidad (Atajo / Skip Connection): x
    shortcut = input_tensor
    
    # [RETO] DIMENSIONALITY MATCHING
    # Si redujimos la resolución (stride > 1) o el número de filtros no coincide,
    # debemos aplicar una proyección lineal al 'shortcut' para que la suma sea válida.
    if stride > 1 or input_tensor.shape[-1] != filters:
        shortcut = layers.Conv2D(filters, kernel_size=1, strides=stride, padding='same')(input_tensor)
        shortcut = layers.BatchNormalization()(shortcut)
        print(f"DEBUG: Aplicando proyección lineal al atajo. Nueva forma: {shortcut.shape}")

    # 3. La Suma: H(x) = F(x) + x
    # [RETO]: Implementa la suma de la rama residual (x) y el atajo (shortcut)
    # Pista: Usa layers.Add()([])
    x = None # <-- TU CÓDIGO AQUÍ
    
    # Activación final después de la suma
    x = layers.Activation('relu')(x)
    
    return x

# Prueba del sistema
if __name__ == "__main__":
    # Creamos un tensor de entrada simulando una imagen de 64x64x3
    input_shape = (64, 64, 3)
    inputs = layers.Input(shape=input_shape)
    
    # Aplicamos el bloque residual
    outputs = residual_block(inputs, filters=64, stride=2)
    
    # Creamos el modelo para verificar el grafo
    model = Model(inputs=inputs, outputs=outputs)
    model.summary()
    
    print("\nProfesor: El bloque se ha construido. ¡Ahora completa la lógica de la suma!")
