# ¿Quién soy? Duelo

Un juego para dos, cada uno con su celular. Tu teléfono te muestra el personaje de tu rival, y el suyo te muestra el tuyo. Los dos comparten una pista y gana quien adivine primero quién es.

## Instalarlo

Entra a **Releases**, descarga el `.apk` más nuevo desde el celular y ábrelo. Si Android pregunta, permite instalar apps de este origen. Las versiones nuevas se instalan encima sin borrar nada.

## Jugar

Uno crea la partida y le sale un código. El otro lo escribe en "Unirme", cada uno elige si es Jugador 1 o 2, y a jugar. Las reglas están dentro de la app.

## Agregar personajes

Las rondas están en `game/rounds.txt`, una por línea:

```
2|Usan látigo|Indiana Jones|Indiana Jones|pe|Simon Belmont|Castlevania|vj
```

Dificultad (1 a 3), pista, y luego nombre, origen y categoría de cada personaje. Las categorías son `an`, `vj`, `ca`, `pe`, `co`, `ma` y `se`. Al subir el cambio, GitHub arma un APK nuevo solo.
