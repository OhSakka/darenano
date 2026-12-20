# Darenano

Juego de adivinanzas para dos celulares. Cada pantalla muestra el personaje del otro jugador, los dos comparten una pista y gana quien descubre primero el suyo. También hay un modo para jugar solo.

## Instalación

El APK más reciente está en **Releases**. Las versiones nuevas se instalan encima de la anterior.

## Partidas de dos

Un celular crea la partida y muestra un código. El otro lo ingresa, recibe un código de confirmación y con eso quedan conectados. Las reglas completas están en la app.

## Rondas

Viven en `game/rounds.txt`, una por línea:

```
2|Usan látigo|Indiana Jones|Indiana Jones|pe|Simon Belmont|Castlevania|vj
```

Dificultad (1 a 3), pista y luego nombre, origen y categoría de cada personaje. Categorías: `an`, `vj`, `ca`, `pe`, `co`, `ma`, `se`. Una `s` al final marca la ronda como spoiler.
