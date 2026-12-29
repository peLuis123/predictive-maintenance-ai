# Predictive Maintenance AI

AI4I usa data/ai4i2020.csv, separación aleatoria estratificada 80/20 y un bosque de clasificación con umbral 0.5. Excluye identificadores y etiquetas de mecanismos de falla. Evalúa la falla de la lectura actual. No mide anticipación temporal.

NASA usa data/NASA_CMAPSS/{train,test,RUL}_FD00X.txt para cada subconjunto 1 a 4. El bosque de regresión aprende ciclos restantes a partir del ciclo, condiciones y sensores. La evaluación compara el último registro de cada motor de prueba con su RUL oficial. Reserva una validación por motor dentro de entrenamiento antes de ajustar hiperparámetros.

Los modelos se entrenan solo al pulsar el botón y se mantienen en la sesión. El CSV de evaluación se puede descargar. Las pruebas unitarias no entrenan modelos. No hay métricas verificadas todavía.