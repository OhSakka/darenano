# Darenano

Juego de adivinanzas para dos celulares. Cada pantalla muestra el personaje del otro jugador, los dos comparten una pista y gana quien descubre primero el suyo. También hay un modo para jugar solo.

## Instalación

El APK más reciente está en **Releases**. Las versiones nuevas se instalan encima de la anterior.

## Partidas de dos

**En línea:** un celular crea la sala y el otro entra con el código. Las preguntas van por chat y los turnos, el tiempo y el puntaje se sincronizan solos.

**En persona:** funciona sin internet. Un celular crea la partida, el otro ingresa el código y devuelve un código de confirmación. Cada celular registra los turnos.

Las reglas completas están en la app.

## Modo en línea

Usa Firebase Realtime Database con inicio de sesión anónimo. La configuración web del proyecto se guarda como secreto del repositorio (`FIREBASE_CONFIG`, con `apiKey`, `authDomain`, `databaseURL`, `projectId` y `appId`) y la compilación la escribe en `game/firebase-config.json`, que nunca se sube. Para compilar en local se crea ese archivo a mano. Las reglas de seguridad están en `database.rules.json`. Sin configuración, la app compila solo con el modo en persona.

## Rondas

Viven en `game/rounds.txt`, una por línea:

```
2|Usan látigo|Indiana Jones|Indiana Jones|pe|Simon Belmont|Castlevania|vj
```

Dificultad (1 a 3), pista y luego nombre, origen y categoría de cada personaje. Categorías: `an`, `vj`, `ca`, `pe`, `co`, `ma`, `se`. Una `s` al final marca la ronda como spoiler.
