# Clasificación del Wine Dataset con Árbol de Decisión

Este repositorio contiene un modelo basado en `DecisionTreeClassifier` para clasificar vinos utilizando el Wine Dataset de scikit-learn. Se realizaron pruebas variando la profundidad del árbol y evaluando cómo estos cambios afectan las reglas generadas y la precisión del modelo.

---

## Archivos del repositorio

- `arboles.py` → Código en Python que genera el modelo y calcula la precisión.
- `README.md` → Documento con análisis, opiniones y conclusiones del experimento.

---

# Pruebas y Respuestas

## Parámetro max_depth de DecisionTreeClassifier

- En max_depth con un numero mas bajo genera reglas mas generales y con un numero mayor hace reglas mas especificas

- Cuando max_depth = None hace la mayor cantidad de de reglas posible

## Presicion del modelo

La presiscion del modelo se vealuo con:

- decision_tree.score(x_test, y_test)

```python
print("Precisión en datos de prueba:", tree.score(X_test, y_test))
```

Resultado: Precision en datos de prueba: 0.9166666666666666

## Opinones

Los resultados fueron buenos ya que la presicion se acerco a 1, note que si se cambia la semilla de random para la obtencion de las muestras aleatorios, las muestras cambian por lo que el arbol que se genera cambia, ya que genera otras reglas.

Mi base de conocimiento no se podria utilizar en un modelo de arboles de desicion ya que no esta estructurada en matrices y no contine datos numericos
