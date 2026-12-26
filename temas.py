"""Temas con datos de referencia: el modelo es chico y darle los hechos reduce errores.
Para agregar uno: "clave": ("Título", "Datos", r"$formula$" o nada)."""

_T = {
    # =========================================================================
    # 1. SQL Y BASES DE DATOS
    # =========================================================================
    "sql": ("DELETE vs TRUNCATE en SQL", "DELETE borra filas y admite WHERE. TRUNCATE vacía toda la tabla, no admite WHERE y suele ser más rápido."),
    "joins": ("Tipos de JOIN en SQL", "INNER devuelve coincidencias. LEFT conserva la tabla izquierda. RIGHT la derecha. FULL OUTER conserva ambas."),
    "where_having": ("WHERE vs HAVING", "WHERE filtra filas antes de agrupar. HAVING filtra grupos después de GROUP BY y admite agregaciones."),
    "window": ("Funciones de ventana en SQL", "OVER calcula sin colapsar filas. PARTITION BY divide en grupos. ROW_NUMBER numera, RANK deja huecos en empates, DENSE_RANK no."),
    "cte": ("CTE con WITH en SQL", "Una CTE nombra un resultado temporal dentro de una consulta. Mejora la lectura y permite consultas recursivas."),
    "indices": ("Índices en bases de datos", "Un índice acelera búsquedas y ordenamientos. Ocupa espacio y hace más costosas las escrituras. Conviene revisar el plan de ejecución."),
    "union": ("UNION vs UNION ALL", "UNION elimina duplicados. UNION ALL los conserva y suele ser más rápido. Ambos requieren columnas compatibles."),
    "normalizacion": ("Normalización de datos", "1FN usa valores atómicos. 2FN elimina dependencias parciales de la clave. 3FN elimina dependencias transitivas. Reduce redundancia."),
    "acid": ("Propiedades ACID", "Atomicidad: todo o nada. Consistencia: respeta las reglas. Aislamiento: las transacciones no interfieren. Durabilidad: lo confirmado persiste."),
    "nulls": ("NULL en SQL", "NULL representa un valor desconocido. Se compara con IS NULL. COALESCE devuelve el primer valor no nulo. COUNT(columna) ignora NULL."),
    "explain": ("EXPLAIN y plan de ejecución", "EXPLAIN muestra cómo el motor ejecuta una consulta: escaneos secuenciales, uso de índices y costos estimados."),
    "subconsultas": ("Subconsultas vs JOIN", "Una subconsulta anida un SELECT dentro de otro. Las correlacionadas se ejecutan por fila; un JOIN o CTE suele ser más legible y rápido."),
    "oltp_olap": ("OLTP vs OLAP", "OLTP optimiza transacciones rápidas y normalizadas. OLAP optimiza consultas analíticas masivas sobre esquemas desnormalizados."),
    "star_schema": ("Esquema estrella y copo de nieve", "El esquema estrella tiene una tabla de hechos rodeada por dimensiones. Copo de nieve normaliza esas dimensiones."),
    "pgvector": ("pgvector en PostgreSQL", "pgvector agrega vectores y búsqueda de similitud a PostgreSQL. Soporta índices HNSW e IVFFlat y distancia coseno o L2."),
    "fts": ("Full-Text Search en SQL", "Busca palabras clave usando índices invertidos y lematización. Combinarlo con búsqueda vectorial mejora el recall en RAG."),
    "transacciones": ("Transacciones y bloqueos", "BEGIN inicia, COMMIT confirma y ROLLBACK revierte. Los niveles de aislamiento equilibran consistencia y concurrencia."),
    "vistas": ("Vistas y vistas materializadas", "Una vista guarda la consulta y se calcula al leer. Una vista materializada guarda el resultado y requiere refrescarse."),
    "particionamiento": ("Particionamiento de tablas", "Divide tablas grandes por rango, lista o hash. Reduce los datos leídos en cada consulta y facilita el mantenimiento."),
    "etl_elt": ("ETL vs ELT", "ETL transforma antes de cargar al destino. ELT carga datos crudos y transforma dentro del data warehouse o lakehouse."),
    "cdc": ("Change Data Capture (CDC)", "CDC detecta y replica solo inserciones, actualizaciones y borrados recientes en lugar de copiar tablas completas."),
    "data_warehouse": ("Data Warehouse vs Data Lake", "El warehouse guarda datos estructurados y procesados. El lake almacena datos crudos de cualquier formato. Lakehouse combina ambos."),

    # =========================================================================
    # 2. MACHINE LEARNING CLÁSICO
    # =========================================================================
    "ml": ("Descenso de gradiente", "Actualiza parámetros en contra del gradiente para reducir el error. La tasa de aprendizaje define el tamaño del paso.", r"$w_{t+1} = w_t - \eta \, \nabla J(w_t)$"),
    "regresion_lineal": ("Regresión lineal", "Ajusta una relación lineal minimizando errores cuadráticos. Conviene revisar los residuos.", r"$\hat{y} = \beta_0 + \beta_1 x$"),
    "logistica": ("Regresión logística", "Convierte una puntuación lineal en probabilidad con la sigmoide. Se usa para clasificación.", r"$\sigma(z) = \frac{1}{1 + e^{-z}}$"),
    "knn": ("K vecinos más cercanos", "Clasifica según los k vecinos más cercanos. Es sensible a la escala de las variables y a la elección de k.", r"$d(x,y) = \sqrt{\sum_{i=1}^{n} (x_i - y_i)^2}$"),
    "arboles": ("Árboles de decisión", "Dividen los datos con reglas. Usan Gini o entropía. Son interpretables pero pueden sobreajustar.", r"$G = 1 - \sum_{k} p_k^2$"),
    "random_forest": ("Random Forest", "Combina muchos árboles entrenados con muestras y variables aleatorias. Reduce la varianza frente a un solo árbol."),
    "boosting": ("Gradient Boosting", "Entrena modelos en secuencia y cada uno corrige errores del anterior. XGBoost y LightGBM son implementaciones populares."),
    "bagging_boosting": ("Bagging vs Boosting", "Bagging entrena modelos en paralelo para reducir varianza. Boosting los entrena en secuencia para reducir sesgo."),
    "svm": ("Máquinas de vectores de soporte", "Buscan el hiperplano con mayor margen entre clases. Los kernels permiten fronteras no lineales."),
    "kmeans": ("Clustering con K-Means", "Agrupa datos sin etiquetas alrededor de k centroides. Hay que elegir k y escalar variables.", r"$J = \sum_{k=1}^{K} \sum_{x \in C_k} \Vert x - \mu_k \Vert^2$"),
    "dbscan": ("Clustering con DBSCAN", "Agrupa puntos por densidad sin fijar k de antemano. Detecta ruido y formas no esféricas."),
    "clustering_jerarquico": ("Clustering jerárquico", "Construye un dendrograma uniendo o dividiendo grupos de forma sucesiva. Útil para explorar relaciones entre muestras."),
    "pca": ("PCA y reducción de dimensión", "Proyecta los datos en ejes ortogonales de máxima varianza. Conviene estandarizar antes."),
    "tsne_umap": ("t-SNE y UMAP", "Técnicas no lineales para proyectar datos de alta dimensión en 2D o 3D. Sirven para visualizar, no preservan distancias globales exactas."),
    "bayes": ("Teorema de Bayes", "Actualiza la probabilidad de una hipótesis con nueva evidencia, que puede subirla o bajarla. Naive Bayes supone independencia condicional.", r"$P(H \mid E) = \frac{P(E \mid H) \, P(H)}{P(E)}$"),
    "naive_bayes": ("Naive Bayes", "Clasificador probabilístico rápido basado en Bayes que asume independencia entre variables. Funciona bien en texto."),
    "overfitting": ("Overfitting y underfitting", "Overfitting memoriza el entrenamiento y generaliza mal. Underfitting es demasiado simple. Ayudan validación y regularización."),
    "sesgo_varianza": ("Dilema sesgo-varianza", "Un modelo con alto sesgo subajusta. Uno con alta varianza sobreajusta. Se busca minimizar el error total.", r"$E = \mathrm{Sesgo}^2 + \mathrm{Varianza} + \sigma^2$"),
    "validacion": ("Validación cruzada", "K-fold divide los datos en k partes y rota la de validación. Para series temporales se debe respetar el orden."),
    "regularizacion": ("Regularización L1 y L2", "L1 puede dejar coeficientes en cero. L2 los achica sin anularlos. Ambas reducen el sobreajuste.", r"$J = MSE + \lambda \sum_{j} \beta_j^2$"),
    "elastic_net": ("Elastic Net", "Combina penalización L1 y L2. Sirve cuando hay muchas variables correlacionadas entre sí."),
    "metricas": ("Precisión, recall y F1", "Precisión mide cuántos positivos predichos son correctos. Recall cuántos positivos reales se detectan. F1 los combina.", r"$F_1 = 2 \cdot \frac{P \cdot R}{P + R}$"),
    "matriz_confusion": ("Matriz de confusión", "Cruza clases reales y predichas mostrando verdaderos positivos, falsos positivos, verdaderos negativos y falsos negativos."),
    "roc_auc": ("Curva ROC y AUC", "ROC grafica sensibilidad frente a falsos positivos variando el umbral. AUC resume la capacidad de separar clases entre 0 y 1."),
    "mae_rmse": ("MAE, MSE y RMSE", "MAE promedia errores absolutos y es robusto a outliers. RMSE penaliza más los errores grandes y conserva las unidades.", r"$RMSE = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2}$"),
    "r2": ("Coeficiente R²", "Indica qué proporción de la varianza de la variable objetivo explica el modelo. R² ajustado penaliza variables innecesarias.", r"$R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$"),
    "leakage": ("Fuga de datos (data leakage)", "Ocurre cuando el entrenamiento usa información que no existirá al predecir. Ajustar transformaciones solo con entrenamiento."),
    "desbalance": ("Clases desbalanceadas", "La exactitud puede engañar. Usar precisión y recall, pesos por clase o remuestreo solo en entrenamiento."),
    "smote": ("SMOTE", "Genera ejemplos sintéticos de la clase minoritaria interpolando entre vecinos. Debe aplicarse solo dentro del entrenamiento."),
    "feature_engineering": ("Ingeniería de variables", "Crea, transforma o selecciona atributos para mejorar el poder predictivo. Incluye codificación, ratios y fechas."),
    "encoding": ("Codificación de variables categóricas", "One-Hot crea columnas binarias para categorías sin orden. Ordinal asigna enteros cuando existe jerarquía. Target encoding usa la media del objetivo."),
    "escalado": ("Estandarización vs normalización", "StandardScaler centra en media 0 y desvío 1. MinMaxScaler escala al rango [0, 1]. Crucial para KNN, SVM y redes."),
    "hiperparametros": ("Búsqueda de hiperparámetros", "Grid Search prueba todas las combinaciones. Random Search muestrea al azar. La optimización bayesiana elige usando resultados previos."),
    "shap": ("SHAP y explicabilidad", "SHAP asigna a cada variable su contribución a una predicción concreta basándose en valores de Shapley de teoría de juegos."),
    "anomalia": ("Detección de anomalías", "Identifica patrones raros o atípicos. Isolation Forest y autoencoders son métodos frecuentes sin requerir etiquetas."),
    "series_temporales": ("Series temporales", "Tienen tendencia, estacionalidad y ruido. Nunca deben mezclarse al azar en validación; se usa división cronológica."),
    "recomendadores": ("Sistemas de recomendación", "El filtrado colaborativo usa preferencias de usuarios similares. El basado en contenido compara atributos de los ítems."),
    "aprendizaje_refuerzo": ("Aprendizaje por refuerzo (RL)", "Un agente aprende una política tomando acciones en un entorno para maximizar la recompensa acumulada.", r"$G_t = \sum_{k=0}^{\infty} \gamma^k R_{t+k+1}$"),

    # =========================================================================
    # 3. ESTADÍSTICA Y PROBABILIDAD
    # =========================================================================
    "estadistica": ("Modelos Lineales Generalizados", "Tienen distribución de respuesta, predictor lineal y función enlace. Binomial usa logit y Poisson usa log.", r"$g(\mu) = \beta_0 + \beta_1 x_1 + \ldots + \beta_p x_p$"),
    "media_mediana": ("Media, mediana y moda", "La media es sensible a valores extremos. La mediana es robusta. La moda es el valor más frecuente.", r"$\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i$"),
    "desvio": ("Varianza y desvío estándar", "Miden la dispersión respecto de la media. El desvío tiene las mismas unidades que los datos.", r"$s = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (x_i - \bar{x})^2}$"),
    "p_valor": ("Qué es el p-valor", "Es la probabilidad, suponiendo cierta la hipótesis nula, de un resultado al menos tan extremo. No es la probabilidad de que la nula sea cierta."),
    "intervalo_confianza": ("Intervalo de confianza", "Rango estimado que, si se repite el muestreo muchas veces, contiene al parámetro real en un porcentaje dado (ej. 95%)."),
    "errores_tipo": ("Errores tipo I y tipo II", "Tipo I (falso positivo): rechazar la hipótesis nula siendo cierta. Tipo II (falso negativo): no rechazarla siendo falsa."),
    "correlacion": ("Correlación no es causalidad", "Pearson mide asociación lineal entre -1 y 1. Puede haber variables de confusión."),
    "spearman": ("Pearson vs Spearman", "Pearson mide relación lineal entre valores. Spearman mide relación monótona usando rangos y es menos sensible a outliers."),
    "entropia": ("Entropía e incertidumbre", "La entropía binaria es máxima con probabilidad 0.5 y nula cuando el resultado es seguro.", r"$H = -p \log_2 p - (1-p) \log_2 (1-p)$"),
    "kl_divergencia": ("Divergencia KL", "Mide cuánto difiere una distribución de probabilidad aproximada Q respecto de una distribución real P.", r"$D_{KL}(P \Vert Q) = \sum_x P(x) \log \frac{P(x)}{Q(x)}$"),
    "tcl": ("Teorema Central del Límite", "La media de muestras grandes independientes tiende a seguir una distribución normal, aunque la población original no lo sea."),
    "ley_grandes_numeros": ("Ley de los grandes números", "A medida que aumenta el tamaño de la muestra, la media muestral converge hacia el valor esperado real."),
    "distribuciones": ("Distribuciones clave", "Normal para medidas continuas simétricas. Binomial para éxitos en n ensayos. Poisson para conteos en un intervalo."),
    "ab_testing": ("A/B Testing", "Compara dos variantes dividiendo usuarios al azar. Requiere definir métrica, tamaño muestral y potencia antes de empezar."),
    "simpson": ("Paradoja de Simpson", "Una tendencia presente en varios subgrupos puede invertirse al combinarlos en un solo total por una variable confusora."),
    "covarianza": ("Covarianza", "Indica si dos variables varían juntas en la misma dirección o en dirección opuesta. Su valor depende de la escala."),
    "iqr": ("Rango intercuartílico (IQR)", "Es la diferencia entre el tercer cuartil (Q3) y el primero (Q1). Sirve para detectar valores atípicos de forma robusta."),
    "likelihood": ("Máxima verosimilitud (MLE)", "Estima los parámetros de un modelo eligiendo los que hacen más probable observar los datos obtenidos."),

    # =========================================================================
    # 4. DEEP LEARNING Y REDES NEURONALES
    # =========================================================================
    "redes": ("Redes neuronales", "Capas de neuronas combinan entradas con pesos y funciones de activación. Aprenden con retropropagación.", r"$y = f(\sum_{i} w_i x_i + b)$"),
    "backprop": ("Retropropagación (Backpropagation)", "Calcula el gradiente de la pérdida respecto de cada peso aplicando la regla de la cadena desde la salida hacia la entrada."),
    "activaciones": ("Funciones de activación", "ReLU devuelve max(0, x) y evita saturación en positivos. SiLU y GELU suavizan la curva y son comunes en Transformers."),
    "softmax": ("Función Softmax", "Convierte un vector de puntuaciones (logits) en una distribución de probabilidades que suma 1.", r"$\mathrm{softmax}(z_i) = \frac{e^{z_i}}{\sum_j e^{z_j}}$"),
    "crossentropy": ("Pérdida de entropía cruzada", "Mide la distancia entre la distribución predicha y la etiqueta real. Es la función de pérdida estándar en clasificación.", r"$L = -\sum_{i} y_i \log(\hat{y}_i)$"),
    "dropout": ("Dropout", "Desactiva aleatoriamente una fracción de neuronas durante el entrenamiento para evitar que la red dependa de rutas únicas."),
    "batchnorm_rmsnorm": ("LayerNorm vs RMSNorm", "Normalizan las activaciones por muestra para estabilizar el entrenamiento. RMSNorm omite restar la media y es más rápida.", r"$\mathrm{RMSNorm}(x) = \frac{x}{\sqrt{\frac{1}{n}\sum x_i^2 + \epsilon}} \gamma$"),
    "adamw": ("Optimizador AdamW", "Adapta la tasa de aprendizaje por parámetro usando momentos y desacopla el decaimiento de pesos (weight decay) de la actualización."),
    "gradient_clipping": ("Gradient Clipping", "Limita la norma máxima de los gradientes antes de actualizar los pesos para evitar explosión de gradientes."),
    "cnn": ("Redes convolucionales (CNN)", "Aplican filtros deslizantes para detectar bordes, texturas y patrones espaciales en imágenes y señales."),
    "rnn_lstm": ("RNN y LSTM", "Procesan secuencias manteniendo un estado oculto. LSTM agrega compuertas para retener información a largo plazo."),
    "vanishing_gradient": ("Desvanecimiento del gradiente", "En redes profundas los gradientes pueden volverse casi cero al retropropagarse. Ayudan ReLU, normalización y conexiones residuales."),
    "residuales": ("Conexiones residuales", "Suman la entrada de una capa directamente a su salida (x + F(x)), facilitando el flujo de gradientes en redes muy profundas."),
    "autoencoders": ("Autoencoders", "Comprimen la entrada en un espacio latente pequeño y luego intentan reconstruirla. Útiles para compresión y anomalías."),
    "transfer_learning": ("Transfer Learning", "Reutiliza un modelo preentrenado en una tarea general y lo adapta a un problema específico con menos datos."),

    # =========================================================================
    # 5. LLMs, IA GENERATIVA Y RAG
    # =========================================================================
    "ia": ("Qué es RAG", "Busca documentos relevantes y los agrega al prompt. Usa información propia sin reentrenar. Reduce alucinaciones, no las elimina."),
    "rag_hibrido": ("RAG híbrido y RRF", "Combina búsqueda vectorial y por palabras clave. Reciprocal Rank Fusion (RRF) une ambos rankings sin depender de escalas.", r"$\mathrm{RRF}(d) = \sum_{r} \frac{1}{k + \mathrm{rank}_r(d)}$"),
    "chunking": ("Chunking en RAG", "Divide documentos largos en fragmentos con solapamiento. Chunks muy chicos pierden contexto; muy grandes agregan ruido."),
    "reranking": ("Reranking en RAG", "Un segundo modelo (cross-encoder) reordena los candidatos recuperados para dejar los más relevantes arriba antes de generar."),
    "rag_eval": ("Evaluación de RAG", "Mide recuperación (Recall@K, MRR) y generación (fidelidad al contexto y relevancia de la respuesta)."),
    "embeddings": ("Embeddings", "Representan textos como vectores. Significados parecidos quedan cerca. Sirven para búsqueda semántica.", r"$\cos(\theta) = \frac{A \cdot B}{\Vert A \Vert \, \Vert B \Vert}$"),
    "tokenizacion": ("Tokenización y BPE", "Divide el texto en subpalabras o bytes. Byte Pair Encoding (BPE) fusiona los pares más frecuentes para construir el vocabulario."),
    "transformers": ("Transformers y atención", "La atención pondera qué partes de la entrada son relevantes. Los transformers son la base de los LLM.", r"$\mathrm{Att}(Q,K,V) = \mathrm{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$"),
    "mascara_causal": ("Máscara causal en GPT", "Impide que cada token atienda a tokens futuros durante el entrenamiento, forzando la predicción autorregresiva."),
    "rope": ("RoPE (Rotary Positional Embedding)", "Codifica la posición relativa de los tokens rotando los vectores Q y K en el espacio complejo."),
    "swiglu": ("Activación SwiGLU", "Combina una compuerta con SiLU y una proyección lineal en el bloque feed-forward. Mejora el rendimiento en LLMs modernos."),
    "kv_cache": ("KV Cache", "Guarda las claves (K) y valores (V) ya calculados durante la inferencia para no recomputar tokens anteriores en cada paso."),
    "decodificacion": ("Temperatura, Top-K y Top-P", "La temperatura suaviza probabilidades. Top-K limita a los k tokens más probables; Top-P (nucleus) acumula probabilidad hasta p."),
    "prompts": ("Prompt engineering", "Dar contexto, objetivo, formato y ejemplos mejora las respuestas. Hay que probar y verificar."),
    "cot": ("Chain of Thought (CoT)", "Pedir al modelo que razone paso a paso antes de dar la respuesta final mejora la precisión en lógica y matemática."),
    "structured_output": ("Salidas estructuradas (JSON)", "Restringe la generación del LLM a un esquema JSON válido para integrarlo de forma segura en aplicaciones y APIs."),
    "alucinaciones": ("Alucinaciones en IA", "Un modelo puede generar información falsa con tono seguro. Ayudan las fuentes, RAG y la revisión humana."),
    "agentes": ("Agentes de IA", "Un modelo usa herramientas en varios pasos para cumplir un objetivo. Necesita límites, permisos y supervisión."),
    "mcp": ("Model Context Protocol (MCP)", "Estándar abierto para conectar modelos de IA con herramientas, bases de datos y fuentes externas de forma uniforme."),
    "langgraph": ("Grafos de agentes (LangGraph)", "Modela flujos con nodos, aristas, estado compartido y ciclos controlados para construir agentes confiables."),
    "function_calling": ("Tool / Function Calling", "El LLM no ejecuta código directamente: devuelve el nombre y argumentos de una función que el backend valida y ejecuta."),
    "finetuning": ("Fine-tuning vs RAG", "Fine-tuning ajusta el comportamiento del modelo con ejemplos. RAG le aporta información actualizada al consultar."),
    "lora": ("LoRA y QLoRA", "LoRA congela el modelo base y entrena matrices pequeñas de bajo rango. QLoRA suma cuantización a 4 bits para ahorrar memoria."),
    "cuantizacion": ("Cuantización de modelos", "Reduce la precisión de los pesos (ej. de FP16 a INT8 o INT4) para bajar el uso de RAM/VRAM y acelerar inferencia."),
    "modelos_locales": ("Modelos locales con Ollama", "Ollama ejecuta modelos en tu computadora. Los datos pueden quedar locales. El rendimiento depende del hardware."),
    "prompt_injection": ("Inyección de prompts", "Ataque donde texto externo intenta sobrescribir las instrucciones del sistema. Se mitiga separando datos y permisos."),
    "etica": ("IA responsable y sesgos", "Los datos pueden contener sesgos. Evaluar por grupos, cuidar la privacidad y mantener supervisión humana."),

    # =========================================================================
    # 6. PYTHON, INGENIERÍA DE DATOS Y VISUALIZACIÓN
    # =========================================================================
    "python": ("IA con Python: librerías clave", "NumPy usa arreglos. Pandas tablas. Scikit-learn modelos clásicos. PyTorch redes neuronales."),
    "pandas": ("Pandas para análisis de datos", "read_csv carga datos, info revisa tipos, isna detecta faltantes, groupby agrupa y merge une tablas."),
    "polars": ("Polars vs Pandas", "Polars está escrito en Rust, ejecuta en paralelo y soporta evaluación diferida (lazy), acelerando tablas grandes."),
    "numpy": ("Vectorización con NumPy", "Operar sobre arreglos completos suele ser más rápido y claro que usar bucles. Broadcasting combina formas compatibles."),
    "sklearn": ("Pipelines en scikit-learn", "Un Pipeline encadena preprocesamiento y modelo. Evita fugas de datos durante la validación cruzada."),
    "entornos": ("Entornos virtuales en Python", "venv aísla las dependencias de cada proyecto. requirements.txt ayuda a reproducir la instalación."),
    "limpieza": ("Limpieza de datos", "Revisar duplicados, faltantes, tipos y valores atípicos. Documentar cada transformación."),
    "eda": ("Análisis exploratorio de datos", "Permite conocer distribuciones, faltantes, relaciones y atípicos antes de modelar."),
    "visualizacion": ("Elegir el gráfico correcto", "Líneas para evolución, barras para comparar, dispersión para relaciones, histograma para distribuciones."),
    "boxplot": ("Diagrama de caja (Boxplot)", "Muestra mediana, cuartiles (Q1, Q3), bigotes y posibles valores atípicos de una variable numérica."),
    "dax": ("Power BI y DAX", "DAX crea medidas dinámicas que responden al contexto de filtro. CALCULATE modifica ese contexto."),
    "kpi": ("KPIs y métricas de negocio", "Un KPI debe ser medible, relevante y accionable. Conviene distinguir métricas de vanidad de métricas de impacto."),

    # =========================================================================
    # 7. MLOps, BACKEND Y DESPLIEGUE
    # =========================================================================
    "fastapi": ("FastAPI para modelos de IA", "Framework asíncrono en Python que valida entradas con Pydantic y genera documentación OpenAPI automática."),
    "docker": ("Docker en proyectos de datos", "Empaqueta código, librerías y configuración en un contenedor reproducible para que corra igual en cualquier máquina."),
    "git_datos": ("Control de versiones con Git", "Git versiona código y configuraciones. Para datasets o pesos grandes se usa DVC o almacenamiento en la nube."),
    "mlflow": ("Tracking de experimentos", "Herramientas como MLflow registran hiperparámetros, métricas y artefactos para comparar ejecuciones y reproducir resultados."),
    "data_drift": ("Data drift y concept drift", "Data drift cambia la distribución de entrada. Concept drift cambia la relación entre entrada y salida. Ambos degradan modelos."),
    "ci_cd": ("CI/CD para ML", "Automatiza pruebas de código, validación de esquemas de datos y evaluación mínima del modelo antes de desplegar."),
    "latencia_throughput": ("Latencia vs throughput", "La latencia es el tiempo de respuesta de una petición. El throughput es cuántas peticiones se atienden por segundo."),
    "observabilidad": ("Observabilidad y logging", "En sistemas de IA conviene registrar prompts, tokens, latencia, costos, errores y retroalimentación del usuario."),
    "guardrails": ("Guardrails en producción", "Validaciones antes y después del modelo: consultas solo lectura, límites de tokens, filtros de datos sensibles y esquemas."),
}

TEMAS = {k: {"titulo": v[0], "datos": v[1], "formula": v[2] if len(v) > 2 else None}
         for k, v in _T.items()}
