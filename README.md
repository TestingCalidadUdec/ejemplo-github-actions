# Ejemplo de GitHub Actions

[![Python application](https://github.com/TestingCalidadUdec/ejemplo-github-actions/actions/workflows/python.yml/badge.svg)](https://github.com/TestingCalidadUdec/ejemplo-github-actions/actions/workflows/python.yml)

Ejemplo mínimo de **integración continua** para el curso *Testing y Aseguramiento
de la Calidad de Software* (UdeC). Acompaña la clase 2, *Fundamentos de testing y
TDD*, y sirve de referencia para montar el flujo en los proyectos de grupo.

Tres funciones pequeñas en Python, sus pruebas unitarias con `pytest`, y un
*workflow* de GitHub Actions que las ejecuta en cada `push` y en cada
*pull request*. El insignia (*badge*) de arriba refleja el estado del último
build de `main`.

## Qué contiene

| Archivo | Qué muestra |
|---|---|
| `facto.py` / `test_facto.py` | Aserciones básicas y verificación de una excepción con `pytest.raises` |
| `fizzbuzz.py` / `test_fizzbuzz.py` | Una prueba por clase de equivalencia: múltiplos de 3, de 5, de ambos, y de ninguno |
| `weather.py` / `test_weather.py` | **Mocking** con `pytest-mock`: se prueba una función que llama a un servicio HTTP que todavía no existe |
| `.github/workflows/python.yml` | El flujo de integración continua, comentado paso a paso |
| `requirements.txt` | Dependencias: `pytest`, `pytest-mock`, `pytest-cov`, `requests` |

## Ejecutar las pruebas localmente

```sh
python -m venv .venv
source .venv/bin/activate      # en Windows: .venv\Scripts\activate
pip install -r requirements.txt

pytest                          # todas las pruebas
pytest -v                       # con el nombre de cada prueba
pytest test_facto.py            # solo un archivo
pytest --cov=facto --cov=fizzbuzz --cov=weather --cov-report=term-missing
```

## El workflow, en cinco ideas

El archivo `.github/workflows/python.yml` está comentado línea por línea. Lo
esencial:

1. **Eventos** (`on:`): el flujo se dispara con un `push` a `main` y con cada
   *pull request* dirigido a `main`. Un workflow sin eventos nunca se ejecuta.
2. **Permisos** (`permissions:`): se declara `contents: read`, el mínimo
   necesario para leer el código. Conviene partir del mínimo y ampliar solo si
   hace falta.
3. **Runner** (`runs-on:`): una máquina virtual limpia, creada y destruida en
   cada ejecución. Todo lo que el proyecto necesita se instala ahí, así que si
   una dependencia no está declarada, el build la delata.
4. **Pasos** (`steps:`): traer el código, instalar Python, instalar
   dependencias, pasar el análisis estático, ejecutar las pruebas. El primer
   paso que devuelve un código distinto de cero detiene el job.
5. **Veredicto**: el resultado queda adjunto al commit y al *pull request*. La
   ejecución de las pruebas deja de depender de que alguien se acuerde de
   lanzarlas.

### Sobre el análisis estático

El paso de `flake8` corre dos veces a propósito:

```sh
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
flake8 . --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
```

La primera llamada solo busca errores de sintaxis y nombres indefinidos, y sí
detiene el build. La segunda revisa estilo y complejidad, pero con
`--exit-zero`, así que informa sin bloquear. Es una forma habitual de introducir
una herramienta de calidad en un proyecto existente: primero se hace visible, y
recién después se vuelve obligatoria. La clase 9 retoma el tema.

### Sobre la cobertura

Los dos últimos pasos agregan `pytest-cov` y publican el reporte en el resumen
del job, visible en la pestaña *Actions*. Dos detalles que vale la pena notar:

- La cobertura se mide solo sobre el código de producción
  (`--cov=facto --cov=fizzbuzz --cov=weather`). Incluir los archivos de prueba
  sube el porcentaje sin aportar información, porque las pruebas se ejecutan
  siempre por completo.
- El paso del resumen usa `if: always()`, para que el reporte aparezca también
  cuando las pruebas fallan, que es justo cuando más se necesita mirarlo.

Recuerden cómo se lee la cobertura: el código no cubierto seguro no está
probado, y el cubierto puede estarlo mal. La columna `Missing` del reporte es
la más útil, porque nombra las líneas que ninguna prueba visitó.

## La rama con el build en rojo

La rama [`defecto-fizzbuzz`](../../tree/defecto-fizzbuzz) y su
[*pull request*](../../pulls) existen para mostrar el otro resultado posible.
Contienen un defecto introducido a propósito en `fizzbuzz.py`, así que el check
aparece en rojo. **No la corrijan**: es material de clase.

Sirve para practicar la lectura de un build fallido:

1. Abrir el *pull request* y ver el check en rojo.
2. Entrar a los *logs* del job y localizar el paso que falló.
3. Leer la salida de `pytest`: qué prueba falló, qué valor esperaba y cuál
   obtuvo.
4. Deducir el defecto **desde el mensaje de la prueba**, sin abrir el código
   fuente primero. Una prueba unitaria bien escrita señala la unidad culpable.

## Ideas para experimentar

- Romper `facto.py` en una rama nueva y observar el check en rojo en su propio
  *pull request*.
- Agregar una prueba que falle y ver cómo el badge de `main` cambia de color
  cuando la rama se fusiona.
- Cambiar `python-version` a `"3.12"` y ver que el runner instala otro
  intérprete.
- Convertir el job en una **matriz** (`strategy.matrix`) para ejecutar las
  pruebas en varias versiones de Python a la vez.
- Quitar `requests` de `requirements.txt` y confirmar que el build falla, aunque
  localmente todo siga funcionando.

## Referencias

- [Entender GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [Límites de uso de Actions](https://docs.github.com/en/actions/reference/limits)
- [Documentación de pytest](https://docs.pytest.org/)
- [pytest-cov](https://pytest-cov.readthedocs.io/)
